# VK_MVK_ios_surface

## Registry Metadata
- **Extension Name:** VK_MVK_ios_surface
- **Extension Number:** 123
- **Type:** instance
- **Author / Vendor:** MVK
- **Contact:** Bill Hollings @billhollings
- **Platform:** ios
- **Depends On:** VK_KHR_surface
- **Promoted To:** None
- **Deprecated By:** VK_EXT_metal_surface
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkIOSSurfaceCreateFlagsMVK, VkIOSSurfaceCreateInfoMVK
- **Introduced Commands (1):** vkCreateIOSSurfaceMVK
- **Introduced Enums / Constants (3):** VK_MVK_IOS_SURFACE_SPEC_VERSION, VK_MVK_IOS_SURFACE_EXTENSION_NAME, VK_STRUCTURE_TYPE_IOS_SURFACE_CREATE_INFO_MVK

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2020-07-31
*IP Status*::
    No known IP claims.
*Contributors*::
  - Bill Hollings, The Brenwill Workshop Ltd.

### Description

The `VK_MVK_ios_surface` extension is an instance extension.
It provides a mechanism to create a `VkSurfaceKHR` object (defined by
the ``VK_KHR_surface`` extension) based on a `UIView`, the native
surface type of iOS, which is underpinned by a `CAMetalLayer`, to
support rendering to the surface using Apple's Metal framework.

### Deprecation by `VK_EXT_metal_surface`

The `VK_MVK_ios_surface` extension is considered deprecated and has been
superseded by the ``VK_EXT_metal_surface`` extension.

### Version History

  * Revision 1, 2017-02-15 (Bill Hollings)
  ** Initial draft.

  * Revision 2, 2017-02-24 (Bill Hollings)
  ** Minor syntax fix to emphasize firm requirement for `UIView` to be
     backed by a `CAMetalLayer`.

  * Revision 3, 2020-07-31 (Bill Hollings)
  ** Update documentation on requirements for `UIView`.
  ** Mark as deprecated by `VK_EXT_metal_surface`.
