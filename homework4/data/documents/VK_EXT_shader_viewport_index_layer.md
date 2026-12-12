# VK_EXT_shader_viewport_index_layer

## Registry Metadata
- **Extension Name:** VK_EXT_shader_viewport_index_layer
- **Extension Number:** 163
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Daniel Koch @dgkoch
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** VK_VERSION_1_2
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (2):** VK_EXT_SHADER_VIEWPORT_INDEX_LAYER_SPEC_VERSION, VK_EXT_SHADER_VIEWPORT_INDEX_LAYER_EXTENSION_NAME

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-08-08
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLregistry}/ARB/ARB_shader_viewport_layer_array.txt[`GL_ARB_shader_viewport_layer_array`],
    {GLregistry}/AMD/AMD_vertex_shader_layer.txt[`GL_AMD_vertex_shader_layer`],
    {GLregistry}/AMD/AMD_vertex_shader_viewport_index.txt[`GL_AMD_vertex_shader_viewport_index`],
    and {GLregistry}/NV/NV_viewport_array2.txt[`GL_NV_viewport_array2`]
  - This extension requires the <<features-multiViewport,
    `multiViewport`>> feature.
  - This extension interacts with the <<features-tessellationShader,
    `tessellationShader`>> feature.
*Contributors*::
  - Piers Daniell, NVIDIA
  - Jeff Bolz, NVIDIA
  - Jan-Harald Fredriksen, ARM
  - Daniel Rakos, AMD
  - Slawomir Grajeswki, Intel

### Description

This extension adds support for the `ShaderViewportIndexLayerEXT`
capability from the `SPV_EXT_shader_viewport_index_layer` extension in
Vulkan.

This extension allows variables decorated with the `Layer` and
`ViewportIndex` built-ins to be exported from vertex or tessellation
shaders, using the `ShaderViewportIndexLayerEXT` capability.

When using GLSL source-based shading languages, the `gl_ViewportIndex`
and `gl_Layer` built-in variables map to the SPIR-V `ViewportIndex`
and `Layer` built-in decorations, respectively.
Behavior of these variables is extended as described in the
`GL_ARB_shader_viewport_layer_array` (or the precursor
`GL_AMD_vertex_shader_layer`, `GL_AMD_vertex_shader_viewport_index`, and
`GL_NV_viewport_array2` extensions).

The `ShaderViewportIndexLayerEXT` capability is equivalent to the
`ShaderViewportIndexLayerNV` capability added by
``VK_NV_viewport_array2``.

### Promotion to Vulkan 1.2

All functionality in this extension is included in core Vulkan 1.2.

The single `ShaderViewportIndexLayerEXT` capability from the
`SPV_EXT_shader_viewport_index_layer` extension is replaced by the
<<spirvenv-capabilities-table-ShaderViewportIndex,
`ShaderViewportIndex`>> and <<spirvenv-capabilities-table-ShaderLayer,
`ShaderLayer`>> capabilities from SPIR-V 1.5 which are enabled by the
 `shaderOutputViewportIndex` and
 `shaderOutputLayer` features,
respectively.
Additionally, if Vulkan 1.2 is supported but this extension is not, these
capabilities are optional.

Enabling both features is equivalent to enabling the
`VK_EXT_shader_viewport_index_layer` extension.

### New or Modified Built-In Variables

  * (modified) `Layer`
  * (modified)
    `ViewportIndex`

### New SPIR-V Capabilities

  * <<spirvenv-capabilities-table-ShaderViewportIndexLayerEXT,
    `ShaderViewportIndexLayerEXT`>>

### Version History

  * Revision 1, 2017-08-08 (Daniel Koch)
  ** Internal drafts
