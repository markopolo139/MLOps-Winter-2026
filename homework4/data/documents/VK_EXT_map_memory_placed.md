# VK_EXT_map_memory_placed

## Registry Metadata
- **Extension Name:** VK_EXT_map_memory_placed
- **Extension Number:** 273
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Faith Ekstrand @gfxstrand
- **Platform:** cross-platform
- **Depends On:** VK_KHR_map_memory2,VK_VERSION_1_4
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (3):** VkPhysicalDeviceMapMemoryPlacedFeaturesEXT, VkPhysicalDeviceMapMemoryPlacedPropertiesEXT, VkMemoryMapPlacedInfoEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (7):** VK_EXT_MAP_MEMORY_PLACED_SPEC_VERSION, VK_EXT_MAP_MEMORY_PLACED_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MAP_MEMORY_PLACED_FEATURES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MAP_MEMORY_PLACED_PROPERTIES_EXT, VK_STRUCTURE_TYPE_MEMORY_MAP_PLACED_INFO_EXT, VK_MEMORY_MAP_PLACED_BIT_EXT, VK_MEMORY_UNMAP_RESERVE_BIT_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-03-21
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - Depends on apitext:VK_KHR_map_memory2
  - Interacts with apitext:VK_EXT_external_memory_host
*Contributors*::
  - Faith Ekstrand, Collabora
  - Tobias Hector, AMD
  - James Jones, NVIDIA
  - Georg Lehmann, Valve
  - Derek Lesho, Codeweavers

### Description

This extension allows an application to request that `vkMapMemory2KHR`
attempt to place the memory map at a particular virtual address.

### Version History

  * Revision 1, 2024-01-14 (Faith Ekstrand)
  ** Internal revisions
