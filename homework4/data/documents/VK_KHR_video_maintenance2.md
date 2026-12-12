# VK_KHR_video_maintenance2

## Registry Metadata
- **Extension Name:** VK_KHR_video_maintenance2
- **Extension Number:** 587
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Daniel Rakos @aqnuep
- **Platform:** cross-platform
- **Depends On:** VK_KHR_video_queue
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (4):** VkPhysicalDeviceVideoMaintenance2FeaturesKHR, VkVideoDecodeH264InlineSessionParametersInfoKHR, VkVideoDecodeH265InlineSessionParametersInfoKHR, VkVideoDecodeAV1InlineSessionParametersInfoKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (7):** VK_KHR_VIDEO_MAINTENANCE_2_SPEC_VERSION, VK_KHR_VIDEO_MAINTENANCE_2_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VIDEO_MAINTENANCE_2_FEATURES_KHR, VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR, VK_STRUCTURE_TYPE_VIDEO_DECODE_H264_INLINE_SESSION_PARAMETERS_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_DECODE_H265_INLINE_SESSION_PARAMETERS_INFO_KHR, VK_STRUCTURE_TYPE_VIDEO_DECODE_AV1_INLINE_SESSION_PARAMETERS_INFO_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-10-14
*IP Status*::
    No known IP claims.
*Contributors*::
  - Ahmed Abdelkhalek, AMD
  - Benjamin Cheng, AMD
  - Aidan Fabius, Lynx
  - Ping Liu, Intel
  - Lynne Iribarren, Independent
  - Srinath Kumarapuram, NVIDIA
  - Tony Zlatinski, NVIDIA
  - Daniel Rakos, RasterGrid

### Description

`VK_KHR_video_maintenance2` adds a collection of minor video coding
features, none of which would warrant an entire extension of their own.

The new features are as follows:

  * Allow video coding control commands (such as video session reset) to be
    issued without the need for a bound video session parameters object for
    video decode operations that would otherwise require the use of video
    session parameters objects.
  * Allow applications to specify codec-specific parameter sets inline for
    each decode operation instead of having to construct video session
    parameters objects.
  * Require support for
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR` in all
    applicable video encode profiles.
  * Provide additional guarantees on Video Std parameters that the encoder
    implementation will not override.

### Version History

  * Revision 1, 2024-10-14 (Daniel Rakos)
  ** internal revisions
