# VK_ANDROID_external_format_resolve

## Registry Metadata
- **Extension Name:** VK_ANDROID_external_format_resolve
- **Extension Number:** 469
- **Type:** device
- **Author / Vendor:** ANDROID
- **Contact:** Chris Forbes @chrisforbes
- **Platform:** android
- **Depends On:** VK_ANDROID_external_memory_android_hardware_buffer
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkPhysicalDeviceExternalFormatResolveFeaturesANDROID, VkPhysicalDeviceExternalFormatResolvePropertiesANDROID, VkAndroidHardwareBufferFormatResolvePropertiesANDROID
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (7):** VK_ANDROID_EXTERNAL_FORMAT_RESOLVE_SPEC_VERSION, VK_ANDROID_EXTERNAL_FORMAT_RESOLVE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTERNAL_FORMAT_RESOLVE_FEATURES_ANDROID, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTERNAL_FORMAT_RESOLVE_PROPERTIES_ANDROID, VK_STRUCTURE_TYPE_ANDROID_HARDWARE_BUFFER_FORMAT_RESOLVE_PROPERTIES_ANDROID, VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_BIT_ANDROID, VK_RESOLVE_MODE_EXTERNAL_FORMAT_DOWNSAMPLE_ANDROID

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-05-03
*IP Status*::
    No known IP claims.
*Contributors*::
  - Tobias Hector, AMD
  - Chris Forbes, Google
  - Jan-Harald Fredriksen, Arm
  - Shahbaz Youssefi, Google
  - Matthew Netsch, Qualcomm
  - Tony Zlatsinki, Nvidia
  - Daniel Koch, Nvidia
  - Jeff Leger, Qualcomm
  - Alex Walters, Imagination
  - Andrew Garrard, Imagination
  - Ralph Potter, Samsung
  - Ian Elliott, Google

### Description

This extension enables rendering to Android Hardware Buffers with external
formats which cannot be directly represented as renderable in Vulkan,
including {YCbCr} formats.

### Version History

  * Revision 1, 2023-05-34 (Tobias Hector)
  ** Initial version
