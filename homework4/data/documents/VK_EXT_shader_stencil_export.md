# VK_EXT_shader_stencil_export

## Registry Metadata
- **Extension Name:** VK_EXT_shader_stencil_export
- **Extension Number:** 141
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Dominik Witczak @dominikwitczakamd
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (2):** VK_EXT_SHADER_STENCIL_EXPORT_SPEC_VERSION, VK_EXT_SHADER_STENCIL_EXPORT_EXTENSION_NAME

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-07-19
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLregistry}/ARB/ARB_shader_stencil_export.txt[`GL_ARB_shader_stencil_export`]
*Contributors*::
  - Dominik Witczak, AMD
  - Daniel Rakos, AMD
  - Rex Xu, AMD

### Description

This extension adds support for the SPIR-V extension
`SPV_EXT_shader_stencil_export`, providing a mechanism whereby a shader may
generate the stencil reference value per invocation.
When stencil testing is enabled, this allows the test to be performed
against the value generated in the shader.

### Version History

  * Revision 1, 2017-07-19 (Dominik Witczak)
  ** Initial draft
