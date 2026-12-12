# VK_EXT_metal_surface

## Registry Metadata
- **Extension Name:** VK_EXT_metal_surface
- **Extension Number:** 218
- **Type:** instance
- **Author / Vendor:** EXT
- **Contact:** Dzmitry Malyshau @kvark
- **Platform:** metal
- **Depends On:** VK_KHR_surface
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (3):** VkMetalSurfaceCreateFlagsEXT, VkMetalSurfaceCreateInfoEXT, CAMetalLayer
- **Introduced Commands (1):** vkCreateMetalSurfaceEXT
- **Introduced Enums / Constants (3):** VK_EXT_METAL_SURFACE_SPEC_VERSION, VK_EXT_METAL_SURFACE_EXTENSION_NAME, VK_STRUCTURE_TYPE_METAL_SURFACE_CREATE_INFO_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-10-01
*IP Status*::
    No known IP claims.
*Contributors*::
  - Dzmitry Malyshau, Mozilla Corp.

### Description

The `VK_EXT_metal_surface` extension is an instance extension.
It provides a mechanism to create a `VkSurfaceKHR` object (defined by
the ``VK_KHR_surface`` extension) from `CAMetalLayer`, which is
the native rendering surface of Apple's Metal framework.

### Version History

  * Revision 1, 2018-10-01 (Dzmitry Malyshau)
  ** Initial version
