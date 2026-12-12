# VK_EXT_depth_clamp_zero_one

## Registry Metadata
- **Extension Name:** VK_EXT_depth_clamp_zero_one
- **Extension Number:** 422
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Graeme Leese @gnl21
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_KHR_depth_clamp_zero_one
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceDepthClampZeroOneFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_DEPTH_CLAMP_ZERO_ONE_SPEC_VERSION, VK_EXT_DEPTH_CLAMP_ZERO_ONE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DEPTH_CLAMP_ZERO_ONE_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-07-29
*Contributors*::
  - Graeme Leese, Broadcom

### Description

This extension gives defined behavior to fragment depth values which end up
outside the conventional [0, 1] range.
It can be used to ensure portability in edge cases of features like
depthBias.
The particular behavior is chosen to match OpenGL to aid porting or
emulation.

### Promotion to `VK_KHR_depth_clamp_zero_one`

All functionality in this extension is included in
``VK_KHR_depth_clamp_zero_one``, with the suffix change to KHR.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2021-07-29 (Graeme Leese)
  ** Internal revisions
