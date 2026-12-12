# VK_VALVE_video_encode_rgb_conversion

## Registry Metadata
- **Extension Name:** VK_VALVE_video_encode_rgb_conversion
- **Extension Number:** 391
- **Type:** device
- **Author / Vendor:** VALVE
- **Contact:** Autumn Ashton @misyltoad
- **Platform:** cross-platform
- **Depends On:** VK_KHR_video_encode_queue+(VK_KHR_sampler_ycbcr_conversion,VK_VERSION_1_1)
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (10):** VkPhysicalDeviceVideoEncodeRgbConversionFeaturesVALVE, VkVideoEncodeRgbConversionCapabilitiesVALVE, VkVideoEncodeProfileRgbConversionInfoVALVE, VkVideoEncodeSessionRgbConversionCreateInfoVALVE, VkVideoEncodeRgbModelConversionFlagBitsVALVE, VkVideoEncodeRgbModelConversionFlagsVALVE, VkVideoEncodeRgbRangeCompressionFlagBitsVALVE, VkVideoEncodeRgbRangeCompressionFlagsVALVE, VkVideoEncodeRgbChromaOffsetFlagBitsVALVE, VkVideoEncodeRgbChromaOffsetFlagsVALVE
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (6):** VK_VALVE_VIDEO_ENCODE_RGB_CONVERSION_SPEC_VERSION, VK_VALVE_VIDEO_ENCODE_RGB_CONVERSION_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VIDEO_ENCODE_RGB_CONVERSION_FEATURES_VALVE, VK_STRUCTURE_TYPE_VIDEO_ENCODE_RGB_CONVERSION_CAPABILITIES_VALVE, VK_STRUCTURE_TYPE_VIDEO_ENCODE_PROFILE_RGB_CONVERSION_INFO_VALVE, VK_STRUCTURE_TYPE_VIDEO_ENCODE_SESSION_RGB_CONVERSION_CREATE_INFO_VALVE

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-08-22
*IP Status*::
    No known IP claims.
*Contributors*::
  - Autumn Ashton, Valve
  - Daniel Rakos, RasterGrid

### Description

This extension builds upon the ``VK_KHR_video_encode_queue`` extension
by enabling the application to pass in RGB/RGBA images in video encode
operations.

### Version History

  * Revision 1, 2025-08-22 (Autumn Ashton)
  ** Initial version
