# VK_IMG_filter_linear_2d

## Registry Metadata
- **Extension Name:** VK_IMG_filter_linear_2d
- **Extension Number:** 601
- **Type:** device
- **Author / Vendor:** IMG
- **Contact:** Jarred Davies
- **Platform:** cross-platform
- **Depends On:** VK_KHR_format_feature_flags2,VK_VERSION_1_3
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_IMG_FILTER_LINEAR_2D_SPEC_VERSION, VK_IMG_FILTER_LINEAR_2D_EXTENSION_NAME, VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_LINEAR_2D_BIT_IMG

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-05-22
*IP Status*::
    No known IP claims.

*Contributors*::
  - Jarred Davies, Imagination

### Description

This extension introduces
`VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_LINEAR_2D_BIT_IMG`, which
indicates that a format supports the behavior of
`VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_LINEAR_BIT` but only for 1D
and 2D image types.

### Issues

None.

### Version History

  * Revision 1, 2026-05-22 (Jarred Davies)
  ** Initial version
