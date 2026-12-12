# VK_KHR_map_memory2

## Registry Metadata
- **Extension Name:** VK_KHR_map_memory2
- **Extension Number:** 272
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Faith Ekstrand @gfxstrand
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** VK_VERSION_1_4
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (4):** VkMemoryMapInfoKHR, VkMemoryUnmapInfoKHR, VkMemoryUnmapFlagBitsKHR, VkMemoryUnmapFlagsKHR
- **Introduced Commands (2):** vkMapMemory2KHR, vkUnmapMemory2KHR
- **Introduced Enums / Constants (4):** VK_KHR_MAP_MEMORY_2_SPEC_VERSION, VK_KHR_MAP_MEMORY_2_EXTENSION_NAME, VK_STRUCTURE_TYPE_MEMORY_MAP_INFO_KHR, VK_STRUCTURE_TYPE_MEMORY_UNMAP_INFO_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-03-14
*Interactions and External Dependencies*::
  - None
*Contributors*::
  - Faith Ekstrand, Collabora
  - Tobias Hector, AMD

### Description

This extension provides extensible versions of the Vulkan memory map and
unmap commands.
The new commands are functionally identical to the core commands, except
that their parameters are specified using extensible structures that can be
used to pass extension-specific information.

### Promotion to Vulkan 1.4

Functionality in this extension is included in core Vulkan 1.4 with the KHR
suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 0, 2022-08-03 (Faith Ekstrand)
  ** Internal revisions
  * Revision 1, 2023-03-14
  ** Public release
