# VK_EXT_frame_boundary

## Registry Metadata
- **Extension Name:** VK_EXT_frame_boundary
- **Extension Number:** 376
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** James Fitzpatrick @jamesfitzpatrick
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (4):** VkPhysicalDeviceFrameBoundaryFeaturesEXT, VkFrameBoundaryEXT, VkFrameBoundaryFlagBitsEXT, VkFrameBoundaryFlagsEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_FRAME_BOUNDARY_SPEC_VERSION, VK_EXT_FRAME_BOUNDARY_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_FRAME_BOUNDARY_FEATURES_EXT, VK_STRUCTURE_TYPE_FRAME_BOUNDARY_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-06-14
*Contributors*::
  - James Fitzpatrick, Imagination Technologies
  - Hugues Evrard, Google
  - Melih Yasin Yalcin, Google
  - Andrew Garrard, Imagination Technologies
  - Jan-Harald Fredriksen, Arm
  - Vassili Nikolaev, NVIDIA
  - Ting Wei, Huawei

### Description

`VK_EXT_frame_boundary` is a device extension that helps *tools* (such
as debuggers) to group queue submissions per frames in non-trivial
scenarios, typically when `vkQueuePresentKHR` is not a relevant frame
boundary delimiter.

### Version History

  * Revision 0, 2022-01-14 (Hugues Evard)
  ** Initial proposal

  * Revision 1, 2023-06-14 (James Fitzpatrick)
  ** Initial draft
