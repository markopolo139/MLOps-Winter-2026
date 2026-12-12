# VK_ARM_data_graph_neural_accelerator_statistics

## Registry Metadata
- **Extension Name:** VK_ARM_data_graph_neural_accelerator_statistics
- **Extension Number:** 677
- **Type:** device
- **Author / Vendor:** ARM
- **Contact:** Kevin Petit @kpet
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (4):** VkPhysicalDeviceDataGraphNeuralAcceleratorStatisticsFeaturesARM, VkDataGraphPipelineNeuralStatisticsCreateInfoARM, VkDataGraphPipelineSessionNeuralStatisticsCreateInfoARM, VkNeuralAcceleratorStatisticsModeARM
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (8):** VK_ARM_DATA_GRAPH_NEURAL_ACCELERATOR_STATISTICS_SPEC_VERSION, VK_ARM_DATA_GRAPH_NEURAL_ACCELERATOR_STATISTICS_EXTENSION_NAME, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_NEURAL_STATISTICS_CREATE_INFO_ARM, VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_SESSION_NEURAL_STATISTICS_CREATE_INFO_ARM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DATA_GRAPH_NEURAL_ACCELERATOR_STATISTICS_FEATURES_ARM, VK_DATA_GRAPH_PIPELINE_PROPERTY_NEURAL_ACCELERATOR_DEBUG_DATABASE_ARM, VK_DATA_GRAPH_PIPELINE_PROPERTY_NEURAL_ACCELERATOR_STATISTICS_INFO_ARM, VK_DATA_GRAPH_PIPELINE_SESSION_BIND_POINT_NEURAL_ACCELERATOR_STATISTICS_ARM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-04-28
*Interactions and External Dependencies*::
  - None
*IP Status*::
    No known IP claims.
*Contributors*::
  - Kévin Petit, Arm Ltd.
  - Emma Lynn Mulier (Benyossef), Arm Ltd.

### Description

This extension adds support for getting data graph execution statistics for
Arm neural accelerators.

### New SPIR-V Capabilities

None.

### Issues

None.

### Version History

  * Revision 1, 2026-04-28 (Kévin Petit)
  ** Initial revision
