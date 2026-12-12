# VK_KHR_surface_maintenance1

## Registry Metadata
- **Extension Name:** VK_KHR_surface_maintenance1
- **Extension Number:** 487
- **Type:** instance
- **Author / Vendor:** KHR
- **Contact:** Shahbaz Youssefi @syoussefi
- **Platform:** cross-platform
- **Depends On:** VK_KHR_surface+VK_KHR_get_surface_capabilities2
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (7):** VkSurfacePresentModeKHR, VkPresentScalingFlagBitsKHR, VkPresentScalingFlagsKHR, VkPresentGravityFlagBitsKHR, VkPresentGravityFlagsKHR, VkSurfacePresentScalingCapabilitiesKHR, VkSurfacePresentModeCompatibilityKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_KHR_SURFACE_MAINTENANCE_1_SPEC_VERSION, VK_KHR_SURFACE_MAINTENANCE_1_EXTENSION_NAME, VK_STRUCTURE_TYPE_SURFACE_PRESENT_MODE_KHR, VK_STRUCTURE_TYPE_SURFACE_PRESENT_SCALING_CAPABILITIES_KHR, VK_STRUCTURE_TYPE_SURFACE_PRESENT_MODE_COMPATIBILITY_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-03-31
*Contributors*::
  - James Jones, NVIDIA
  - Jeff Juliano, NVIDIA
  - Lionel Landwerlin, Intel
  - Shahbaz Youssefi, Google
  - Chris Forbes, Google
  - Ian Elliott, Google
  - Hans-Kristian Arntzen, Valve
  - Daniel Stone, Collabora

### Description

This extension is based off the ``VK_EXT_surface_maintenance1``
extension.

``VK_KHR_surface_maintenance1`` adds a collection of window system
integration features that were intentionally left out or overlooked in the
original ``VK_KHR_surface`` extension.

The new features are as follows:

  * Allow querying number of min/max images from a surface for a particular
    presentation mode.
  * Allow querying a surface's scaled presentation capabilities.
  * Allow querying a surface for the set of presentation modes which can be
    easily switched between without requiring swapchain recreation.

### Version History

  * Revision 1, 2025-03-31 (Shahbaz Youssefi)
  ** Based on VK_EXT_surface_maintenance1
