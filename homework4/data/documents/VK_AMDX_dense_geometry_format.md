# VK_AMDX_dense_geometry_format

## Registry Metadata
- **Extension Name:** VK_AMDX_dense_geometry_format
- **Extension Number:** 479
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Stu Smith @stu-s
- **Platform:** provisional
- **Depends On:** VK_KHR_acceleration_structure+(VK_VERSION_1_4,VK_KHR_extended_flags,VK_KHR_maintenance5)
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** Yes
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkPhysicalDeviceDenseGeometryFormatFeaturesAMDX, VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX, VkCompressedTriangleFormatAMDX
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (8):** VK_AMDX_DENSE_GEOMETRY_FORMAT_SPEC_VERSION, VK_AMDX_DENSE_GEOMETRY_FORMAT_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DENSE_GEOMETRY_FORMAT_FEATURES_AMDX, VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_DENSE_GEOMETRY_FORMAT_TRIANGLES_DATA_AMDX, VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX, VK_BUFFER_USAGE_2_COMPRESSED_DATA_DGF1_BIT_AMDX, VK_COMPRESSED_TRIANGLE_FORMAT_DGF1_BYTE_ALIGNMENT_AMDX, VK_COMPRESSED_TRIANGLE_FORMAT_DGF1_BYTE_STRIDE_AMDX

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-07-10
*IP Status*::
    No known IP claims.
*Contributors*::
  - Stu Smith, AMD
  - Josh Barczak, AMD
  - Carsten Benthin, AMD
  - David McAllister, AMD

### Description

This extension adds the ability to build ray tracing acceleration structures
from pre-compressed `Dense Geometry Format` geometry data.

### Issues

None.

### Examples

None.

### Version History

  * Revision 1, 2025-07-10 (Stu Smith)
  ** Initial revision.
