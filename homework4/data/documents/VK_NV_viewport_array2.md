# VK_NV_viewport_array2

## Registry Metadata
- **Extension Name:** VK_NV_viewport_array2
- **Extension Number:** 97
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Daniel Koch @dgkoch
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_NV_VIEWPORT_ARRAY_2_SPEC_VERSION, VK_NV_VIEWPORT_ARRAY_2_EXTENSION_NAME, VK_NV_VIEWPORT_ARRAY2_SPEC_VERSION, VK_NV_VIEWPORT_ARRAY2_EXTENSION_NAME

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-02-15
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLregistry}/NV/NV_viewport_array2.txt[`GL_NV_viewport_array2`]
  - This extension requires the <<features-geometryShader,
    `geometryShader`>> and <<features-multiViewport,
    `multiViewport`>> features.
  - This extension interacts with the <<features-tessellationShader,
    `tessellationShader`>> feature.
*Contributors*::
  - Piers Daniell, NVIDIA
  - Jeff Bolz, NVIDIA

### Description

This extension adds support for the following SPIR-V extension in Vulkan:

  * `SPV_NV_viewport_array2`

which allows a single primitive to be broadcast to multiple viewports and/or
multiple layers.
A new shader built-in output `ViewportMaskNV` is provided, which allows a
single primitive to be output to multiple viewports simultaneously.
Also, a new SPIR-V decoration is added to control whether the effective
viewport index is added into the variable decorated with the `Layer`
built-in decoration.
These capabilities allow a single primitive to be output to multiple layers
simultaneously.

This extension allows variables decorated with the `Layer` and
`ViewportIndex` built-ins to be exported from vertex or tessellation
shaders, using the `ShaderViewportIndexLayerNV` capability.

This extension adds a new `ViewportMaskNV` built-in decoration that is
available for output variables in vertex, tessellation evaluation, and
geometry shaders, and a new `ViewportRelativeNV` decoration that can be
added on variables decorated with `Layer` when using the
`ShaderViewportMaskNV` capability.

When using GLSL source-based shading languages, the `gl_ViewportMask[]`
built-in output variable and `viewport_relative` layout qualifier from
`GL_NV_viewport_array2` map to the `ViewportMaskNV` and
`ViewportRelativeNV` decorations, respectively.
Behavior is described in the `GL_NV_viewport_array2` extension
specification.

The `ShaderViewportIndexLayerNV` capability is equivalent to the
`ShaderViewportIndexLayerEXT` capability added by
``VK_EXT_shader_viewport_index_layer``.

### New or Modified Built-In Variables

  * (modified) `Layer`
  * (modified)
    `ViewportIndex`
  * `ViewportMaskNV`

### New Variable Decoration

  * <<interfaces-builtin-variables-layer,`ViewportRelativeNV` in
    `Layer`>>

### New SPIR-V Capabilities

  * <<spirvenv-capabilities-table-ShaderViewportIndexLayerEXT,
    `ShaderViewportIndexLayerNV`>>
  * <<spirvenv-capabilities-table-ShaderViewportMaskNV,
    `ShaderViewportMaskNV`>>

### Version History

  * Revision 1, 2017-02-15 (Daniel Koch)
  ** Internal revisions
