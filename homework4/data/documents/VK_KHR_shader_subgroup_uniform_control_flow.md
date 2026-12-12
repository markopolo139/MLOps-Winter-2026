# VK_KHR_shader_subgroup_uniform_control_flow

## Registry Metadata
- **Extension Name:** VK_KHR_shader_subgroup_uniform_control_flow
- **Extension Number:** 324
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Alan Baker @alan-baker
- **Platform:** cross-platform
- **Depends On:** VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderSubgroupUniformControlFlowFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_SHADER_SUBGROUP_UNIFORM_CONTROL_FLOW_SPEC_VERSION, VK_KHR_SHADER_SUBGROUP_UNIFORM_CONTROL_FLOW_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_SUBGROUP_UNIFORM_CONTROL_FLOW_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2020-08-27
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - Requires SPIR-V 1.3.
  - This extension provides API support for
    {GLSLregistry}/ext/GL_EXT_subgroupuniform_qualifier.txt[`GL_EXT_subgroupuniform_qualifier`]
*Contributors*::
  - Alan Baker, Google
  - Jeff Bolz, NVIDIA

### Description

This extension allows the use of the `SPV_KHR_subgroup_uniform_control_flow`
SPIR-V extension in shader modules.
`SPV_KHR_subgroup_uniform_control_flow` provides stronger guarantees that
diverged subgroups will reconverge.

Developers should utilize this extension if they use subgroup operations to
reduce the work performed by a uniform subgroup.
This extension will guarantee that uniform subgroup will reconverge in the
same manner as invocation groups (see "`Uniform Control Flow`" in the
Khronos SPIR-V Specification).

### Version History

  * Revision 1, 2020-08-27 (Alan Baker)
  ** Internal draft version
