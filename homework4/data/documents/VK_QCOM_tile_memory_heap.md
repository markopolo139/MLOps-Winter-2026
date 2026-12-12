# VK_QCOM_tile_memory_heap

## Registry Metadata
- **Extension Name:** VK_QCOM_tile_memory_heap
- **Extension Number:** 548
- **Type:** device
- **Author / Vendor:** QCOM
- **Contact:** Patrick Boyle @pboyleQCOM
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_get_memory_requirements2+VK_KHR_get_physical_device_properties2),VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (5):** VkPhysicalDeviceTileMemoryHeapFeaturesQCOM, VkPhysicalDeviceTileMemoryHeapPropertiesQCOM, VkTileMemoryRequirementsQCOM, VkTileMemoryBindInfoQCOM, VkTileMemorySizeInfoQCOM
- **Introduced Commands (1):** vkCmdBindTileMemoryQCOM
- **Introduced Enums / Constants (11):** VK_QCOM_TILE_MEMORY_HEAP_SPEC_VERSION, VK_QCOM_TILE_MEMORY_HEAP_EXTENSION_NAME, VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM, VK_BUFFER_USAGE_TILE_MEMORY_BIT_QCOM, VK_BUFFER_USAGE_2_TILE_MEMORY_BIT_QCOM, VK_IMAGE_USAGE_TILE_MEMORY_BIT_QCOM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_TILE_MEMORY_HEAP_FEATURES_QCOM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_TILE_MEMORY_HEAP_PROPERTIES_QCOM, VK_STRUCTURE_TYPE_TILE_MEMORY_REQUIREMENTS_QCOM, VK_STRUCTURE_TYPE_TILE_MEMORY_BIND_INFO_QCOM, VK_STRUCTURE_TYPE_TILE_MEMORY_SIZE_INFO_QCOM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-05-05
*Interactions and External Dependencies*::
  - Interacts with ``VK_QCOM_tile_properties``
  - Interacts with ``VK_QCOM_tile_shading``
*Contributors*::
  - Patrick Boyle, Qualcomm Technologies, Inc.
  - Matthew Netsch, Qualcomm Technologies, Inc.
  - Srihari Babu Alla, Qualcomm Technologies, Inc.
  - Kevin Matlage, Qualcomm Technologies, Inc.

### Description

This extension adds a new memory heap which allows applications to allocate
and manage tile memory.
A tile memory heap is denoted by the new
`VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property.
Memory contents within this heap behave differently than other heaps and
only persist its memory contents within a command buffer submission batch
boundary.
This boundary may be extended to a queue submit boundary by querying
`queueSubmitBoundary` in the new
`VkPhysicalDeviceTileMemoryHeapPropertiesQCOM` structure.

Tile memory from this heap can be bound to VkImages or VkBuffers.
The following new usage flags `VK_IMAGE_USAGE_TILE_MEMORY_BIT_QCOM`,
`VK_BUFFER_USAGE_TILE_MEMORY_BIT_QCOM`,
`VK_BUFFER_USAGE_2_TILE_MEMORY_BIT_QCOM` were added for this.
A new extended structure is added to get memory requirements for tile memory
`VkTileMemoryRequirementsQCOM.`

A new command is added to bind tile memory to a command buffer in order to
access and persist tile memory contents while executing commands
`vkCmdBindTileMemoryQCOM.`

This extension can be used in combination with
`VK_QCOM_tile_properties` with the new structure
`VkTileMemorySizeInfoQCOM.`

### Issues

None.

### Version History

  * Revision 1, 2025-03-26 (Patrick Boyle)
  ** Initial version
