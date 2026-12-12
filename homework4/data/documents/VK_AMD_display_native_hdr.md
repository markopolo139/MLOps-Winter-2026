# VK_AMD_display_native_hdr

## Registry Metadata
- **Extension Name:** VK_AMD_display_native_hdr
- **Extension Number:** 214
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Matthaeus G. Chajdas @anteru
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_KHR_get_surface_capabilities2+VK_KHR_swapchain
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkDisplayNativeHdrSurfaceCapabilitiesAMD, VkSwapchainDisplayNativeHdrCreateInfoAMD
- **Introduced Commands (1):** vkSetLocalDimmingAMD
- **Introduced Enums / Constants (5):** VK_AMD_DISPLAY_NATIVE_HDR_SPEC_VERSION, VK_AMD_DISPLAY_NATIVE_HDR_EXTENSION_NAME, VK_STRUCTURE_TYPE_DISPLAY_NATIVE_HDR_SURFACE_CAPABILITIES_AMD, VK_STRUCTURE_TYPE_SWAPCHAIN_DISPLAY_NATIVE_HDR_CREATE_INFO_AMD, VK_COLOR_SPACE_DISPLAY_NATIVE_AMD

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-12-18
*IP Status*::
    No known IP claims.
*Contributors*::
  - Matthaeus G. Chajdas, AMD
  - Aaron Hagan, AMD
  - Aric Cyr, AMD
  - Timothy Lottes, AMD
  - Derrick Owens, AMD
  - Daniel Rakos, AMD

### Description

This extension introduces the following display native HDR features to
Vulkan:

  * A new `VkColorSpaceKHR` enum for setting the native display color
    space.
    For example, this color space would be set by the swapchain to use the
    native color space in Freesync2 displays.
  * Local dimming control

### Issues

None.

### Examples

None.

### Version History

  * Revision 1, 2018-12-18 (Daniel Rakos)
  ** Initial revision
