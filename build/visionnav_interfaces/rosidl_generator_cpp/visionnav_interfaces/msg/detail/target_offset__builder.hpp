// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from visionnav_interfaces:msg/TargetOffset.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "visionnav_interfaces/msg/target_offset.hpp"


#ifndef VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__BUILDER_HPP_
#define VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "visionnav_interfaces/msg/detail/target_offset__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace visionnav_interfaces
{

namespace msg
{

namespace builder
{

class Init_TargetOffset_distance
{
public:
  explicit Init_TargetOffset_distance(::visionnav_interfaces::msg::TargetOffset & msg)
  : msg_(msg)
  {}
  ::visionnav_interfaces::msg::TargetOffset distance(::visionnav_interfaces::msg::TargetOffset::_distance_type arg)
  {
    msg_.distance = std::move(arg);
    return std::move(msg_);
  }

private:
  ::visionnav_interfaces::msg::TargetOffset msg_;
};

class Init_TargetOffset_offset_x
{
public:
  explicit Init_TargetOffset_offset_x(::visionnav_interfaces::msg::TargetOffset & msg)
  : msg_(msg)
  {}
  Init_TargetOffset_distance offset_x(::visionnav_interfaces::msg::TargetOffset::_offset_x_type arg)
  {
    msg_.offset_x = std::move(arg);
    return Init_TargetOffset_distance(msg_);
  }

private:
  ::visionnav_interfaces::msg::TargetOffset msg_;
};

class Init_TargetOffset_header
{
public:
  Init_TargetOffset_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_TargetOffset_offset_x header(::visionnav_interfaces::msg::TargetOffset::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_TargetOffset_offset_x(msg_);
  }

private:
  ::visionnav_interfaces::msg::TargetOffset msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::visionnav_interfaces::msg::TargetOffset>()
{
  return visionnav_interfaces::msg::builder::Init_TargetOffset_header();
}

}  // namespace visionnav_interfaces

#endif  // VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__BUILDER_HPP_
