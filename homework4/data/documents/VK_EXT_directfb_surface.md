# VK_EXT_directfb_surface

## Registry Metadata
- **Extension Name:** VK_EXT_directfb_surface
- **Extension Number:** 347
- **Type:** instance
- **Author / Vendor:** EXT
- **Contact:** Nicolas Caramelli @caramelli
- **Platform:** directfb
- **Depends On:** VK_KHR_surface
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (2):** VkDirectFBSurfaceCreateFlagsEXT, VkDirectFBSurfaceCreateInfoEXT
- **Introduced Commands (2):** vkCreateDirectFBSurfaceEXT, vkGetPhysicalDeviceDirectFBPresentationSupportEXT
- **Introduced Enums / Constants (3):** VK_EXT_DIRECTFB_SURFACE_SPEC_VERSION, VK_EXT_DIRECTFB_SURFACE_EXTENSION_NAME, VK_STRUCTURE_TYPE_DIRECTFB_SURFACE_CREATE_INFO_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2020-06-16
*IP Status*::
    No known IP claims.
*Contributors*::
  - Nicolas Caramelli

### Description

The `VK_EXT_directfb_surface` extension is an instance extension.
It provides a mechanism to create a `VkSurfaceKHR` object (defined by
the ``VK_KHR_surface`` extension) that refers to a DirectFB
`IDirectFBSurface`, as well as a query to determine support for rendering
via DirectFB.

### Version History

  * Revision 1, 2020-06-16 (Nicolas Caramelli)
  ** Initial version
