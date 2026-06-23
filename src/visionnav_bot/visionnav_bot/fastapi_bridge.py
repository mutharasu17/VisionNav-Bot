#!/usr/bin/env python3
# pyrefly: ignore [missing-import]
import rclpy
# pyrefly: ignore [missing-import]
from rclpy.node import Node
# pyrefly: ignore [missing-import]
from sensor_msgs.msg import Image
# pyrefly: ignore [missing-import]
from visionnav_interfaces.msg import TargetOffset
# pyrefly: ignore [missing-import]
from geometry_msgs.msg import Twist
# pyrefly: ignore [missing-import]
from cv_bridge import CvBridge
# pyrefly: ignore [missing-import]
import cv2
import threading
import asyncio
import json
import os
# pyrefly: ignore [missing-import]
import uvicorn
# pyrefly: ignore [missing-import]
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
# pyrefly: ignore [missing-import]
from fastapi.responses import HTMLResponse

# Global variables
video_clients = []
telemetry_clients = []
bridge_node_instance = None

# Track latest telemetry metrics
latest_telemetry = {
    "offset_x": 0.0,
    "linear_x": 0.0,
    "angular_z": 0.0,
    "status": "SEARCHING",
    "fps": 0.0,
    "latency_ms": 0
}

app = FastAPI(title="VisionNav Bot Control Center")

@app.get("/")
async def get_index():
    dir_path = os.path.dirname(os.path.realpath(__file__))
    html_path = os.path.join(dir_path, "dashboard.html")
    # Also check fallback paths
    paths_to_check = [
        html_path,
        os.path.join(os.getcwd(), "src/visionnav_bot/visionnav_bot/dashboard.html"),
        os.path.join(os.getcwd(), "dashboard.html")
    ]
    for path in paths_to_check:
        if os.path.exists(path):
            try:
                with open(path, "r") as f:
                    html_content = f.read()
                return HTMLResponse(content=html_content)
            except Exception:
                pass
    return HTMLResponse(
        content=f"<h1>VisionNav Control Center Dashboard HTML Not Found</h1><p>Paths checked: {paths_to_check}</p>",
        status_code=404
    )

@app.websocket("/ws/video")
async def websocket_video_endpoint(websocket: WebSocket):
    await websocket.accept()
    video_clients.append(websocket)
    try:
        while True:
            # Keep the websocket open
            await asyncio.sleep(3600)
    except WebSocketDisconnect:
        if websocket in video_clients:
            video_clients.remove(websocket)
    except Exception:
        if websocket in video_clients:
            video_clients.remove(websocket)

@app.websocket("/ws/telemetry")
async def websocket_telemetry_endpoint(websocket: WebSocket):
    await websocket.accept()
    telemetry_clients.append(websocket)
    try:
        # Send initial state
        await websocket.send_text(json.dumps(latest_telemetry))
        while True:
            # Wait for client input
            data = await websocket.receive_text()
            try:
                msg = json.loads(data)
                if msg.get("type") == "ping":
                    pong_response = {
                        "type": "pong",
                        "timestamp": msg.get("timestamp")
                    }
                    await websocket.send_text(json.dumps(pong_response))
            except Exception:
                pass
    except WebSocketDisconnect:
        if websocket in telemetry_clients:
            telemetry_clients.remove(websocket)
    except Exception:
        if websocket in telemetry_clients:
            telemetry_clients.remove(websocket)

@app.post("/api/estop")
async def post_estop():
    global bridge_node_instance
    if bridge_node_instance:
        bridge_node_instance.publish_estop()
        return {"status": "success", "message": "Emergency Stop engaged successfully"}
    else:
        raise HTTPException(status_code=500, detail="ROS FastAPI Bridge Node is not running")

async def broadcast_frame(frame_data):
    if not video_clients:
        return
    for client in video_clients.copy():
        try:
            await client.send_bytes(frame_data)
        except Exception:
            if client in video_clients:
                video_clients.remove(client)

