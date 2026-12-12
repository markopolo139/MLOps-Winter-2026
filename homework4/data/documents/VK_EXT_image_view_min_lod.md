# VK_EXT_image_view_min_lod

## Registry Metadata
- **Extension Name:** VK_EXT_image_view_min_lod
- **Extension Number:** 392
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Joshua Ashton @Joshua-Ashton
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (2):** VkPhysicalDeviceImageViewMinLodFeaturesEXT, VkImageViewMinLodCreateInfoEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_IMAGE_VIEW_MIN_LOD_SPEC_VERSION, VK_EXT_IMAGE_VIEW_MIN_LOD_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_IMAGE_VIEW_MIN_LOD_FEATURES_EXT, VK_STRUCTURE_TYPE_IMAGE_VIEW_MIN_LOD_CREATE_INFO_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-11-09
*IP Status*::
    No known IP claims.
*Contributors*::
  - Joshua Ashton, Valve
  - Hans-Kristian Arntzen, Valve
  - Samuel Iglesias Gonsalvez, Igalia
  - Tobias Hector, AMD
  - Faith Ekstrand, Intel
  - Tom Olson, ARM

### Description

This extension allows applications to clamp the minimum LOD value during
Image Level(s) Selection,
Texel Gathering and
<<textures-integer-coordinate-operations,Integer Texel Coordinate
Operations>> with a given `VkImageView` by
`VkImageViewMinLodCreateInfoEXT`::`minLod.`

This extension may be useful to restrict a `VkImageView` to only mips
which have been uploaded, and the use of fractional `minLod` can be
useful for smoothly introducing new mip levels when using linear mipmap
filtering.

### Version History

  * Revision 1, 2021-07-06 (Joshua Ashton)
  ** Initial version
