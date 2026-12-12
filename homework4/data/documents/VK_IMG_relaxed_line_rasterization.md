# VK_IMG_relaxed_line_rasterization

## Registry Metadata
- **Extension Name:** VK_IMG_relaxed_line_rasterization
- **Extension Number:** 111
- **Type:** device
- **Author / Vendor:** IMG
- **Contact:** James Fitzpatrick @jamesfitzpatrick
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceRelaxedLineRasterizationFeaturesIMG
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_IMG_RELAXED_LINE_RASTERIZATION_SPEC_VERSION, VK_IMG_RELAXED_LINE_RASTERIZATION_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_RELAXED_LINE_RASTERIZATION_FEATURES_IMG

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-10-22
*IP Status*::
    No known IP claims.

*Contributors*::
  - James Fitzpatrick, Imagination
  - Andrew Garrard, Imagination
  - Alex Walters, Imagination

### Description

OpenGL specifies that implementations should rasterize lines using the
diamond exit rule (a slightly modified version of Bresenham's algorithm).
To implement OpenGL some implementations have a device-level compatibility
mode to rasterize lines according to the OpenGL specification.

This extension allows OpenGL emulation layers to enable the OpenGL
compatible line rasterization mode of such implementations.

### Issues

None.

### Version History

  * Revision 1, 2023-10-22 (James Fitzpatrick)
  ** Initial version
