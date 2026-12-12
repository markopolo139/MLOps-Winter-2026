# VK_KHR_video_encode_av1

## Registry Metadata
- **Extension Name:** VK_KHR_video_encode_av1
- **Extension Number:** 514
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Daniel Rakos @aqnuep
- **Platform:** cross-platform
- **Depends On:** VK_KHR_video_encode_queue
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (23):** VkPhysicalDeviceVideoEncodeAV1FeaturesKHR, VkVideoEncodeAV1PredictionModeKHR, VkVideoEncodeAV1RateControlGroupKHR, VkVideoEncodeAV1CapabilityFlagBitsKHR, VkVideoEncodeAV1CapabilityFlagsKHR, VkVideoEncodeAV1StdFlagBitsKHR, VkVideoEncodeAV1StdFlagsKHR, VkVideoEncodeAV1SuperblockSizeFlagBitsKHR, VkVideoEncodeAV1SuperblockSizeFlagsKHR, VkVideoEncodeAV1CapabilitiesKHR, VkVideoEncodeAV1QualityLevelPropertiesKHR, VkVideoEncodeAV1SessionCreateInfoKHR, VkVideoEncodeAV1SessionParametersCreateInfoKHR, VkVideoEncodeAV1PictureInfoKHR, VkVideoEncodeAV1DpbSlotInfoKHR, VkVideoEncodeAV1ProfileInfoKHR, VkVideoEncodeAV1QIndexKHR, VkVideoEncodeAV1FrameSizeKHR, VkVideoEncodeAV1GopRemainingFrameInfoKHR, VkVideoEncodeAV1RateControlInfoKHR, VkVideoEncodeAV1RateControlFlagBitsKHR, VkVideoEncodeAV1RateControlFlagsKHR, VkVideoEncodeAV1RateControlLayerInfoKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (15):** VK_KHR_VIDEO_ENCODE_AV1_SPEC_VERSION, VK_KHR_VIDEO_ENCODE_AV1_EXTENSION_NAME, VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_CAPABILITIES_KHR, VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_SESSION_PARAMETERS_CREATE_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_PICTURE_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_DPB_SLOT_INFO_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VIDEO_ENCODE_AV1_FEATURES_KHR, VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_PROFILE_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_RATE_CONTROL_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_RATE_CONTROL_LAYER_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_QUALITY_LEVEL_PROPERTIES_KHR, VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_SESSION_CREATE_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_GOP_REMAINING_FRAME_INFO_KHR, VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR, VK_MAX_VIDEO_AV1_REFERENCES_PER_FRAME_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-09-23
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
  - Konda Raju, NVIDIA
  - Charlie Turner, Igalia
  - Daniel Almeida, Collabora
  - Nicolas Dufresne, Collabora
  - Daniel Rakos, RasterGrid

### Description

This extension builds upon the ``VK_KHR_video_encode_queue`` extension
by adding support for encoding elementary video stream sequences compliant
with the AV1 video compression standard.

### Version History

  * Revision 1, 2024-09-23 (Daniel Rakos)
  ** Internal revisions
