# VK_EXT_dynamic_rendering_unused_attachments

## Registry Metadata
- **Extension Name:** VK_EXT_dynamic_rendering_unused_attachments
- **Extension Number:** 500
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Piers Daniell @pdaniell-nv
- **Platform:** cross-platform
- **Depends On:** ((VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_KHR_dynamic_rendering),VK_VERSION_1_3
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_DYNAMIC_RENDERING_UNUSED_ATTACHMENTS_SPEC_VERSION, VK_EXT_DYNAMIC_RENDERING_UNUSED_ATTACHMENTS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DYNAMIC_RENDERING_UNUSED_ATTACHMENTS_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-05-22
*IP Status*::
    No known IP claims.
*Contributors*::
  - Daniel Story, Nintendo
  - Hans-Kristian Arntzen, Valve
  - Jan-Harald Fredriksen, Arm
  - James Fitzpatrick, Imagination Technologies
  - Pan Gao, Huawei Technologies
  - Ricardo Garcia, Igalia
  - Stu Smith, AMD

### Description

This extension lifts some restrictions in the
``VK_KHR_dynamic_rendering`` extension to allow render pass instances
and bound pipelines within those render pass instances to have an unused
attachment specified in one but not the other.
It also allows pipelines to use different formats in a render pass as long
the attachment is NULL.

### Issues

None.

### Version History

  * Revision 1, 2023-05-22 (Piers Daniell)
  ** Internal revisions
