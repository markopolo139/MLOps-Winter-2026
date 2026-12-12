# VK_NV_shader_sm_builtins

## Registry Metadata
- **Extension Name:** VK_NV_shader_sm_builtins
- **Extension Number:** 155
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Daniel Koch @dgkoch
- **Platform:** cross-platform
- **Depends On:** VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkPhysicalDeviceShaderSMBuiltinsPropertiesNV, VkPhysicalDeviceShaderSMBuiltinsFeaturesNV
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_NV_SHADER_SM_BUILTINS_SPEC_VERSION, VK_NV_SHADER_SM_BUILTINS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_SM_BUILTINS_FEATURES_NV, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_SM_BUILTINS_PROPERTIES_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-05-28
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/nv/GLSL_NV_shader_sm_builtins.txt[`GL_NV_shader_sm_builtins`]
*Contributors*::
  - Jeff Bolz, NVIDIA
  - Eric Werness, NVIDIA

### Description

This extension provides the ability to determine device-specific properties
on NVIDIA GPUs.
It provides the number of streaming multiprocessors (SMs), the maximum
number of warps (subgroups) that can run on an SM, and shader builtins to
enable invocations to identify which SM and warp a shader invocation is
executing on.

This extension enables support for the SPIR-V `ShaderSMBuiltinsNV`
capability.

These properties and built-ins should typically only be used for debugging
purposes.

### New or Modified Built-In Variables

  * `WarpsPerSMNV`
  * `SMCountNV`
  * `WarpIDNV`
  * `SMIDNV`

### New SPIR-V Capabilities

  * <<spirvenv-capabilities-table-ShaderSMBuiltinsNV,
    `ShaderSMBuiltinsNV`>>

### Issues
. What should we call this extension?
+
*RESOLVED*: `NV_shader_sm_builtins`.
Other options considered included:

  * `NV_shader_smid` - but SMID is really easy to typo/confuse as SIMD.
  * `NV_shader_sm_info` - but *Info* is typically reserved for input
    structures

### Version History

  * Revision 1, 2019-05-28 (Daniel Koch)
  ** Internal revisions
