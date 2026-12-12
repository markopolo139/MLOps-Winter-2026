# VK_EXT_shader_subgroup_partitioned

## Registry Metadata
- **Extension Name:** VK_EXT_shader_subgroup_partitioned
- **Extension Number:** 663
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderSubgroupPartitionedFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_SHADER_SUBGROUP_PARTITIONED_SPEC_VERSION, VK_EXT_SHADER_SUBGROUP_PARTITIONED_EXTENSION_NAME, VK_SUBGROUP_FEATURE_PARTITIONED_BIT_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_SUBGROUP_PARTITIONED_FEATURES_EXT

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
{spirv}/EXT/SPV_EXT_shader_subgroup_partitioned.html[`SPV_EXT_shader_subgroup_partitioned`]
SPIR-V extension.
Support for these new operations is advertised via the
`VK_SUBGROUP_FEATURE_PARTITIONED_BIT_EXT` bit.
Note that there is not a new GLSL extension since
`SPV_EXT_shader_subgroup_partitioned` is compatible with
`SPV_NV_shader_subgroup_partitioned`, so the
`GL_NV_shader_subgroup_partitioned` GLSL extension can still be used.

This extension requires Vulkan 1.1, for general subgroup support.

### Version History

  * Revision 1, 2025-11-12 (Jeff Bolz)
  ** Promoted from ``VK_NV_shader_subgroup_partitioned``
