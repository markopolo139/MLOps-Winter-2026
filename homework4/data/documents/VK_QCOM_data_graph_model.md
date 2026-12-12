# VK_QCOM_data_graph_model

## Registry Metadata
- **Extension Name:** VK_QCOM_data_graph_model
- **Extension Number:** 630
- **Type:** device
- **Author / Vendor:** QCOM
- **Contact:** Matthew Netsch @mnetsch
- **Platform:** cross-platform
- **Depends On:** VK_ARM_data_graph
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (4):** VkDataGraphModelCacheTypeQCOM, VkPipelineCacheHeaderVersionDataGraphQCOM, VkDataGraphPipelineBuiltinModelCreateInfoQCOM, VkPhysicalDeviceDataGraphModelFeaturesQCOM
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (10):** VK_QCOM_DATA_GRAPH_MODEL_SPEC_VERSION, VK_QCOM_DATA_GRAPH_MODEL_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DATA_GRAPH_MODEL_FEATURES_QCOM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_BUILTIN_MODEL_CREATE_INFO_QCOM, VK_PHYSICAL_DEVICE_DATA_GRAPH_PROCESSING_ENGINE_TYPE_NEURAL_QCOM, VK_PHYSICAL_DEVICE_DATA_GRAPH_PROCESSING_ENGINE_TYPE_COMPUTE_QCOM, VK_PHYSICAL_DEVICE_DATA_GRAPH_OPERATION_TYPE_NEURAL_MODEL_QCOM, VK_PIPELINE_CACHE_HEADER_VERSION_DATA_GRAPH_QCOM, VK_PHYSICAL_DEVICE_DATA_GRAPH_OPERATION_TYPE_BUILTIN_MODEL_QCOM, VK_DATA_GRAPH_MODEL_TOOLCHAIN_VERSION_LENGTH_QCOM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-06-24
*Interactions and External Dependencies*::
  - This extension interacts with ``VK_ARM_tensors``
*Contributors*::
  - Matthew Netsch, Qualcomm Technologies, Inc
  - Rob VanReenen, Qualcomm Technologies, Inc
  - Balaji Calidas, Qualcomm Technologies, Inc
  - Jacob Yenney, Qualcomm Technologies, Inc
  - Kévin Petit, Arm Ltd.

### Description

This extension supports new
`VkPhysicalDeviceDataGraphProcessingEngineTypeARM`, and
`VkPhysicalDeviceDataGraphOperationTypeARM` types for data graph
pipelines added in ``VK_ARM_data_graph``.

A new pipeline cache type is also added to seamlessly import ML models such
as ONNX through QNN workflow, and run them on the device or an external
compute engine.

### Version History

  * Revision 1, 2025-06-24 (Matthew Netsch)
  ** Initial revision
