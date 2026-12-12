# VK_KHR_video_encode_intra_refresh

## Registry Metadata
- **Extension Name:** VK_KHR_video_encode_intra_refresh
- **Extension Number:** 553
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Ahmed Abdelkhalek @aabdelkh
- **Platform:** cross-platform
- **Depends On:** VK_KHR_video_encode_queue
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (7):** VkVideoEncodeIntraRefreshModeFlagsKHR, VkVideoEncodeIntraRefreshModeFlagBitsKHR, VkVideoEncodeIntraRefreshCapabilitiesKHR, VkVideoEncodeSessionIntraRefreshCreateInfoKHR, VkVideoEncodeIntraRefreshInfoKHR, VkVideoReferenceIntraRefreshInfoKHR, VkPhysicalDeviceVideoEncodeIntraRefreshFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (11):** VK_KHR_VIDEO_ENCODE_INTRA_REFRESH_SPEC_VERSION, VK_KHR_VIDEO_ENCODE_INTRA_REFRESH_EXTENSION_NAME, VK_STRUCTURE_TYPE_VIDEO_ENCODE_INTRA_REFRESH_CAPABILITIES_KHR, VK_STRUCTURE_TYPE_VIDEO_ENCODE_SESSION_INTRA_REFRESH_CREATE_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_ENCODE_INTRA_REFRESH_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_REFERENCE_INTRA_REFRESH_INFO_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VIDEO_ENCODE_INTRA_REFRESH_FEATURES_KHR, VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR, VK_VIDEO_ENCODE_H264_CAPABILITY_B_PICTURE_INTRA_REFRESH_BIT_KHR, VK_VIDEO_ENCODE_H265_CAPABILITY_B_PICTURE_INTRA_REFRESH_BIT_KHR, VK_VIDEO_ENCODE_AV1_CAPABILITY_COMPOUND_PREDICTION_INTRA_REFRESH_BIT_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-03-28
*IP Status*::
    No known IP claims.
*Contributors*::
  - Ahmed Abdelkhalek, AMD
  - Benjamin Cheng, AMD
  - Srinath Kumarapuram, NVIDIA
  - Tony Zlatinski, NVIDIA
  - Ping Liu, Intel
  - Daniel Rakos, RasterGrid
  - Lynne Iribarren, Independent

### Description

This extension builds upon the ``VK_KHR_video_encode_queue`` extension
by enabling the application to perform intra refresh in video encode
operations.

### Version History

  * Revision 1, 2025-03-28 (Daniel Rakos)
  ** Internal revisions
