# VK_NV_cooperative_matrix2

## Registry Metadata
- **Extension Name:** VK_NV_cooperative_matrix2
- **Extension Number:** 594
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_cooperative_matrix
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkCooperativeMatrixFlexibleDimensionsPropertiesNV, VkPhysicalDeviceCooperativeMatrix2FeaturesNV, VkPhysicalDeviceCooperativeMatrix2PropertiesNV
- **Introduced Commands (1):** vkGetPhysicalDeviceCooperativeMatrixFlexibleDimensionsPropertiesNV
- **Introduced Enums / Constants (5):** VK_NV_COOPERATIVE_MATRIX_2_SPEC_VERSION, VK_NV_COOPERATIVE_MATRIX_2_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COOPERATIVE_MATRIX_2_FEATURES_NV, VK_STRUCTURE_TYPE_COOPERATIVE_MATRIX_FLEXIBLE_DIMENSIONS_PROPERTIES_NV, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COOPERATIVE_MATRIX_2_PROPERTIES_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-08-01
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/nv/GLSL_NV_cooperative_matrix2.txt[`GLSL_NV_cooperative_matrix2`]
*Contributors*::
  - Jeff Bolz, NVIDIA
  - Karthik Vaidyanathan, NVIDIA

### Description

This extension adds several new features building on the cooperative matrix
types added in VK_KHR_cooperative_matrix.
The goal is to add and accelerate features beyond just simple GEMM kernels,
including adding support for type/use conversions, reductions, per-element
operations, and tensor addressing, and also to improve usability and
out-of-the-box performance by adding support for more flexible matrix sizes,
and workgroup scope matrices with compiler-managed staging through shared
memory.

The new functionality is defined by the
{spirv}/NV/SPV_NV_tensor_addressing.html[`SPV_NV_tensor_addressing`] and
{spirv}/NV/SPV_NV_cooperative_matrix2.html[`SPV_NV_cooperative_matrix2`]
SPIR-V extensions and can be used with the
{GLSLregistry}/nv/GLSL_NV_cooperative_matrix2.txt[`GLSL_NV_cooperative_matrix2`]
GLSL extension.

This extension includes support for enumerating the matrix types and
dimensions that are supported by the implementation, and which specific
features are supported.

### New SPIR-V Capabilities

  * TensorAddressingNV
  * CooperativeMatrixReductionsNV
  * CooperativeMatrixConversionsNV
  * CooperativeMatrixPerElementOperationsNV
  * CooperativeMatrixTensorAddressingNV
  * CooperativeMatrixBlockLoadsNV

### Issues

### Version History

  * Revision 1, 2024-08-01 (Jeff Bolz)
  ** Initial revision
