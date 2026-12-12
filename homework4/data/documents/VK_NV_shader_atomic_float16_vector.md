# VK_NV_shader_atomic_float16_vector

## Registry Metadata
- **Extension Name:** VK_NV_shader_atomic_float16_vector
- **Extension Number:** 564
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderAtomicFloat16VectorFeaturesNV
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_NV_SHADER_ATOMIC_FLOAT16_VECTOR_SPEC_VERSION, VK_NV_SHADER_ATOMIC_FLOAT16_VECTOR_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_ATOMIC_FLOAT16_VECTOR_FEATURES_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-02-03
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - This extension provides API support for
    https://registry.khronos.org/OpenGL/extensions/NV/NV_shader_atomic_fp16_vector.txt[`GL_NV_shader_atomic_fp16_vector`]
*Contributors*::
  - Jeff Bolz, NVIDIA

### Description

This extension allows a shader to perform atomic add, min, max, and exchange
operations on 2- and 4-component vectors of float16.
Buffer, workgroup, and image storage classes are all supported.

### Issues

None.

### New SPIR-V Capabilities

  * <<spirvenv-capabilities-table-AtomicFloat16VectorNV,
    `AtomicFloat16VectorNV`>>

### Version History

  * Revision 1, 2024-02-03 (Jeff Bolz)
  ** Internal revisions
