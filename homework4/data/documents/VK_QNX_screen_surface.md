# VK_QNX_screen_surface

## Registry Metadata
- **Extension Name:** VK_QNX_screen_surface
- **Extension Number:** 379
- **Type:** instance
- **Author / Vendor:** QNX
- **Contact:** Mike Gorchak @mgorchak-blackberry
- **Platform:** screen
- **Depends On:** VK_KHR_surface
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkScreenSurfaceCreateFlagsQNX, VkScreenSurfaceCreateInfoQNX
- **Introduced Commands (2):** vkCreateScreenSurfaceQNX, vkGetPhysicalDeviceScreenPresentationSupportQNX
- **Introduced Enums / Constants (3):** VK_QNX_SCREEN_SURFACE_SPEC_VERSION, VK_QNX_SCREEN_SURFACE_EXTENSION_NAME, VK_STRUCTURE_TYPE_SCREEN_SURFACE_CREATE_INFO_QNX

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-01-11
*IP Status*::
    No known IP claims.
*Contributors*::
  - Mike Gorchak, BlackBerry Limited

### Description

The `VK_QNX_screen_surface` extension is an instance extension.
It provides a mechanism to create a `VkSurfaceKHR` object (defined by
the ``VK_KHR_surface`` extension) that refers to a QNX Screen
`window`, as well as a query to determine support for rendering to a QNX
Screen compositor.

### Version History

  * Revision 1, 2021-01-11 (Mike Gorchak)
  ** Initial draft.
