# VK_NV_copy_memory_indirect

## Registry Metadata
- **Extension Name:** VK_NV_copy_memory_indirect
- **Extension Number:** 427
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Vikram Kushwaha @vkushwaha-nv
- **Platform:** cross-platform
- **Depends On:** ((VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_KHR_buffer_device_address),VK_VERSION_1_2
- **Promoted To:** VK_KHR_copy_memory_indirect
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (4):** VkCopyMemoryIndirectCommandNV, VkCopyMemoryToImageIndirectCommandNV, VkPhysicalDeviceCopyMemoryIndirectFeaturesNV, VkPhysicalDeviceCopyMemoryIndirectPropertiesNV
- **Introduced Commands (2):** vkCmdCopyMemoryIndirectNV, vkCmdCopyMemoryToImageIndirectNV
- **Introduced Enums / Constants (4):** VK_NV_COPY_MEMORY_INDIRECT_SPEC_VERSION, VK_NV_COPY_MEMORY_INDIRECT_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COPY_MEMORY_INDIRECT_FEATURES_NV, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COPY_MEMORY_INDIRECT_PROPERTIES_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-10-14
*Contributors*::
  - Vikram Kushwaha, NVIDIA
  - Jeff Bolz, NVIDIA
  - Christoph Kubisch, NVIDIA
  - Daniel Koch, NVIDIA

### Description

This extension adds support for performing copies between memory and image
regions using indirect parameters that are read by the device from a buffer
during execution.
This functionality may be useful for performing copies where the copy
parameters are not known during the command buffer creation time.

### Version History

  * Revision 1, 2022-10-14 (Vikram Kushwaha)
  ** Initial draft
