# VK_AMDX_shader_enqueue

## Registry Metadata
- **Extension Name:** VK_AMDX_shader_enqueue
- **Extension Number:** 135
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Tobias Hector @tobski
- **Platform:** provisional
- **Depends On:** ((VK_KHR_synchronization2+VK_KHR_spirv_1_4+VK_EXT_extended_dynamic_state),VK_VERSION_1_3)+VK_KHR_maintenance5+VK_KHR_pipeline_library
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** Yes
- **Ratified:** N/A
- **Introduced Types / Structs (8):** VkPhysicalDeviceShaderEnqueueFeaturesAMDX, VkPhysicalDeviceShaderEnqueuePropertiesAMDX, VkExecutionGraphPipelineScratchSizeAMDX, VkExecutionGraphPipelineCreateInfoAMDX, VkDispatchGraphInfoAMDX, VkDispatchGraphCountInfoAMDX, VkPipelineShaderStageNodeCreateInfoAMDX, VkDeviceOrHostAddressConstAMDX
- **Introduced Commands (7):** vkCreateExecutionGraphPipelinesAMDX, vkGetExecutionGraphPipelineScratchSizeAMDX, vkGetExecutionGraphPipelineNodeIndexAMDX, vkCmdInitializeGraphScratchMemoryAMDX, vkCmdDispatchGraphAMDX, vkCmdDispatchGraphIndirectAMDX, vkCmdDispatchGraphIndirectCountAMDX
- **Introduced Enums / Constants (12):** VK_AMDX_SHADER_ENQUEUE_SPEC_VERSION, VK_AMDX_SHADER_ENQUEUE_EXTENSION_NAME, VK_SHADER_INDEX_UNUSED_AMDX, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_ENQUEUE_FEATURES_AMDX, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_ENQUEUE_PROPERTIES_AMDX, VK_STRUCTURE_TYPE_EXECUTION_GRAPH_PIPELINE_SCRATCH_SIZE_AMDX, VK_STRUCTURE_TYPE_EXECUTION_GRAPH_PIPELINE_CREATE_INFO_AMDX, VK_STRUCTURE_TYPE_PIPELINE_SHADER_STAGE_NODE_CREATE_INFO_AMDX, VK_BUFFER_USAGE_EXECUTION_GRAPH_SCRATCH_BIT_AMDX, VK_PIPELINE_BIND_POINT_EXECUTION_GRAPH_AMDX, VK_BUFFER_USAGE_2_EXECUTION_GRAPH_SCRATCH_BIT_AMDX, VK_PIPELINE_CREATE_2_EXECUTION_GRAPH_BIT_AMDX

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-07-17

*Provisional*::

*This extension is _provisional_ and should not be used in production
applications.
The functionality may change in ways that break backwards compatibility
between revisions, and before final release.*

*Contributors*::
  - Tobias Hector, AMD
  - Matthaeus Chajdas, AMD
  - Maciej Jesionowski, AMD
  - Robert Martin, AMD
  - Qun Lin, AMD
  - Rex Xu, AMD
  - Dominik Witczak, AMD
  - Karthik Srinivasan, AMD
  - Nicolai Haehnle, AMD
  - Stuart Smith, AMD

### Description

This extension adds the ability for developers to enqueue mesh and compute
shader workgroups from other compute shaders.

### Version History

  * Revision 2, 2024-07-17 (Tobias Hector)
  ** Add mesh nodes
  * Revision 1, 2021-07-22 (Tobias Hector)
  ** Initial revision
