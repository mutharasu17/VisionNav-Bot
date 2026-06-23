// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from visionnav_interfaces:msg/TargetOffset.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "visionnav_interfaces/msg/target_offset.hpp"


#ifndef VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__TRAITS_HPP_
#define VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "visionnav_interfaces/msg/detail/target_offset__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"

namespace visionnav_interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const TargetOffset & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: offset_x
  {
    out << "offset_x: ";
    rosidl_generator_traits::value_to_yaml(msg.offset_x, out);
    out << ", ";
  }

  // member: distance
  {
    out << "distance: ";
    rosidl_generator_traits::value_to_yaml(msg.distance, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const TargetOffset & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: header
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "header:\n";
    to_block_style_yaml(msg.header, out, indentation + 2);
  }

  // member: offset_x
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "offset_x: ";
    rosidl_generator_traits::value_to_yaml(msg.offset_x, out);
    out << "\n";
  }

  // member: distance
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "distance: ";
    rosidl_generator_traits::value_to_yaml(msg.distance, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const TargetOffset & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace visionnav_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use visionnav_interfaces::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const visionnav_interfaces::msg::TargetOffset & msg,
  std::ostream & out, size_t indentation = 0)
{
  visionnav_interfaces::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use visionnav_interfaces::msg::to_yaml() instead")]]
inline std::string to_yaml(const visionnav_interfaces::msg::TargetOffset & msg)
{
  return visionnav_interfaces::msg::to_yaml(msg);
}

template<>
inline const char * data_type<visionnav_interfaces::msg::TargetOffset>()
{
  return "visionnav_interfaces::msg::TargetOffset";
}

template<>
inline const char * name<visionnav_interfaces::msg::TargetOffset>()
{
  return "visionnav_interfaces/msg/TargetOffset";
}

template<>
struct has_fixed_size<visionnav_interfaces::msg::TargetOffset>
  : std::integral_constant<bool, has_fixed_size<std_msgs::msg::Header>::value> {};

template<>
struct has_bounded_size<visionnav_interfaces::msg::TargetOffset>
  : std::integral_constant<bool, has_bounded_size<std_msgs::msg::Header>::value> {};

template<>
struct is_message<visionnav_interfaces::msg::TargetOffset>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__TRAITS_HPP_
