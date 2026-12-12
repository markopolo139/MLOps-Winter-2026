# VK_EXT_shader_atomic_float

## Registry Metadata
- **Extension Name:** VK_EXT_shader_atomic_float
- **Extension Number:** 261
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Vikram Kushwaha @vkushwaha-nv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderAtomicFloatFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_SHADER_ATOMIC_FLOAT_SPEC_VERSION, VK_EXT_SHADER_ATOMIC_FLOAT_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_ATOMIC_FLOAT_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2020-07-15
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/ext/GLSL_EXT_shader_atomic_float.txt[`GL_EXT_shader_atomic_float`]
*Contributors*::
  - Vikram Kushwaha, NVIDIA
  - Jeff Bolz, NVIDIA

### Description

This extension allows a shader to contain floating-point atomic operations
on buffer, workgroup, and image memory.
It also advertises the SPIR-V `AtomicFloat32AddEXT` and
`AtomicFloat64AddEXT` capabilities that allows atomic addition on
floating-points numbers.
The supported operations include `OpAtomicFAddEXT`,
`OpAtomicExchange`, `OpAtomicLoad` and `OpAtomicStore.`

### New SPIR-V Capabilities

  * <<spirvenv-capabilities-table-AtomicFloat32AddEXT,
    `AtomicFloat32AddEXT`>>
  * <<spirvenv-capabilities-table-AtomicFloat64AddEXT,
    `AtomicFloat64AddEXT`>>

### Version History

  * Revision 1, 2020-07-15 (Vikram Kushwaha)
  ** Internal revisions
