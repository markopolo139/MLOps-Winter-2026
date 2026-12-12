# VK_KHR_shader_maximal_reconvergence

## Registry Metadata
- **Extension Name:** VK_KHR_shader_maximal_reconvergence
- **Extension Number:** 435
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
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderMaximalReconvergenceFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_SHADER_MAXIMAL_RECONVERGENCE_SPEC_VERSION, VK_KHR_SHADER_MAXIMAL_RECONVERGENCE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_MAXIMAL_RECONVERGENCE_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-11-12
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - Requires SPIR-V 1.3.
  - This extension requires
    {spirv}/KHR/SPV_KHR_maximal_reconvergence.html[`SPV_KHR_maximal_reconvergence`]
*Contributors*::
  - Alan Baker, Google

### Description

This extension allows the use of the `SPV_KHR_maximal_reconvergence` SPIR-V
extension in shader modules.
`SPV_KHR_maximal_reconvergence` provides stronger guarantees that diverged
subgroups will reconverge.
These guarantees should match shader author intuition about divergence and
reconvergence of invocations based on the structure of the code in the HLL.

Developers should utilize this extension if they require stronger guarantees
about reconvergence than either the core spec or
SPV_KHR_subgroup_uniform_control_flow.
This extension will define the rules that govern how invocations diverge and
reconverge in a way that should match developer intuition.
It allows robust programs to be written relying on subgroup operations and
other tangled instructions.

### Version History

* Revision 1, 2021-11-12 (Alan Baker)
  - Internal draft version