async def broadcast_telemetry(data):
    if not telemetry_clients:
        return
    payload = json.dumps(data)
    for client in telemetry_clients.copy():
        try:
            await client.send_text(payload)
        except Exception:
            if client in telemetry_clients:
                telemetry_clients.remove(client)

class FastApiBridgeNode(Node):
    def __init__(self):
        super().__init__('fastapi_bridge')
        global bridge_node_instance
        bridge_node_instance = self
        
        self.bridge = CvBridge()
        self.last_frame_time = self.get_clock().now()
        
        # Subscribe to Annotated Camera Stream
        self.image_sub = self.create_subscription(
            Image,
            '/camera/image_annotated',
            self.image_callback,
            10
        )
        
        # Subscribe to Target Offsets
        self.offset_sub = self.create_subscription(
            TargetOffset,
            '/target_offset',
            self.offset_callback,
            10
        )
        
        # Subscribe to Command Velocities
        self.cmd_sub = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.cmd_vel_callback,
            10
        )
        
        # Publisher to trigger E-Stop / manual commands
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        
        self.get_logger().info("FastAPI Bridge initialized. Telemetry channels integrated.")
        self.loop = None

    def image_callback(self, msg):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            
            # Compress image to JPEG to save bandwidth
            ret, buffer = cv2.imencode('.jpg', cv_image, [int(cv2.IMWRITE_JPEG_QUALITY), 60])
            if ret:
                frame_data = buffer.tobytes()
                
                # Calculate simple FPS
                now = self.get_clock().now()
                duration = (now - self.last_frame_time).nanoseconds / 1e9
                self.last_frame_time = now
                fps = 1.0 / duration if duration > 0 else 0.0
                
                global latest_telemetry
                latest_telemetry["fps"] = round(fps, 1)
                
                # Schedule frame broadcast
                if self.loop is not None and self.loop.is_running():
                    asyncio.run_coroutine_threadsafe(broadcast_frame(frame_data), self.loop)
                    asyncio.run_coroutine_threadsafe(broadcast_telemetry(latest_telemetry.copy()), self.loop)
        except Exception as e:
            self.get_logger().error(f"Image callback bridge error: {e}")

    def offset_callback(self, msg):
        global latest_telemetry
        latest_telemetry["offset_x"] = round(msg.offset_x, 3)
        
        # Determine status
        if abs(msg.offset_x) > 0.01:
            latest_telemetry["status"] = "LOCK ACTIVE"
        else:
            latest_telemetry["status"] = "SEARCHING"
            
        # Broadcast immediately upon receiving telemetry update
        if self.loop is not None and self.loop.is_running():
            asyncio.run_coroutine_threadsafe(broadcast_telemetry(latest_telemetry.copy()), self.loop)

    def cmd_vel_callback(self, msg):
        global latest_telemetry
        latest_telemetry["linear_x"] = round(msg.linear.x, 3)
        latest_telemetry["angular_z"] = round(msg.angular.z, 3)
        
        # Broadcast immediately upon receiving command velocity update
        if self.loop is not None and self.loop.is_running():
            asyncio.run_coroutine_threadsafe(broadcast_telemetry(latest_telemetry.copy()), self.loop)

    def publish_estop(self):
        self.get_logger().warn("EMERGENCY STOP TRIGGERED FROM DASHBOARD!")
        twist = Twist()
        # Publish all-zero velocities multiple times to guarantee Gazebo receives it
        for _ in range(5):
            self.cmd_pub.publish(twist)

def run_uvicorn(node):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    node.loop = loop
    
    config = uvicorn.Config(app=app, host="0.0.0.0", port=8000, loop="asyncio")
    server = uvicorn.Server(config)
    
    node.get_logger().info("Starting FastAPI Uvicorn Server on http://0.0.0.0:8000")
    loop.run_until_complete(server.serve())

def main(args=None):
    rclpy.init(args=args)
    node = FastApiBridgeNode()

    # Start FastAPI server in a background thread
    server_thread = threading.Thread(target=run_uvicorn, args=(node,), daemon=True)
    server_thread.start()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
