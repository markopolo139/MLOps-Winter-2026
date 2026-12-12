# VK_FUCHSIA_imagepipe_surface

## Registry Metadata
- **Extension Name:** VK_FUCHSIA_imagepipe_surface
- **Extension Number:** 215
- **Type:** instance
- **Author / Vendor:** FUCHSIA
- **Contact:** Craig Stout @cdotstout
- **Platform:** fuchsia
- **Depends On:** VK_KHR_surface
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkImagePipeSurfaceCreateFlagsFUCHSIA, VkImagePipeSurfaceCreateInfoFUCHSIA
- **Introduced Commands (1):** vkCreateImagePipeSurfaceFUCHSIA
- **Introduced Enums / Constants (3):** VK_FUCHSIA_IMAGEPIPE_SURFACE_SPEC_VERSION, VK_FUCHSIA_IMAGEPIPE_SURFACE_EXTENSION_NAME, VK_STRUCTURE_TYPE_IMAGEPIPE_SURFACE_CREATE_INFO_FUCHSIA

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-07-27
*IP Status*::
    No known IP claims.
*Contributors*::
  - Craig Stout, Google
  - Ian Elliott, Google
  - Jesse Hall, Google

### Description

The `VK_FUCHSIA_imagepipe_surface` extension is an instance extension.
It provides a mechanism to create a `VkSurfaceKHR` object (defined by
the ``VK_KHR_surface`` extension) that refers to a Fuchsia
`imagePipeHandle.`

### Version History

  * Revision 1, 2018-07-27 (Craig Stout)
  ** Initial draft.
