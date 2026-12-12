# VK_GOOGLE_surfaceless_query

## Registry Metadata
- **Extension Name:** VK_GOOGLE_surfaceless_query
- **Extension Number:** 434
- **Type:** instance
- **Author / Vendor:** GOOGLE
- **Contact:** Shahbaz Youssefi @syoussefi
- **Platform:** cross-platform
- **Depends On:** VK_KHR_surface
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (2):** VK_GOOGLE_SURFACELESS_QUERY_SPEC_VERSION, VK_GOOGLE_SURFACELESS_QUERY_EXTENSION_NAME

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-08-03
*IP Status*::
    No known IP claims.
*Contributors*::
  - Ian Elliott, Google
  - Shahbaz Youssefi, Google
  - James Jones, NVIDIA

### Description

This extension allows the `vkGetPhysicalDeviceSurfaceFormatsKHR` and
`vkGetPhysicalDeviceSurfacePresentModesKHR` functions to accept
dlink:VK_NULL_HANDLE as their `surface` parameter, allowing potential
surface formats, color spaces and present modes to be queried without
providing a surface.
Identically, `vkGetPhysicalDeviceSurfaceFormats2KHR`,
`vkGetPhysicalDeviceSurfacePresentModes2EXT`, and
`vkGetPhysicalDeviceSurfaceCapabilities2KHR` would accept
dlink:VK_NULL_HANDLE in
`VkPhysicalDeviceSurfaceInfo2KHR`::`surface.`
*This can only be supported on platforms where the results of these queries
are surface-agnostic and a single presentation engine is the implicit target
of all present operations*.

### Version History

  * Revision 1, 2021-12-14 (Shahbaz Youssefi)
  ** Internal revisions
  * Revision 2, 2022-08-03 (Shahbaz Youssefi)
  ** Precisions to which parts of the query responses are defined when
     surfaceless
