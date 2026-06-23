// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from visionnav_interfaces:msg/TargetOffset.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "visionnav_interfaces/msg/detail/target_offset__rosidl_typesupport_introspection_c.h"
#include "visionnav_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "visionnav_interfaces/msg/detail/target_offset__functions.h"
#include "visionnav_interfaces/msg/detail/target_offset__struct.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/header.h"
// Member `header`
#include "std_msgs/msg/detail/header__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void visionnav_interfaces__msg__TargetOffset__rosidl_typesupport_introspection_c__TargetOffset_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  visionnav_interfaces__msg__TargetOffset__init(message_memory);
}

void visionnav_interfaces__msg__TargetOffset__rosidl_typesupport_introspection_c__TargetOffset_fini_function(void * message_memory)
{
  visionnav_interfaces__msg__TargetOffset__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember visionnav_interfaces__msg__TargetOffset__rosidl_typesupport_introspection_c__TargetOffset_message_member_array[3] = {
  {
    "header",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(visionnav_interfaces__msg__TargetOffset, header),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "offset_x",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(visionnav_interfaces__msg__TargetOffset, offset_x),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "distance",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(visionnav_interfaces__msg__TargetOffset, distance),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers visionnav_interfaces__msg__TargetOffset__rosidl_typesupport_introspection_c__TargetOffset_message_members = {
  "visionnav_interfaces__msg",  // message namespace
  "TargetOffset",  // message name
  3,  // number of fields
  sizeof(visionnav_interfaces__msg__TargetOffset),
  false,  // has_any_key_member_
  visionnav_interfaces__msg__TargetOffset__rosidl_typesupport_introspection_c__TargetOffset_message_member_array,  // message members
  visionnav_interfaces__msg__TargetOffset__rosidl_typesupport_introspection_c__TargetOffset_init_function,  // function to initialize message memory (memory has to be allocated)
  visionnav_interfaces__msg__TargetOffset__rosidl_typesupport_introspection_c__TargetOffset_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t visionnav_interfaces__msg__TargetOffset__rosidl_typesupport_introspection_c__TargetOffset_message_type_support_handle = {
  0,
  &visionnav_interfaces__msg__TargetOffset__rosidl_typesupport_introspection_c__TargetOffset_message_members,
  get_message_typesupport_handle_function,
  &visionnav_interfaces__msg__TargetOffset__get_type_hash,
  &visionnav_interfaces__msg__TargetOffset__get_type_description,
  &visionnav_interfaces__msg__TargetOffset__get_type_description_sources,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_visionnav_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, visionnav_interfaces, msg, TargetOffset)() {
  visionnav_interfaces__msg__TargetOffset__rosidl_typesupport_introspection_c__TargetOffset_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, std_msgs, msg, Header)();
  if (!visionnav_interfaces__msg__TargetOffset__rosidl_typesupport_introspection_c__TargetOffset_message_type_support_handle.typesupport_identifier) {
    visionnav_interfaces__msg__TargetOffset__rosidl_typesupport_introspection_c__TargetOffset_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &visionnav_interfaces__msg__TargetOffset__rosidl_typesupport_introspection_c__TargetOffset_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
