# VK_KHR_video_decode_vp9

## Registry Metadata
- **Extension Name:** VK_KHR_video_decode_vp9
- **Extension Number:** 515
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Ahmed Abdelkhalek @aabdelkh
- **Platform:** cross-platform
- **Depends On:** VK_KHR_video_decode_queue
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (4):** VkPhysicalDeviceVideoDecodeVP9FeaturesKHR, VkVideoDecodeVP9ProfileInfoKHR, VkVideoDecodeVP9CapabilitiesKHR, VkVideoDecodeVP9PictureInfoKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (8):** VK_KHR_VIDEO_DECODE_VP9_SPEC_VERSION, VK_KHR_VIDEO_DECODE_VP9_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VIDEO_DECODE_VP9_FEATURES_KHR, VK_STRUCTURE_TYPE_VIDEO_DECODE_VP9_CAPABILITIES_KHR, VK_STRUCTURE_TYPE_VIDEO_DECODE_VP9_PICTURE_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_DECODE_VP9_PROFILE_INFO_KHR, VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR, VK_MAX_VIDEO_VP9_REFERENCES_PER_FRAME_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-04-11
*IP Status*::
    No known IP claims.
*Contributors*::
  - Ahmed Abdelkhalek, AMD
  - Benjamin Cheng, AMD
  - Lynne Iribarren, Independent
  - David Airlie, Red Hat, Inc.
  - Ping Liu, Intel
  - Srinath Kumarapuram, NVIDIA
  - Vassili Nikolaev, NVIDIA
  - Tony Zlatinski, NVIDIA
  - Konda Raju, NVIDIA
  - Daniel Almeida, Collabora
  - Nicolas Dufresne, Collabora
  - Daniel Rakos, RasterGrid

### Description

This extension builds upon the ``VK_KHR_video_decode_queue`` extension
by adding support for decoding elementary video stream sequences compliant
with the VP9 video compression standard.

### Version History

  * Revision 1, 2025-04-11 (Daniel Rakos)
  ** Internal revisions
