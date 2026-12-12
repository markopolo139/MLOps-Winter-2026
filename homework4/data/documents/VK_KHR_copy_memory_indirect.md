# VK_KHR_copy_memory_indirect

## Registry Metadata
- **Extension Name:** VK_KHR_copy_memory_indirect
- **Extension Number:** 550
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Vikram Kushwaha @vkushwaha-nv
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_get_physical_device_properties2+VK_KHR_buffer_device_address),VK_VERSION_1_2
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (9):** VkStridedDeviceAddressRangeKHR, VkAddressCopyFlagBitsKHR, VkAddressCopyFlagsKHR, VkCopyMemoryIndirectCommandKHR, VkCopyMemoryIndirectInfoKHR, VkCopyMemoryToImageIndirectCommandKHR, VkCopyMemoryToImageIndirectInfoKHR, VkPhysicalDeviceCopyMemoryIndirectFeaturesKHR, VkPhysicalDeviceCopyMemoryIndirectPropertiesKHR
- **Introduced Commands (2):** vkCmdCopyMemoryIndirectKHR, vkCmdCopyMemoryToImageIndirectKHR
- **Introduced Enums / Constants (8):** VK_KHR_COPY_MEMORY_INDIRECT_SPEC_VERSION, VK_KHR_COPY_MEMORY_INDIRECT_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COPY_MEMORY_INDIRECT_FEATURES_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COPY_MEMORY_INDIRECT_PROPERTIES_KHR, VK_STRUCTURE_TYPE_COPY_MEMORY_INDIRECT_INFO_KHR, VK_STRUCTURE_TYPE_COPY_MEMORY_TO_IMAGE_INDIRECT_INFO_KHR, VK_PIPELINE_STAGE_2_COPY_INDIRECT_BIT_KHR, VK_FORMAT_FEATURE_2_COPY_IMAGE_INDIRECT_DST_BIT_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-01-25
*Contributors*::
  - Daniel Koch, NVIDIA
  - Vikram Kushwaha, NVIDIA
  - Jeff Bolz, NVIDIA
  - Christoph Kubisch, NVIDIA
  - Stuart Smith, AMD
  - Faith Ekstrand, Collabora
  - Caterina Shablia, Collabora
  - Spencer Fricke, LunarG
  - Matthew Netsch, Qualcomm Technologies, Inc
  - Mike Blumenkrantz, Valve
  - Alyssa Rosenzweig, Valve

### Description

This extension adds support for performing copies between memory and image
regions using indirect parameters that are read by the device from a buffer
during execution.
This functionality may be useful for performing copies where the copy
parameters are not known during the command buffer creation time.

### Version History

  * Revision 1, 2025-01-25 (Daniel Koch, Vikram Kushwaha)
  ** Initial external release
