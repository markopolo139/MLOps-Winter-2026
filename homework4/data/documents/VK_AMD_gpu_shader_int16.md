# VK_AMD_gpu_shader_int16

## Registry Metadata
- **Extension Name:** VK_AMD_gpu_shader_int16
- **Extension Number:** 133
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Qun Lin @linqun
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** VK_KHR_shader_float16_int8
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (2):** VK_AMD_GPU_SHADER_INT16_SPEC_VERSION, VK_AMD_GPU_SHADER_INT16_EXTENSION_NAME

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-04-11
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLregistry}/AMD/AMD_gpu_shader_int16.txt[`GL_AMD_gpu_shader_int16`]
*Contributors*::
  - Daniel Rakos, AMD
  - Dominik Witczak, AMD
  - Matthaeus G. Chajdas, AMD
  - Rex Xu, AMD
  - Timothy Lottes, AMD
  - Zhi Cai, AMD

### Description

This extension adds support for using 16-bit integer variables in shaders.

### Deprecation by `VK_KHR_shader_float16_int8`

Functionality in this extension is included in the
``VK_KHR_shader_float16_int8`` extension, when the
 `shaderInt16` and <<features-shaderFloat16,
`shaderFloat16`>> features are enabled.

### Version History

  * Revision 2, 2019-04-11 (Tobias Hector)
  ** Marked as deprecated
  * Revision 1, 2017-06-18 (Dominik Witczak)
  ** First version
