# VK_ARM_data_graph

## Registry Metadata
- **Extension Name:** VK_ARM_data_graph
- **Extension Number:** 508
- **Type:** device
- **Author / Vendor:** ARM
- **Contact:** Kevin Petit @kpet
- **Platform:** cross-platform
- **Depends On:** VK_VERSION_1_3+(VK_KHR_extended_flags,VK_KHR_maintenance5)+VK_KHR_deferred_host_operations
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (32):** VkPhysicalDeviceDataGraphFeaturesARM, VkDataGraphPipelineSessionARM, VkDataGraphPipelineSessionBindPointARM, VkDataGraphPipelineSessionBindPointTypeARM, VkDataGraphPipelineConstantARM, VkDataGraphPipelineResourceInfoARM, VkDataGraphPipelineCompilerControlCreateInfoARM, VkDataGraphPipelineCreateInfoARM, VkDataGraphPipelineShaderModuleCreateInfoARM, VkDataGraphPipelineSessionCreateInfoARM, VkDataGraphPipelineSessionCreateFlagsARM, VkDataGraphPipelineSessionCreateFlagBitsARM, VkDataGraphPipelineSessionBindPointRequirementsInfoARM, VkDataGraphPipelineSessionBindPointRequirementARM, VkDataGraphPipelineSessionMemoryRequirementsInfoARM, VkBindDataGraphPipelineSessionMemoryInfoARM, VkDataGraphPipelineInfoARM, VkDataGraphPipelinePropertyQueryResultARM, VkDataGraphPipelinePropertyARM, VkDataGraphPipelineIdentifierCreateInfoARM, VkDataGraphPipelineDispatchFlagsARM, VkDataGraphPipelineDispatchFlagBitsARM, VkDataGraphPipelineDispatchInfoARM, VkPhysicalDeviceDataGraphProcessingEngineTypeARM, VkPhysicalDeviceDataGraphOperationTypeARM, VkPhysicalDeviceDataGraphProcessingEngineARM, VkQueueFamilyDataGraphPropertiesARM, VkDataGraphProcessingEngineCreateInfoARM, VkPhysicalDeviceQueueFamilyDataGraphProcessingEngineInfoARM, VkQueueFamilyDataGraphProcessingEnginePropertiesARM, VkPhysicalDeviceDataGraphOperationSupportARM, VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM
- **Introduced Commands (11):** vkCreateDataGraphPipelinesARM, vkCreateDataGraphPipelineSessionARM, vkGetDataGraphPipelineSessionBindPointRequirementsARM, vkGetDataGraphPipelineSessionMemoryRequirementsARM, vkBindDataGraphPipelineSessionMemoryARM, vkDestroyDataGraphPipelineSessionARM, vkCmdDispatchDataGraphARM, vkGetDataGraphPipelineAvailablePropertiesARM, vkGetDataGraphPipelinePropertiesARM, vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM, vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM
- **Introduced Enums / Constants (32):** VK_ARM_DATA_GRAPH_SPEC_VERSION, VK_ARM_DATA_GRAPH_EXTENSION_NAME, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_CREATE_INFO_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_SESSION_CREATE_INFO_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_RESOURCE_INFO_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_CONSTANT_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_SESSION_MEMORY_REQUIREMENTS_INFO_ARM, VK_STRUCTURE_TYPE_BIND_DATA_GRAPH_PIPELINE_SESSION_MEMORY_INFO_ARM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DATA_GRAPH_FEATURES_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_SHADER_MODULE_CREATE_INFO_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_PROPERTY_QUERY_RESULT_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_INFO_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_COMPILER_CONTROL_CREATE_INFO_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_SESSION_BIND_POINT_REQUIREMENTS_INFO_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_SESSION_BIND_POINT_REQUIREMENT_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_IDENTIFIER_CREATE_INFO_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_DISPATCH_INFO_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PROCESSING_ENGINE_CREATE_INFO_ARM, VK_STRUCTURE_TYPE_QUEUE_FAMILY_DATA_GRAPH_PROCESSING_ENGINE_PROPERTIES_ARM, VK_STRUCTURE_TYPE_QUEUE_FAMILY_DATA_GRAPH_PROPERTIES_ARM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_QUEUE_FAMILY_DATA_GRAPH_PROCESSING_ENGINE_INFO_ARM, VK_OBJECT_TYPE_DATA_GRAPH_PIPELINE_SESSION_ARM, VK_PIPELINE_BIND_POINT_DATA_GRAPH_ARM, VK_QUEUE_DATA_GRAPH_BIT_ARM, VK_PIPELINE_STAGE_2_DATA_GRAPH_BIT_ARM, VK_ACCESS_2_DATA_GRAPH_READ_BIT_ARM, VK_ACCESS_2_DATA_GRAPH_WRITE_BIT_ARM, VK_TENSOR_USAGE_DATA_GRAPH_BIT_ARM, VK_FORMAT_FEATURE_2_TENSOR_DATA_GRAPH_BIT_ARM, VK_BUFFER_USAGE_2_DATA_GRAPH_FOREIGN_DESCRIPTOR_BIT_ARM, VK_MAX_PHYSICAL_DEVICE_DATA_GRAPH_OPERATION_SET_NAME_SIZE_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_CONSTANT_TENSOR_SEMI_STRUCTURED_SPARSITY_INFO_ARM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-06-18
*Interactions and External Dependencies*::
  - This extension requires {spirv}/EXT/SPV_ARM_graph.html[`SPV_ARM_graph`]
  - This extension interacts with ``VK_EXT_mutable_descriptor_type``
  - This extension interacts with ``VK_EXT_pipeline_protected_access``
  - This extension interacts with ``VK_ARM_tensors``
  - This extension interacts with ``VK_EXT_descriptor_buffer``
  - This extension interacts with ``VK_KHR_maintenance6``
