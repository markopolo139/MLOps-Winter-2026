# VK_EXT_display_surface_counter

## Registry Metadata
- **Extension Name:** VK_EXT_display_surface_counter
- **Extension Number:** 91
- **Type:** instance
- **Author / Vendor:** NV
- **Contact:** James Jones @cubanismo
- **Platform:** cross-platform
- **Depends On:** VK_KHR_display
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (3):** VkSurfaceCounterFlagsEXT, VkSurfaceCounterFlagBitsEXT, VkSurfaceCapabilities2EXT
- **Introduced Commands (1):** vkGetPhysicalDeviceSurfaceCapabilities2EXT
- **Introduced Enums / Constants (4):** VK_EXT_DISPLAY_SURFACE_COUNTER_SPEC_VERSION, VK_EXT_DISPLAY_SURFACE_COUNTER_EXTENSION_NAME, VK_STRUCTURE_TYPE_SURFACE_CAPABILITIES_2_EXT, VK_STRUCTURE_TYPE_SURFACE_CAPABILITIES2_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2016-12-13
*IP Status*::
    No known IP claims.
*Contributors*::
  - Pierre Boudier, NVIDIA
  - James Jones, NVIDIA
  - Damien Leone, NVIDIA
  - Pierre-Loup Griffais, Valve
  - Daniel Vetter, Intel

### Description

This extension defines a vertical blanking period counter associated with
display surfaces.
It provides a mechanism to query support for such a counter from a
`VkSurfaceKHR` object.

### Version History

  * Revision 1, 2016-12-13 (James Jones)
  ** Initial draft
