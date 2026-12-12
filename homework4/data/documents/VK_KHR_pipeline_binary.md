# VK_KHR_pipeline_binary

## Registry Metadata
- **Extension Name:** VK_KHR_pipeline_binary
- **Extension Number:** 484
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Stu Smith @stu-s
- **Platform:** cross-platform
- **Depends On:** VK_VERSION_1_4,VK_KHR_extended_flags,VK_KHR_maintenance5
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (13):** VkPhysicalDevicePipelineBinaryFeaturesKHR, VkPhysicalDevicePipelineBinaryPropertiesKHR, VkDevicePipelineBinaryInternalCacheControlKHR, VkPipelineBinaryKHR, VkPipelineBinaryKeyKHR, VkPipelineBinaryDataKHR, VkPipelineBinaryKeysAndDataKHR, VkPipelineBinaryCreateInfoKHR, VkPipelineBinaryInfoKHR, VkReleaseCapturedPipelineDataInfoKHR, VkPipelineBinaryDataInfoKHR, VkPipelineCreateInfoKHR, VkPipelineBinaryHandlesInfoKHR
- **Introduced Commands (5):** vkCreatePipelineBinariesKHR, vkDestroyPipelineBinaryKHR, vkGetPipelineKeyKHR, vkGetPipelineBinaryDataKHR, vkReleaseCapturedPipelineDataKHR
- **Introduced Enums / Constants (17):** VK_KHR_PIPELINE_BINARY_SPEC_VERSION, VK_KHR_PIPELINE_BINARY_EXTENSION_NAME, VK_MAX_PIPELINE_BINARY_KEY_SIZE_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PIPELINE_BINARY_FEATURES_KHR, VK_STRUCTURE_TYPE_PIPELINE_BINARY_CREATE_INFO_KHR, VK_STRUCTURE_TYPE_PIPELINE_BINARY_INFO_KHR, VK_STRUCTURE_TYPE_PIPELINE_BINARY_KEY_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PIPELINE_BINARY_PROPERTIES_KHR, VK_STRUCTURE_TYPE_RELEASE_CAPTURED_PIPELINE_DATA_INFO_KHR, VK_STRUCTURE_TYPE_PIPELINE_BINARY_DATA_INFO_KHR, VK_STRUCTURE_TYPE_PIPELINE_CREATE_INFO_KHR, VK_STRUCTURE_TYPE_DEVICE_PIPELINE_BINARY_INTERNAL_CACHE_CONTROL_KHR, VK_STRUCTURE_TYPE_PIPELINE_BINARY_HANDLES_INFO_KHR, VK_OBJECT_TYPE_PIPELINE_BINARY_KHR, VK_PIPELINE_BINARY_MISSING_KHR, VK_ERROR_NOT_ENOUGH_SPACE_KHR, VK_PIPELINE_CREATE_2_CAPTURE_DATA_BIT_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-07-01
*Contributors*::
  - Stu Smith, AMD
  - Tobias Hector, AMD
  - Alan Harrison, AMD
  - Maciej Jesionowski, AMD
  - Younggwan Kim, Arm
  - Jan-Harald Fredriksen, Arm
  - Ting Wei, Arm
  - Chris Glover, Google
  - Shahbaz Youssefi, Google
  - Jakub Kuderski, Google
  - Piotr Byszewski, Mobica
  - Piers Daniell, NVIDIA
  - Ralph Potter, Samsung
  - Matthew Netsch, Qualcomm
  - Hans-Kristian Arntzen, Valve
  - Samuel Pitoiset, Valve
  - Tatsuyuki Ishi, Valve

### Description

This extension provides a method to obtain binary data associated with
individual pipelines such that applications can manage caching themselves
instead of using VkPipelineCache objects.

### Version History

  * Revision 1, 2021-12-10 (Chris Glover)
  ** Initial draft.
