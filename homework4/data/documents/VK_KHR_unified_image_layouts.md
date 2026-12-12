# VK_KHR_unified_image_layouts

## Registry Metadata
- **Extension Name:** VK_KHR_unified_image_layouts
- **Extension Number:** 528
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Shahbaz Youssefi @syoussefi
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (2):** VkPhysicalDeviceUnifiedImageLayoutsFeaturesKHR, VkAttachmentFeedbackLoopInfoEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_KHR_UNIFIED_IMAGE_LAYOUTS_SPEC_VERSION, VK_KHR_UNIFIED_IMAGE_LAYOUTS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_UNIFIED_IMAGE_LAYOUTS_FEATURES_KHR, VK_STRUCTURE_TYPE_ATTACHMENT_FEEDBACK_LOOP_INFO_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-10-15
*Interactions and External Dependencies*::
  - This extension interacts with
    ``VK_EXT_attachment_feedback_loop_layout``
  - This extension interacts with ``VK_KHR_video_decode_queue``
  - This extension interacts with ``VK_KHR_video_encode_queue``
  - This extension interacts with
    ``VK_KHR_video_encode_quantization_map``

*Contributors*::
  - Ahmed Abdelkhalek, AMD
  - Tobias Hector, AMD
  - Jan-Harald Fredriksen, ARM
  - Ting Wei, ARM
  - Faith Ekstrand, Collabora
  - Lina Versace, Google
  - Shahbaz Youssefi, Google
  - James Fitzpatrick, Imagination
  - Daniel Story, Nintendo
  - James Jones, NVIDIA
  - Jeff Juliano, NVIDIA
  - Piers Daniell, NVIDIA
  - Tony Zlatinski, NVIDIA
  - Matthew Netsch, Qualcomm
  - Patrick Boyle, Qualcomm
  - Daniel Rakos, RasterGrid
  - Ralph Potter, Samsung
  - Hans-Kristian Arntzen, VALVE
  - Samuel Pitoiset, VALVE

### Description

This extension significantly simplifies synchronization in Vulkan by
removing the need for image layout transitions in most cases.
In particular, it guarantees that using the `VK_IMAGE_LAYOUT_GENERAL` layout
everywhere possible is just as efficient as using the other layouts.

### Version History

  * Revision 1, 2024-10-15 (Shahbaz Youssefi)
  ** Initial revision
