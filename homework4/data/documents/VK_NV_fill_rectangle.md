# VK_NV_fill_rectangle

## Registry Metadata
- **Extension Name:** VK_NV_fill_rectangle
- **Extension Number:** 154
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_NV_FILL_RECTANGLE_SPEC_VERSION, VK_NV_FILL_RECTANGLE_EXTENSION_NAME, VK_POLYGON_MODE_FILL_RECTANGLE_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-05-22
*Contributors*::
  - Jeff Bolz, NVIDIA

### Description

This extension adds a new `VkPolygonMode` `enum` where a triangle is
rasterized by computing and filling its axis-aligned screen-space bounding
box, disregarding the actual triangle edges.
This can be useful for drawing a rectangle without being split into two
triangles with an internal edge.
It is also useful to minimize the number of primitives that need to be
drawn, particularly for a user interface.

### Version History

  * Revision 1, 2017-05-22 (Jeff Bolz)
  ** Internal revisions
