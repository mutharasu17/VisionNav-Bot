// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from visionnav_interfaces:msg/TargetOffset.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "visionnav_interfaces/msg/target_offset.h"


#ifndef VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__STRUCT_H_
#define VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Constants defined in the message

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.h"

/// Struct defined in msg/TargetOffset in the package visionnav_interfaces.
typedef struct visionnav_interfaces__msg__TargetOffset
{
  std_msgs__msg__Header header;
  float offset_x;
  float distance;
} visionnav_interfaces__msg__TargetOffset;

// Struct for a sequence of visionnav_interfaces__msg__TargetOffset.
typedef struct visionnav_interfaces__msg__TargetOffset__Sequence
{
  visionnav_interfaces__msg__TargetOffset * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} visionnav_interfaces__msg__TargetOffset__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__STRUCT_H_
