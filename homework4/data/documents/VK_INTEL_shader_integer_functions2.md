# VK_INTEL_shader_integer_functions2

## Registry Metadata
- **Extension Name:** VK_INTEL_shader_integer_functions2
- **Extension Number:** 210
- **Type:** device
- **Author / Vendor:** INTEL
- **Contact:** Ian Romanick @ianromanick
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderIntegerFunctions2FeaturesINTEL
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_INTEL_SHADER_INTEGER_FUNCTIONS_2_SPEC_VERSION, VK_INTEL_SHADER_INTEGER_FUNCTIONS_2_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_INTEGER_FUNCTIONS_2_FEATURES_INTEL

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-04-30
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLregistry}/INTEL/INTEL_shader_integer_functions2.txt[`GL_INTEL_shader_integer_functions2`].
*Contributors*::
  - Ian Romanick, Intel
  - Ben Ashbaugh, Intel

### Description

This extension adds support for several new integer instructions in SPIR-V
for use in graphics shaders.
Many of these instructions have pre-existing counterparts in the Kernel
environment.

The added integer functions are defined by the
{spirv}/INTEL/SPV_INTEL_shader_integer_functions2.html[`SPV_INTEL_shader_integer_functions2`]
SPIR-V extension and can be used with the
`GL_INTEL_shader_integer_functions2` GLSL extension.

### New SPIR-V Capabilities

  * <<spirvenv-capabilities-table-IntegerFunctions2INTEL,
    `IntegerFunctions2INTEL`>>

### Version History

  * Revision 1, 2019-04-30 (Ian Romanick)
  ** Initial draft
