# VK_KHR_maintenance10

## Registry Metadata
- **Extension Name:** VK_KHR_maintenance10
- **Extension Number:** 631
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Mike Blumenkrantz @zmike
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (9):** VkPhysicalDeviceMaintenance10FeaturesKHR, VkPhysicalDeviceMaintenance10PropertiesKHR, VkRenderingEndInfoKHR, VkRenderingAttachmentFlagsInfoKHR, VkRenderingAttachmentFlagsKHR, VkRenderingAttachmentFlagBitsKHR, VkResolveImageModeInfoKHR, VkResolveImageFlagsKHR, VkResolveImageFlagBitsKHR
- **Introduced Commands (1):** vkCmdEndRendering2KHR
- **Introduced Enums / Constants (19):** VK_KHR_MAINTENANCE_10_SPEC_VERSION, VK_KHR_MAINTENANCE_10_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MAINTENANCE_10_FEATURES_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MAINTENANCE_10_PROPERTIES_KHR, VK_STRUCTURE_TYPE_RENDERING_ATTACHMENT_FLAGS_INFO_KHR, VK_STRUCTURE_TYPE_RENDERING_END_INFO_KHR, VK_STRUCTURE_TYPE_RESOLVE_IMAGE_MODE_INFO_KHR, VK_ATTACHMENT_DESCRIPTION_RESOLVE_SKIP_TRANSFER_FUNCTION_BIT_KHR, VK_ATTACHMENT_DESCRIPTION_RESOLVE_ENABLE_TRANSFER_FUNCTION_BIT_KHR, VK_RENDERING_LOCAL_READ_CONCURRENT_ACCESS_CONTROL_BIT_KHR, VK_RENDERING_ATTACHMENT_INPUT_ATTACHMENT_FEEDBACK_BIT_KHR, VK_FORMAT_FEATURE_2_DEPTH_COPY_ON_COMPUTE_QUEUE_BIT_KHR, VK_FORMAT_FEATURE_2_DEPTH_COPY_ON_TRANSFER_QUEUE_BIT_KHR, VK_FORMAT_FEATURE_2_STENCIL_COPY_ON_COMPUTE_QUEUE_BIT_KHR, VK_FORMAT_FEATURE_2_STENCIL_COPY_ON_TRANSFER_QUEUE_BIT_KHR, VK_RENDERING_ATTACHMENT_RESOLVE_SKIP_TRANSFER_FUNCTION_BIT_KHR, VK_RENDERING_ATTACHMENT_RESOLVE_ENABLE_TRANSFER_FUNCTION_BIT_KHR, VK_RESOLVE_IMAGE_SKIP_TRANSFER_FUNCTION_BIT_KHR, VK_RESOLVE_IMAGE_ENABLE_TRANSFER_FUNCTION_BIT_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-05-13
*Interactions and External Dependencies*::
  - This extension interacts with ``VK_KHR_format_feature_flags2``
  - This extension interacts with ``VK_EXT_extended_dynamic_state3``
  - This extension interacts with
    ``VK_KHR_dynamic_rendering_local_read``
  - This extension interacts with ``VK_KHR_depth_stencil_resolve``
*Contributors*::
  - Mike Blumenkrantz, Valve
  - Piers Daniell, NVIDIA
  - Hans-Kristian Arntzen, Valve

### Description

`VK_KHR_maintenance10` adds a collection of minor features, none of
which would warrant an entire extension of their own.

The new features are as follows:

  * New image format feature bits that indicate support for copying depth or
    stencil aspects using non-graphics queue families
  * If `vkCmdSetSampleMaskEXT` is called with `pSampleMask` set to
    `NULL`, it is treated as if the mask has all bits set to `1`.
  * Add vkCmdEndRendering2KHR as an extensible version of vkCmdEndRendering
  * Add input attachment information to dynamic rendering
  * Require that vertex inputs follow sRGB encoding when those formats are
    used, instead of being underspecified.
  * Add a query to determine if sRGB images are resolved in nonlinear or
    linear space by default
  * Add an optional feature to allow applications to override the default
    sRGB resolve behavior
  * Add resolve mode and depth-stencil resolve support to
    `vkCmdResolveImage2` to bring it in-line with render pass attachment
    resolves

### Issues

None.

### Version History

  * Revision 1, 2025-05-13 (Mike Blumenkrantz)
  ** Initial revision
