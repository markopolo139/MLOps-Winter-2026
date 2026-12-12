# VK_NV_cooperative_matrix_decode_vector

## Registry Metadata
- **Extension Name:** VK_NV_cooperative_matrix_decode_vector
- **Extension Number:** 690
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_NV_cooperative_matrix2
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceCooperativeMatrixDecodeVectorFeaturesNV
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_NV_COOPERATIVE_MATRIX_DECODE_VECTOR_SPEC_VERSION, VK_NV_COOPERATIVE_MATRIX_DECODE_VECTOR_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COOPERATIVE_MATRIX_DECODE_VECTOR_FEATURES_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-04-30
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/nv/GLSL_NV_cooperative_matrix_decode_vector.txt[`GLSL_NV_cooperative_matrix_decode_vector`]
*Contributors*::
  - Jeff Bolz, NVIDIA

### Description

This extension adds a device feature for the SPIR-V
`CooperativeMatrixDecodeVectorNV` capability and the
{spirv}/NV/SPV_NV_cooperative_matrix_decode_vector.html[`SPV_NV_cooperative_matrix_decode_vector`]
SPIR-V extension.

When enabled, shaders may use an optional *decode vector* operand with
`OpCooperativeMatrixLoadTensorNV` (see that SPIR-V extension) to load
multiple block-adjacent elements per decode callback invocation.

An implementation must also support
`VkPhysicalDeviceCooperativeMatrix2FeaturesNV`::`cooperativeMatrixBlockLoads`
when exposing this extension.

### New SPIR-V Capabilities

  * CooperativeMatrixDecodeVectorNV

### Issues

### Version History

  * Revision 1, 2026-04-30 (Jeff Bolz)
  ** Initial revision
