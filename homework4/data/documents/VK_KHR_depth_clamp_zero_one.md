# VK_KHR_depth_clamp_zero_one

## Registry Metadata
- **Extension Name:** VK_KHR_depth_clamp_zero_one
- **Extension Number:** 605
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Graeme Leese @gnl21
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceDepthClampZeroOneFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_DEPTH_CLAMP_ZERO_ONE_SPEC_VERSION, VK_KHR_DEPTH_CLAMP_ZERO_ONE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DEPTH_CLAMP_ZERO_ONE_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-09-10
*Contributors*::
  - Graeme Leese, Broadcom

### Description

This extension is based on the ``VK_EXT_depth_clamp_zero_one``
extension.
This extension gives defined behavior to fragment depth values which end up
outside the conventional [0, 1] range.
It can be used to ensure portability in edge cases of features like
depthBias.
The particular behavior is chosen to match OpenGL to aid porting or
emulation.

### Version History

  * Revision 1, 2024-09-10 (Graeme Leese)
  ** Internal revisions
