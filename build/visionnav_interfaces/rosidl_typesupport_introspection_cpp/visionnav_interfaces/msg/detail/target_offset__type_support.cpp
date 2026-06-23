// generated from rosidl_typesupport_introspection_cpp/resource/idl__type_support.cpp.em
// with input from visionnav_interfaces:msg/TargetOffset.idl
// generated code does not contain a copyright notice

#include "array"
#include "cstddef"
#include "string"
#include "vector"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_interface/macros.h"
#include "visionnav_interfaces/msg/detail/target_offset__functions.h"
#include "visionnav_interfaces/msg/detail/target_offset__struct.hpp"
#include "rosidl_typesupport_introspection_cpp/field_types.hpp"
#include "rosidl_typesupport_introspection_cpp/identifier.hpp"
#include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
#include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
#include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace visionnav_interfaces
{

namespace msg
{

namespace rosidl_typesupport_introspection_cpp
{

void TargetOffset_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) visionnav_interfaces::msg::TargetOffset(_init);
}

void TargetOffset_fini_function(void * message_memory)
{
  auto typed_message = static_cast<visionnav_interfaces::msg::TargetOffset *>(message_memory);
  typed_message->~TargetOffset();
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember TargetOffset_message_member_array[3] = {
  {
    "header",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<std_msgs::msg::Header>(),  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(visionnav_interfaces::msg::TargetOffset, header),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "offset_x",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(visionnav_interfaces::msg::TargetOffset, offset_x),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "distance",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(visionnav_interfaces::msg::TargetOffset, distance),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers TargetOffset_message_members = {
  "visionnav_interfaces::msg",  // message namespace
  "TargetOffset",  // message name
  3,  // number of fields
  sizeof(visionnav_interfaces::msg::TargetOffset),
  false,  // has_any_key_member_
  TargetOffset_message_member_array,  // message members
  TargetOffset_init_function,  // function to initialize message memory (memory has to be allocated)
  TargetOffset_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t TargetOffset_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &TargetOffset_message_members,
  get_message_typesupport_handle_function,
  &visionnav_interfaces__msg__TargetOffset__get_type_hash,
  &visionnav_interfaces__msg__TargetOffset__get_type_description,
  &visionnav_interfaces__msg__TargetOffset__get_type_description_sources,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace msg

}  // namespace visionnav_interfaces


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<visionnav_interfaces::msg::TargetOffset>()
{
  return &::visionnav_interfaces::msg::rosidl_typesupport_introspection_cpp::TargetOffset_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, visionnav_interfaces, msg, TargetOffset)() {
  return &::visionnav_interfaces::msg::rosidl_typesupport_introspection_cpp::TargetOffset_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif
