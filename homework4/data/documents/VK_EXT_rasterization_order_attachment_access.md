# VK_EXT_rasterization_order_attachment_access

## Registry Metadata
- **Extension Name:** VK_EXT_rasterization_order_attachment_access
- **Extension Number:** 464
- **Type:** device
- **Author / Vendor:** ARM
- **Contact:** Jan-Harald Fredriksen @janharaldfredriksen-arm
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (3):** VkPhysicalDeviceRasterizationOrderAttachmentAccessFeaturesEXT, VkPipelineColorBlendStateCreateFlagBits, VkPipelineDepthStencilStateCreateFlagBits
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (9):** VK_EXT_RASTERIZATION_ORDER_ATTACHMENT_ACCESS_SPEC_VERSION, VK_EXT_RASTERIZATION_ORDER_ATTACHMENT_ACCESS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_RASTERIZATION_ORDER_ATTACHMENT_ACCESS_FEATURES_EXT, VK_PIPELINE_COLOR_BLEND_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_ACCESS_BIT_EXT, VK_PIPELINE_DEPTH_STENCIL_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_DEPTH_ACCESS_BIT_EXT, VK_PIPELINE_DEPTH_STENCIL_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_STENCIL_ACCESS_BIT_EXT, VK_SUBPASS_DESCRIPTION_RASTERIZATION_ORDER_ATTACHMENT_COLOR_ACCESS_BIT_EXT, VK_SUBPASS_DESCRIPTION_RASTERIZATION_ORDER_ATTACHMENT_DEPTH_ACCESS_BIT_EXT, VK_SUBPASS_DESCRIPTION_RASTERIZATION_ORDER_ATTACHMENT_STENCIL_ACCESS_BIT_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-01-16
*IP Status*::
    No known IP claims.
*Contributors*::
  - Tobias Hector, AMD
  - Jan-Harald Fredriksen, Arm

### Description

This extension extends the mechanism of input attachments to allow access to
framebuffer attachments that are used both as input and as color or
depth/stencil attachments from one fragment to the next, in rasterization
order, without explicit synchronization.

### Examples

None.

### Version History

  * Revision 1, 2022-07-04 (Jan-Harald Fredriksen)
  ** Initial draft
  ** Updated Issues section 2026-01-16
