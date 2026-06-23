// generated from rosidl_generator_c/resource/idl__functions.h.em
// with input from visionnav_interfaces:msg/TargetOffset.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "visionnav_interfaces/msg/target_offset.h"


#ifndef VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__FUNCTIONS_H_
#define VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__FUNCTIONS_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stdlib.h>

#include "rosidl_runtime_c/action_type_support_struct.h"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_runtime_c/service_type_support_struct.h"
#include "rosidl_runtime_c/type_description/type_description__struct.h"
#include "rosidl_runtime_c/type_description/type_source__struct.h"
#include "rosidl_runtime_c/type_hash.h"
#include "rosidl_runtime_c/visibility_control.h"
#include "visionnav_interfaces/msg/rosidl_generator_c__visibility_control.h"

#include "visionnav_interfaces/msg/detail/target_offset__struct.h"

/// Initialize msg/TargetOffset message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * visionnav_interfaces__msg__TargetOffset
 * )) before or use
 * visionnav_interfaces__msg__TargetOffset__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
bool
visionnav_interfaces__msg__TargetOffset__init(visionnav_interfaces__msg__TargetOffset * msg);

/// Finalize msg/TargetOffset message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
void
visionnav_interfaces__msg__TargetOffset__fini(visionnav_interfaces__msg__TargetOffset * msg);

/// Create msg/TargetOffset message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * visionnav_interfaces__msg__TargetOffset__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
visionnav_interfaces__msg__TargetOffset *
visionnav_interfaces__msg__TargetOffset__create(void);

/// Destroy msg/TargetOffset message.
/**
 * It calls
 * visionnav_interfaces__msg__TargetOffset__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
void
visionnav_interfaces__msg__TargetOffset__destroy(visionnav_interfaces__msg__TargetOffset * msg);

/// Check for msg/TargetOffset message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
bool
visionnav_interfaces__msg__TargetOffset__are_equal(const visionnav_interfaces__msg__TargetOffset * lhs, const visionnav_interfaces__msg__TargetOffset * rhs);

/// Copy a msg/TargetOffset message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
bool
visionnav_interfaces__msg__TargetOffset__copy(
  const visionnav_interfaces__msg__TargetOffset * input,
  visionnav_interfaces__msg__TargetOffset * output);

/// Retrieve pointer to the hash of the description of this type.
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
const rosidl_type_hash_t *
visionnav_interfaces__msg__TargetOffset__get_type_hash(
  const rosidl_message_type_support_t * type_support);

/// Retrieve pointer to the description of this type.
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
const rosidl_runtime_c__type_description__TypeDescription *
visionnav_interfaces__msg__TargetOffset__get_type_description(
  const rosidl_message_type_support_t * type_support);

/// Retrieve pointer to the single raw source text that defined this type.
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
const rosidl_runtime_c__type_description__TypeSource *
visionnav_interfaces__msg__TargetOffset__get_individual_type_description_source(
  const rosidl_message_type_support_t * type_support);

/// Retrieve pointer to the recursive raw sources that defined the description of this type.
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
const rosidl_runtime_c__type_description__TypeSource__Sequence *
visionnav_interfaces__msg__TargetOffset__get_type_description_sources(
  const rosidl_message_type_support_t * type_support);

/// Initialize array of msg/TargetOffset messages.
/**
 * It allocates the memory for the number of elements and calls
 * visionnav_interfaces__msg__TargetOffset__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
bool
visionnav_interfaces__msg__TargetOffset__Sequence__init(visionnav_interfaces__msg__TargetOffset__Sequence * array, size_t size);

/// Finalize array of msg/TargetOffset messages.
/**
 * It calls
 * visionnav_interfaces__msg__TargetOffset__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
void
visionnav_interfaces__msg__TargetOffset__Sequence__fini(visionnav_interfaces__msg__TargetOffset__Sequence * array);

/// Create array of msg/TargetOffset messages.
/**
 * It allocates the memory for the array and calls
 * visionnav_interfaces__msg__TargetOffset__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
visionnav_interfaces__msg__TargetOffset__Sequence *
visionnav_interfaces__msg__TargetOffset__Sequence__create(size_t size);

/// Destroy array of msg/TargetOffset messages.
/**
 * It calls
 * visionnav_interfaces__msg__TargetOffset__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
void
visionnav_interfaces__msg__TargetOffset__Sequence__destroy(visionnav_interfaces__msg__TargetOffset__Sequence * array);

/// Check for msg/TargetOffset message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
bool
visionnav_interfaces__msg__TargetOffset__Sequence__are_equal(const visionnav_interfaces__msg__TargetOffset__Sequence * lhs, const visionnav_interfaces__msg__TargetOffset__Sequence * rhs);

/// Copy an array of msg/TargetOffset messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_visionnav_interfaces
bool
visionnav_interfaces__msg__TargetOffset__Sequence__copy(
  const visionnav_interfaces__msg__TargetOffset__Sequence * input,
  visionnav_interfaces__msg__TargetOffset__Sequence * output);

#ifdef __cplusplus
}
#endif

#endif  // VISIONNAV_INTERFACES__MSG__DETAIL__TARGET_OFFSET__FUNCTIONS_H_
