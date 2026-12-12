# VK_NV_internal_handle

## Registry Metadata
- **Extension Name:** VK_NV_internal_handle
- **Extension Number:** 668
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Chris Lentini @clentini
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkInternalHandleNV
- **Introduced Commands (4):** vkGetPhysicalDeviceInternalHandleNV, vkGetDeviceInternalHandleNV, vkGetQueueInternalHandleNV, vkGetCommandBufferInternalHandleNV
- **Introduced Enums / Constants (2):** VK_NV_INTERNAL_HANDLE_SPEC_VERSION, VK_NV_INTERNAL_HANDLE_EXTENSION_NAME

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-10-27
*IP Status*::
    No known IP claims.
*Contributors*::
  - Chris Lentini, NVIDIA

### Description

This extension provides a mechanism for applications to obtain opaque
internal driver handles for certain Vulkan objects.
These handles are not consumed by any Vulkan command.
Applications must not dereference them, and must only pass them to
external APIs that accept them.

The extension defines `VkInternalHandleNV` and adds four commands for
obtaining internal handles from different dispatchable object types:

  * `vkGetPhysicalDeviceInternalHandleNV` for `VkPhysicalDevice`
  * `vkGetDeviceInternalHandleNV` for `VkDevice`
  * `vkGetQueueInternalHandleNV` for `VkQueue`
  * `vkGetCommandBufferInternalHandleNV` for `VkCommandBuffer`

See the  NV Internal Handles chapter for details of
handle lifetime, synchronization requirements, and command buffer query
states.

### Issues

None.

### Version History

  * Revision 1, 2026-10-27 (Chris Lentini)
  ** Initial revision
