# VK_KHR_video_decode_av1

## Registry Metadata
- **Extension Name:** VK_KHR_video_decode_av1
- **Extension Number:** 513
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Daniel Rakos @aqnuep
- **Platform:** cross-platform
- **Depends On:** VK_KHR_video_decode_queue
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (5):** VkVideoDecodeAV1ProfileInfoKHR, VkVideoDecodeAV1CapabilitiesKHR, VkVideoDecodeAV1SessionParametersCreateInfoKHR, VkVideoDecodeAV1PictureInfoKHR, VkVideoDecodeAV1DpbSlotInfoKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (9):** VK_KHR_VIDEO_DECODE_AV1_SPEC_VERSION, VK_KHR_VIDEO_DECODE_AV1_EXTENSION_NAME, VK_STRUCTURE_TYPE_VIDEO_DECODE_AV1_CAPABILITIES_KHR, VK_STRUCTURE_TYPE_VIDEO_DECODE_AV1_PICTURE_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_DECODE_AV1_PROFILE_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_DECODE_AV1_SESSION_PARAMETERS_CREATE_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_DECODE_AV1_DPB_SLOT_INFO_KHR, VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR, VK_MAX_VIDEO_AV1_REFERENCES_PER_FRAME_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-01-02
*IP Status*::
    No known IP claims.
*Contributors*::
  - Ahmed Abdelkhalek, AMD
  - Benjamin Cheng, AMD
  - Ho Hin Lau, AMD
  - Lynne Iribarren, Independent
  - David Airlie, Red Hat, Inc.
  - Ping Liu, Intel
  - Srinath Kumarapuram, NVIDIA
  - Vassili Nikolaev, NVIDIA
  - Tony Zlatinski, NVIDIA
  - Charlie Turner, Igalia
  - Daniel Almeida, Collabora
  - Nicolas Dufresne, Collabora
  - Daniel Rakos, RasterGrid

### Description

This extension builds upon the ``VK_KHR_video_decode_queue`` extension
by adding support for decoding elementary video stream sequences compliant
with the AV1 video compression standard.

### Version History

  * Revision 1, 2024-01-02 (Daniel Rakos)
  ** Internal revisions
