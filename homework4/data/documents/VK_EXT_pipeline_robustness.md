# VK_EXT_pipeline_robustness

## Registry Metadata
- **Extension Name:** VK_EXT_pipeline_robustness
- **Extension Number:** 69
- **Type:** device
- **Author / Vendor:** IMG
- **Contact:** Jarred Davies
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_4
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (5):** VkPhysicalDevicePipelineRobustnessFeaturesEXT, VkPhysicalDevicePipelineRobustnessPropertiesEXT, VkPipelineRobustnessCreateInfoEXT, VkPipelineRobustnessBufferBehaviorEXT, VkPipelineRobustnessImageBehaviorEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (13):** VK_EXT_PIPELINE_ROBUSTNESS_SPEC_VERSION, VK_EXT_PIPELINE_ROBUSTNESS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PIPELINE_ROBUSTNESS_CREATE_INFO_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PIPELINE_ROBUSTNESS_FEATURES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PIPELINE_ROBUSTNESS_PROPERTIES_EXT, VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_DEVICE_DEFAULT_EXT, VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_DISABLED_EXT, VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS_EXT, VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_ROBUST_BUFFER_ACCESS_2_EXT, VK_PIPELINE_ROBUSTNESS_IMAGE_BEHAVIOR_DEVICE_DEFAULT_EXT, VK_PIPELINE_ROBUSTNESS_IMAGE_BEHAVIOR_DISABLED_EXT, VK_PIPELINE_ROBUSTNESS_IMAGE_BEHAVIOR_ROBUST_IMAGE_ACCESS_EXT, VK_PIPELINE_ROBUSTNESS_IMAGE_BEHAVIOR_ROBUST_IMAGE_ACCESS_2_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-07-12
*Interactions and External Dependencies*::
  - Interacts with ``VK_EXT_robustness2``
  - Interacts with ``VK_EXT_image_robustness``
  - Interacts with ``VK_KHR_ray_tracing_pipeline``
*Contributors*::
  - Jarred Davies, Imagination Technologies
  - Alex Walters, Imagination Technologies
  - Piers Daniell, NVIDIA
  - Graeme Leese, Broadcom Corporation
  - Jeff Leger, Qualcomm Technologies, Inc.
  - Faith Ekstrand, Intel
  - Lionel Landwerlin, Intel
  - Shahbaz Youssefi, Google, Inc.

### Description

This extension allows users to request robustness on a per-pipeline stage
basis.

As  `robustBufferAccess` and other
robustness features may have an adverse effect on performance, this
extension is designed to allow users to request robust behavior only where
it may be needed.

### Promotion to Vulkan 1.4

Functionality in this extension is included in core Vulkan 1.4 with the EXT
suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2022-07-12 (Jarred Davies)
  ** Initial version
