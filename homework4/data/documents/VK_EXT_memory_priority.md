# VK_EXT_memory_priority

## Registry Metadata
- **Extension Name:** VK_EXT_memory_priority
- **Extension Number:** 239
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (2):** VkPhysicalDeviceMemoryPriorityFeaturesEXT, VkMemoryPriorityAllocateInfoEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_MEMORY_PRIORITY_SPEC_VERSION, VK_EXT_MEMORY_PRIORITY_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MEMORY_PRIORITY_FEATURES_EXT, VK_STRUCTURE_TYPE_MEMORY_PRIORITY_ALLOCATE_INFO_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-10-08
*Contributors*::
  - Jeff Bolz, NVIDIA
  - Jeff Juliano, NVIDIA

### Description

This extension adds a `priority` value specified at memory allocation
time.
On some systems with both device-local and non-device-local memory heaps,
the implementation may transparently move memory from one heap to another
when a heap becomes full (for example, when the total memory used across all
processes exceeds the size of the heap).
In such a case, this priority value may be used to determine which
allocations are more likely to remain in device-local memory.

### Version History

  * Revision 1, 2018-10-08 (Jeff Bolz)
  ** Initial revision
