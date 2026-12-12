# VK_KHR_shader_atomic_int64

## Registry Metadata
- **Extension Name:** VK_KHR_shader_atomic_int64
- **Extension Number:** 181
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Aaron Hagan @ahagan
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_2
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderAtomicInt64FeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_SHADER_ATOMIC_INT64_SPEC_VERSION, VK_KHR_SHADER_ATOMIC_INT64_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_ATOMIC_INT64_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-07-05
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLregistry}/ARB/ARB_gpu_shader_int64.txt[`GL_ARB_gpu_shader_int64`] and
    {GLSLregistry}/ext/GL_EXT_shader_atomic_int64.txt[`GL_EXT_shader_atomic_int64`]
*Contributors*::
  - Aaron Hagan, AMD
  - Daniel Rakos, AMD
  - Jeff Bolz, NVIDIA
  - Neil Henning, Codeplay

### Description

This extension advertises the SPIR-V *Int64Atomics* capability for Vulkan,
which allows a shader to contain 64-bit atomic operations on signed and
unsigned integers.
The supported operations include OpAtomicMin, OpAtomicMax, OpAtomicAnd,
OpAtomicOr, OpAtomicXor, OpAtomicAdd, OpAtomicExchange, and
OpAtomicCompareExchange.

### Promotion to Vulkan 1.2

All functionality in this extension is included in core Vulkan 1.2, with the
KHR suffix omitted.
However, if Vulkan 1.2 is supported and this extension is not, the
`shaderBufferInt64Atomics` capability is optional.
The original type, enum, and command names are still available as aliases of
the core functionality.

### New SPIR-V Capabilities

  *  `Int64Atomics`

### Version History

  * Revision 1, 2018-07-05 (Aaron Hagan)
  ** Internal revisions