*IP Status*::
    No known IP claims.
*Contributors*::
  - Kévin Petit, Arm Ltd.
  - Emma Ben Yossef, Arm Ltd.
  - Stefano Bucciarelli, Arm Ltd.
  - Marco Cattani, Arm Ltd.
  - Aaron DeBattista, Arm Ltd.
  - Jan-Harald Fredriksen, Arm Ltd.
  - Einar Hov, Arm Ltd.
  - Robert Hughes, Arm Ltd.
  - Oualid Khelifi, Arm Ltd.
  - Derek Lamberti, Arm Ltd.
  - Chetan Mistry, Arm Ltd.
  - Georgios Teneketzis, Arm Ltd.
  - Matthew Netsch, Qualcomm Technologies, Inc

### Description

This extension adds support for a new type of pipeline, data graph
pipelines, that provide an encapsulation construct for computational graphs
operating on full resources (e.g. ML/AI graphs, image processing pipelines,
etc).
This extension only supports tensor resources and does not define any
operations that can be used within those graphs.
These operations will be defined by separate extensions.

### New SPIR-V Capabilities

  * GraphARM

### Issues

1) Should graph pipeline resource info structures be integrated into
pipeline layouts? Would a new graph pipeline layout be a better fit?

*RESOLVED*: Graph pipeline resource info are passed separately at pipeline
creation time.

2) Do we need a new shader stage for graph pipelines for use in creating
descriptor set layouts?

*RESOLVED*: Currently using `VK_SHADER_STAGE_ALL.`

3) Should this extension provide applications with a way of knowing which
combinations of sparsity information implementations can take advantage of
when processing graph constants?

*RESOLVED*: No.
Describing the exact combinations is in some cases complex and it is always
valid for implementations to ignore the sparsity information and treat the
data as dense.
Specific implementations can provide guidance to application writers if they
so desire and applications are encouraged to always provide sparsity
information that they have.

### Version History

  * Revision 1, 2025-06-18 (Kévin Petit)
  ** Initial revision
