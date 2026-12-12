# VK_EXT_pageable_device_local_memory

## Registry Metadata
- **Extension Name:** VK_EXT_pageable_device_local_memory
- **Extension Number:** 413
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Piers Daniell @pdaniell-nv
- **Platform:** cross-platform
- **Depends On:** VK_EXT_memory_priority
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDevicePageableDeviceLocalMemoryFeaturesEXT
- **Introduced Commands (1):** vkSetDeviceMemoryPriorityEXT
- **Introduced Enums / Constants (3):** VK_EXT_PAGEABLE_DEVICE_LOCAL_MEMORY_SPEC_VERSION, VK_EXT_PAGEABLE_DEVICE_LOCAL_MEMORY_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PAGEABLE_DEVICE_LOCAL_MEMORY_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-08-24
*Contributors*::
  - Hans-Kristian Arntzen, Valve
  - Axel Gneiting, id Software
  - Billy Khan, id Software
  - Daniel Koch, NVIDIA
  - Chris Lentini, NVIDIA
  - Joshua Schnarr, NVIDIA
  - Stu Smith, AMD

### Description

Vulkan is frequently implemented on multi-user and multi-process operating
systems where the device-local memory can be shared by more than one
process.
On such systems the size of the device-local memory available to the
application may not be the full size of the memory heap at all times.
In order for these operating systems to support multiple applications the
device-local memory is virtualized and paging is used to move memory between
device-local and host-local memory heaps, transparent to the application.

The current Vulkan Specification does not expose this behavior well and may
cause applications to make suboptimal memory choices when allocating memory.
For example, in a system with multiple applications running, the application
may think that device-local memory is full and revert to making
performance-sensitive allocations from host-local memory.
In reality the memory heap might not have been full, it just appeared to be
at the time memory consumption was queried, and a device-local allocation
would have succeeded.
A well designed operating system that implements pageable device-local
memory will try to have all memory allocations for the foreground
application paged into device-local memory, and paged out for other
applications as needed when not in use.

When this extension is exposed by the Vulkan implementation it indicates to
the application that the operating system implements pageable device-local
memory and the application should adjust its memory allocation strategy
accordingly.
The extension also exposes a new `vkSetDeviceMemoryPriorityEXT` function
to allow the application to dynamically adjust the priority of existing
memory allocations based on its current needs.
This will help the operating system page out lower priority memory
allocations before higher priority allocations when needed.
It will also help the operating system decide which memory allocations to
page back into device-local memory first.

To take best advantage of pageable device-local memory the application must
create the Vulkan device with the
`VkPhysicalDevicePageableDeviceLocalMemoryFeaturesEXT`::`pageableDeviceLocalMemory`
feature enabled.
When enabled the Vulkan implementation will allow device-local memory
allocations to be paged in and out by the operating system, and may not
return VK_ERROR_OUT_OF_DEVICE_MEMORY even if device-local memory appears to
be full, but will instead page this, or other allocations, out to make room.
The Vulkan implementation will also ensure that host-local memory
allocations will never be promoted to device-local memory by the operating
system, or consume device-local memory.

### Version History

  * Revision 1, 2021-08-24 (Piers Daniell)
  ** Initial revision
