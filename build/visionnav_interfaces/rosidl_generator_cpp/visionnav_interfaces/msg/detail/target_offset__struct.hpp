// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from visionnav_interfaces:msg/TargetOffset.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "visionnav_interfaces/msg/target_offset.hpp"


#ifndef VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__STRUCT_HPP_
#define VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__visionnav_interfaces__msg__TargetOffset __attribute__((deprecated))
#else
# define DEPRECATED__visionnav_interfaces__msg__TargetOffset __declspec(deprecated)
#endif

namespace visionnav_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct TargetOffset_
{
  using Type = TargetOffset_<ContainerAllocator>;

  explicit TargetOffset_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->offset_x = 0.0f;
      this->distance = 0.0f;
    }
  }

  explicit TargetOffset_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->offset_x = 0.0f;
      this->distance = 0.0f;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _offset_x_type =
    float;
  _offset_x_type offset_x;
  using _distance_type =
    float;
  _distance_type distance;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__offset_x(
    const float & _arg)
  {
    this->offset_x = _arg;
    return *this;
  }
  Type & set__distance(
    const float & _arg)
  {
    this->distance = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    visionnav_interfaces::msg::TargetOffset_<ContainerAllocator> *;
  using ConstRawPtr =
    const visionnav_interfaces::msg::TargetOffset_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<visionnav_interfaces::msg::TargetOffset_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<visionnav_interfaces::msg::TargetOffset_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      visionnav_interfaces::msg::TargetOffset_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<visionnav_interfaces::msg::TargetOffset_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      visionnav_interfaces::msg::TargetOffset_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<visionnav_interfaces::msg::TargetOffset_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<visionnav_interfaces::msg::TargetOffset_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<visionnav_interfaces::msg::TargetOffset_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__visionnav_interfaces__msg__TargetOffset
    std::shared_ptr<visionnav_interfaces::msg::TargetOffset_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__visionnav_interfaces__msg__TargetOffset
    std::shared_ptr<visionnav_interfaces::msg::TargetOffset_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const TargetOffset_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->offset_x != other.offset_x) {
      return false;
    }
    if (this->distance != other.distance) {
      return false;
    }
    return true;
  }
  bool operator!=(const TargetOffset_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct TargetOffset_

// alias to use template instance with default allocator
using TargetOffset =
  visionnav_interfaces::msg::TargetOffset_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace visionnav_interfaces

#endif  // VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__STRUCT_HPP_
