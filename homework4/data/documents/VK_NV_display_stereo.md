# VK_NV_display_stereo

## Registry Metadata
- **Extension Name:** VK_NV_display_stereo
- **Extension Number:** 552
- **Type:** instance
- **Author / Vendor:** NV
- **Contact:** Russell Chou @russellcnv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_display+VK_KHR_get_display_properties2
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkDisplaySurfaceStereoCreateInfoNV, VkDisplaySurfaceStereoTypeNV, VkDisplayModeStereoPropertiesNV
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_NV_DISPLAY_STEREO_SPEC_VERSION, VK_NV_DISPLAY_STEREO_EXTENSION_NAME, VK_STRUCTURE_TYPE_DISPLAY_SURFACE_STEREO_CREATE_INFO_NV, VK_STRUCTURE_TYPE_DISPLAY_MODE_STEREO_PROPERTIES_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-11-20
*Contributors*::
  - Russell Chou, NVIDIA
  - Jeff Juliano, NVIDIA
  - James Jones, NVIDIA

### Description

This extension allows the application to choose which type of 3D stereo
hardware it wants to use so the driver can configure it properly.
This configuration is useful for swapchains created from display surfaces
because some environments do not have an intermediate windowing system
available for easy configuration.
This extension will override any stereo type configuration in the windowing
system.

For HDMI 3D, only some display modes support stereo rendering, and a new
structure is needed to expose that information to the application.

### Version History

  * Revision 1, 2024-11-20 (Russell Chou)
  ** Initial release
