# VK_KHR_imageless_framebuffer

## Registry Metadata
- **Extension Name:** VK_KHR_imageless_framebuffer
- **Extension Number:** 109
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Tobias Hector @tobias
- **Platform:** cross-platform
- **Depends On:** (((VK_KHR_get_physical_device_properties2+VK_KHR_maintenance2),VK_VERSION_1_1)+VK_KHR_image_format_list),VK_VERSION_1_2
- **Promoted To:** VK_VERSION_1_2
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (4):** VkPhysicalDeviceImagelessFramebufferFeaturesKHR, VkFramebufferAttachmentsCreateInfoKHR, VkFramebufferAttachmentImageInfoKHR, VkRenderPassAttachmentBeginInfoKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (7):** VK_KHR_IMAGELESS_FRAMEBUFFER_SPEC_VERSION, VK_KHR_IMAGELESS_FRAMEBUFFER_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_IMAGELESS_FRAMEBUFFER_FEATURES_KHR, VK_STRUCTURE_TYPE_FRAMEBUFFER_ATTACHMENTS_CREATE_INFO_KHR, VK_STRUCTURE_TYPE_FRAMEBUFFER_ATTACHMENT_IMAGE_INFO_KHR, VK_STRUCTURE_TYPE_RENDER_PASS_ATTACHMENT_BEGIN_INFO_KHR, VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-12-14
*Contributors*::
  - Tobias Hector
  - Graham Wihlidal

### Description

This extension allows framebuffers to be created without the need for
creating images first, allowing more flexibility in how they are used, and
avoiding the need for many of the confusing compatibility rules.

Framebuffers are now created with a small amount of additional metadata
about the image views that will be used in
`VkFramebufferAttachmentsCreateInfoKHR`, and the actual image views are
provided at render pass begin time via
`VkRenderPassAttachmentBeginInfoKHR.`

### Promotion to Vulkan 1.2

All functionality in this extension is included in core Vulkan 1.2, with the
KHR suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2018-12-14 (Tobias Hector)
  ** Internal revisions
