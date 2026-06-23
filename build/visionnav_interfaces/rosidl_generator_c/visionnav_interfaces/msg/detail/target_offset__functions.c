// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from visionnav_interfaces:msg/TargetOffset.idl
// generated code does not contain a copyright notice
#include "visionnav_interfaces/msg/detail/target_offset__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"

bool
visionnav_interfaces__msg__TargetOffset__init(visionnav_interfaces__msg__TargetOffset * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    visionnav_interfaces__msg__TargetOffset__fini(msg);
    return false;
  }
  // offset_x
  // distance
  return true;
}

void
visionnav_interfaces__msg__TargetOffset__fini(visionnav_interfaces__msg__TargetOffset * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // offset_x
  // distance
}

bool
visionnav_interfaces__msg__TargetOffset__are_equal(const visionnav_interfaces__msg__TargetOffset * lhs, const visionnav_interfaces__msg__TargetOffset * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__are_equal(
      &(lhs->header), &(rhs->header)))
  {
    return false;
  }
  // offset_x
  if (lhs->offset_x != rhs->offset_x) {
    return false;
  }
  // distance
  if (lhs->distance != rhs->distance) {
    return false;
  }
  return true;
}

bool
visionnav_interfaces__msg__TargetOffset__copy(
  const visionnav_interfaces__msg__TargetOffset * input,
  visionnav_interfaces__msg__TargetOffset * output)
{
  if (!input || !output) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__copy(
      &(input->header), &(output->header)))
  {
    return false;
  }
  // offset_x
  output->offset_x = input->offset_x;
  // distance
  output->distance = input->distance;
  return true;
}

visionnav_interfaces__msg__TargetOffset *
visionnav_interfaces__msg__TargetOffset__create(void)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  visionnav_interfaces__msg__TargetOffset * msg = (visionnav_interfaces__msg__TargetOffset *)allocator.allocate(sizeof(visionnav_interfaces__msg__TargetOffset), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(visionnav_interfaces__msg__TargetOffset));
  bool success = visionnav_interfaces__msg__TargetOffset__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
visionnav_interfaces__msg__TargetOffset__destroy(visionnav_interfaces__msg__TargetOffset * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    visionnav_interfaces__msg__TargetOffset__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
visionnav_interfaces__msg__TargetOffset__Sequence__init(visionnav_interfaces__msg__TargetOffset__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  visionnav_interfaces__msg__TargetOffset * data = NULL;

  if (size) {
    data = (visionnav_interfaces__msg__TargetOffset *)allocator.zero_allocate(size, sizeof(visionnav_interfaces__msg__TargetOffset), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = visionnav_interfaces__msg__TargetOffset__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        visionnav_interfaces__msg__TargetOffset__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
visionnav_interfaces__msg__TargetOffset__Sequence__fini(visionnav_interfaces__msg__TargetOffset__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      visionnav_interfaces__msg__TargetOffset__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

visionnav_interfaces__msg__TargetOffset__Sequence *
visionnav_interfaces__msg__TargetOffset__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  visionnav_interfaces__msg__TargetOffset__Sequence * array = (visionnav_interfaces__msg__TargetOffset__Sequence *)allocator.allocate(sizeof(visionnav_interfaces__msg__TargetOffset__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = visionnav_interfaces__msg__TargetOffset__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
visionnav_interfaces__msg__TargetOffset__Sequence__destroy(visionnav_interfaces__msg__TargetOffset__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    visionnav_interfaces__msg__TargetOffset__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
visionnav_interfaces__msg__TargetOffset__Sequence__are_equal(const visionnav_interfaces__msg__TargetOffset__Sequence * lhs, const visionnav_interfaces__msg__TargetOffset__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!visionnav_interfaces__msg__TargetOffset__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
visionnav_interfaces__msg__TargetOffset__Sequence__copy(
  const visionnav_interfaces__msg__TargetOffset__Sequence * input,
  visionnav_interfaces__msg__TargetOffset__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(visionnav_interfaces__msg__TargetOffset);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    visionnav_interfaces__msg__TargetOffset * data =
      (visionnav_interfaces__msg__TargetOffset *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!visionnav_interfaces__msg__TargetOffset__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          visionnav_interfaces__msg__TargetOffset__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!visionnav_interfaces__msg__TargetOffset__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
