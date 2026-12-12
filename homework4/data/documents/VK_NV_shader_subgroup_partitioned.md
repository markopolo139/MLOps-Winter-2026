# VK_NV_shader_subgroup_partitioned

## Registry Metadata
- **Extension Name:** VK_NV_shader_subgroup_partitioned
- **Extension Number:** 199
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_VERSION_1_1
- **Promoted To:** VK_EXT_shader_subgroup_partitioned
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_NV_SHADER_SUBGROUP_PARTITIONED_SPEC_VERSION, VK_NV_SHADER_SUBGROUP_PARTITIONED_EXTENSION_NAME, VK_SUBGROUP_FEATURE_PARTITIONED_BIT_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-11-12
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/nv/GL_NV_shader_subgroup_partitioned.txt[`GL_NV_shader_subgroup_partitioned`]
*Contributors*::
  - Jeff Bolz, NVIDIA

### Description

This extension enables support for a new class of
 group operations on <<shaders-scope-subgroup,
subgroups>> via the
{GLSLregistry}/nv/GL_NV_shader_subgroup_partitioned.txt[`GL_NV_shader_subgroup_partitioned`]
GLSL extension and
{spirv}/NV/SPV_NV_shader_subgroup_partitioned.html[`SPV_NV_shader_subgroup_partitioned`]
SPIR-V extension.
Support for these new operations is advertised via the
`VK_SUBGROUP_FEATURE_PARTITIONED_BIT_NV` bit.

This extension requires Vulkan 1.1, for general subgroup support.

### Promotion to `VK_EXT_shader_subgroup_partitioned`

All functionality in this extension is included in
``VK_EXT_shader_subgroup_partitioned``, with the suffix changed to EXT.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2018-03-17 (Jeff Bolz)
  ** Internal revisions
