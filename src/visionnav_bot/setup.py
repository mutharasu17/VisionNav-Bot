import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'visionnav_bot'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    package_data={
        'visionnav_bot': ['dashboard.html'],
    },
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.[pxy][yma]*'))),
        (os.path.join('share', package_name, 'urdf'), glob(os.path.join('urdf', '*.urdf'))),
        (os.path.join('share', package_name, 'worlds'), glob(os.path.join('worlds', '*.sdf'))),
        (os.path.join('share', package_name, 'config'), glob(os.path.join('config', '*.rviz')) + glob(os.path.join('config', '*.yaml'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='User',
    maintainer_email='user@todo.todo',
    description='VisionNav Bot - Object Tracking Robot',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'detection_node = visionnav_bot.detection_node:main',
            'decision_node = visionnav_bot.decision_node:main',
            'visualization_node = visionnav_bot.visualization_node:main',
            'obstacle_avoidance_node = visionnav_bot.obstacle_avoidance_node:main',
            'fastapi_bridge = visionnav_bot.fastapi_bridge:main',
        ],
    },
)
