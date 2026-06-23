// generated from rosidl_typesupport_fastrtps_c/resource/idl__rosidl_typesupport_fastrtps_c.h.em
// with input from visionnav_interfaces:msg/TargetOffset.idl
// generated code does not contain a copyright notice
#ifndef VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_
#define VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_


#include <stddef.h>
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_interface/macros.h"
#include "visionnav_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "visionnav_interfaces/msg/detail/target_offset__struct.h"
#include "fastcdr/Cdr.h"

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_visionnav_interfaces
bool cdr_serialize_visionnav_interfaces__msg__TargetOffset(
  const visionnav_interfaces__msg__TargetOffset * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_visionnav_interfaces
bool cdr_deserialize_visionnav_interfaces__msg__TargetOffset(
  eprosima::fastcdr::Cdr &,
  visionnav_interfaces__msg__TargetOffset * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_visionnav_interfaces
size_t get_serialized_size_visionnav_interfaces__msg__TargetOffset(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_visionnav_interfaces
size_t max_serialized_size_visionnav_interfaces__msg__TargetOffset(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_visionnav_interfaces
bool cdr_serialize_key_visionnav_interfaces__msg__TargetOffset(
  const visionnav_interfaces__msg__TargetOffset * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_visionnav_interfaces
size_t get_serialized_size_key_visionnav_interfaces__msg__TargetOffset(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_visionnav_interfaces
size_t max_serialized_size_key_visionnav_interfaces__msg__TargetOffset(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_visionnav_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, visionnav_interfaces, msg, TargetOffset)();

#ifdef __cplusplus
}
#endif

#endif  // VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_
