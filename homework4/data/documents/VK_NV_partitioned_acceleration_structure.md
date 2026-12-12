# VK_NV_partitioned_acceleration_structure

## Registry Metadata
- **Extension Name:** VK_NV_partitioned_acceleration_structure
- **Extension Number:** 571
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Vikram Kushwaha @vkushwaha
- **Platform:** cross-platform
- **Depends On:** VK_KHR_acceleration_structure
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (13):** VkPhysicalDevicePartitionedAccelerationStructureFeaturesNV, VkPhysicalDevicePartitionedAccelerationStructurePropertiesNV, VkPartitionedAccelerationStructureFlagsNV, VkPartitionedAccelerationStructureOpTypeNV, VkBuildPartitionedAccelerationStructureIndirectCommandNV, VkPartitionedAccelerationStructureInstanceFlagsNV, VkPartitionedAccelerationStructureInstanceFlagBitsNV, VkPartitionedAccelerationStructureWriteInstanceDataNV, VkPartitionedAccelerationStructureUpdateInstanceDataNV, VkPartitionedAccelerationStructureWritePartitionTranslationDataNV, VkWriteDescriptorSetPartitionedAccelerationStructureNV, VkPartitionedAccelerationStructureInstancesInputNV, VkBuildPartitionedAccelerationStructureInfoNV
- **Introduced Commands (2):** vkGetPartitionedAccelerationStructuresBuildSizesNV, vkCmdBuildPartitionedAccelerationStructuresNV
- **Introduced Enums / Constants (10):** VK_NV_PARTITIONED_ACCELERATION_STRUCTURE_SPEC_VERSION, VK_NV_PARTITIONED_ACCELERATION_STRUCTURE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PARTITIONED_ACCELERATION_STRUCTURE_FEATURES_NV, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PARTITIONED_ACCELERATION_STRUCTURE_PROPERTIES_NV, VK_STRUCTURE_TYPE_WRITE_DESCRIPTOR_SET_PARTITIONED_ACCELERATION_STRUCTURE_NV, VK_STRUCTURE_TYPE_PARTITIONED_ACCELERATION_STRUCTURE_INSTANCES_INPUT_NV, VK_STRUCTURE_TYPE_BUILD_PARTITIONED_ACCELERATION_STRUCTURE_INFO_NV, VK_STRUCTURE_TYPE_PARTITIONED_ACCELERATION_STRUCTURE_FLAGS_NV, VK_DESCRIPTOR_TYPE_PARTITIONED_ACCELERATION_STRUCTURE_NV, VK_PARTITIONED_ACCELERATION_STRUCTURE_PARTITION_INDEX_GLOBAL_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-01-09
*Contributors*::
  - Vikram Kushwaha, NVIDIA
  - Eric Werness, NVIDIA
  - Christoph Kubisch, NVIDIA
  - Jan Schmid, NVIDIA
  - Pyarelal Knowles, NVIDIA

### Description

With an increase in scene complexity and expansive game worlds, the number
of instances has surged in ray tracing over the last few years.
The current Top Level Acceleration Structure (TLAS) API necessitates a full
rebuild of the entire data structure even when only a few instances are
modified.

This extension introduces Partitioned Top Level Acceleration Structures
(PTLAS) as an alternative to the existing TLAS.
PTLAS enables the efficient reuse of previously constructed parts of the
acceleration structure, resulting in much faster build times and supporting
a higher number of instances.

### Version History

  * Revision 1, 2025-01-09 (Vikram Kushwaha)
  ** Initial draft
