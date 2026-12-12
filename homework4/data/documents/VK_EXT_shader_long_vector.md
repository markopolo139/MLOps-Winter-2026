# VK_EXT_shader_long_vector

## Registry Metadata
- **Extension Name:** VK_EXT_shader_long_vector
- **Extension Number:** 636
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_VERSION_1_2
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (2):** VkPhysicalDeviceShaderLongVectorFeaturesEXT, VkPhysicalDeviceShaderLongVectorPropertiesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_SHADER_LONG_VECTOR_SPEC_VERSION, VK_EXT_SHADER_LONG_VECTOR_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_LONG_VECTOR_FEATURES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_LONG_VECTOR_PROPERTIES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-06-24
*Interactions and External Dependencies*::
  - This extension requires
    {spirv}/EXT/SPV_EXT_long_vector.html[`SPV_EXT_long_vector`]
  - This extension provides API support for
    {GLSLregistry}/ext/GLSL_EXT_long_vector.txt[`GL_EXT_long_vector`]
*Contributors*::
  - Jeff Bolz, NVIDIA
  - Spencer Fricke, LunarG

### Description

This extension adds support for using vector types with more than four
components in SPIR-V.

Long vector types are defined by the
{spirv}/EXT/SPV_EXT_long_vector.html[`SPV_EXT_long_vector`] SPIR-V extension
and can be used with the
{GLSLregistry}/ext/GLSL_EXT_long_vector.txt[`GL_EXT_long_vector`] GLSL
extension.

### New SPIR-V Capabilities

  * LongVectorEXT

### Issues

### Version History

  * Revision 1, 2025-06-24 (Jeff Bolz)
  ** Initial revisions
