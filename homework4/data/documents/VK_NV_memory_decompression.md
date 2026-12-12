# VK_NV_memory_decompression

## Registry Metadata
- **Extension Name:** VK_NV_memory_decompression
- **Extension Number:** 428
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Vikram Kushwaha @vkushwaha-nv
- **Platform:** cross-platform
- **Depends On:** ((VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_KHR_buffer_device_address),VK_VERSION_1_2
- **Promoted To:** VK_EXT_memory_decompression
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (5):** VkMemoryDecompressionMethodFlagBitsNV, VkMemoryDecompressionMethodFlagsNV, VkDecompressMemoryRegionNV, VkPhysicalDeviceMemoryDecompressionFeaturesNV, VkPhysicalDeviceMemoryDecompressionPropertiesNV
- **Introduced Commands (2):** vkCmdDecompressMemoryNV, vkCmdDecompressMemoryIndirectCountNV
- **Introduced Enums / Constants (4):** VK_NV_MEMORY_DECOMPRESSION_SPEC_VERSION, VK_NV_MEMORY_DECOMPRESSION_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MEMORY_DECOMPRESSION_FEATURES_NV, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MEMORY_DECOMPRESSION_PROPERTIES_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-01-31
*Contributors*::
  - Vikram Kushwaha, NVIDIA
  - Jeff Bolz, NVIDIA
  - Christoph Kubisch, NVIDIA
  - Piers Daniell, NVIDIA

### Description

This extension adds support for performing memory to memory decompression.

### Version History

  * Revision 1, 2022-01-31 (Vikram Kushwaha)
  ** Initial draft
