# VK_AMD_gpu_shader_half_float

## Registry Metadata
- **Extension Name:** VK_AMD_gpu_shader_half_float
- **Extension Number:** 37
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Dominik Witczak @dominikwitczakamd
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** VK_KHR_shader_float16_int8
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (2):** VK_AMD_GPU_SHADER_HALF_FLOAT_SPEC_VERSION, VK_AMD_GPU_SHADER_HALF_FLOAT_EXTENSION_NAME

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-04-11
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLregistry}/AMD/AMD_gpu_shader_half_float.txt[`GL_AMD_gpu_shader_half_float`]
*Contributors*::
  - Daniel Rakos, AMD
  - Dominik Witczak, AMD
  - Donglin Wei, AMD
  - Graham Sellers, AMD
  - Qun Lin, AMD
  - Rex Xu, AMD

### Description

This extension adds support for using half float variables in shaders.

### Deprecation by `VK_KHR_shader_float16_int8`

Functionality in this extension is included in the
``VK_KHR_shader_float16_int8`` extension, when the
 `shaderFloat16` feature is enabled.

### Version History

  * Revision 2, 2019-04-11 (Tobias Hector)
  ** Marked as deprecated
  * Revision 1, 2016-09-21 (Dominik Witczak)
  ** Initial draft
