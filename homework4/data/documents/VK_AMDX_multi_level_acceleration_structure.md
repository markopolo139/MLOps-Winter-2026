# VK_AMDX_multi_level_acceleration_structure

## Registry Metadata
- **Extension Name:** VK_AMDX_multi_level_acceleration_structure
- **Extension Number:** 649
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Stu Smith @stu-s
- **Platform:** provisional
- **Depends On:** VK_KHR_acceleration_structure+(VK_KHR_maintenance5,VK_VERSION_1_4)
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** Yes
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceMultiLevelAccelerationStructureFeaturesAMDX
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_AMDX_MULTI_LEVEL_ACCELERATION_STRUCTURE_SPEC_VERSION, VK_AMDX_MULTI_LEVEL_ACCELERATION_STRUCTURE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MULTI_LEVEL_ACCELERATION_STRUCTURE_FEATURES_AMDX, VK_PIPELINE_CREATE_2_RAY_TRACING_ALLOW_MULTI_LEVEL_ACCELERATION_STRUCTURES_BIT_AMDX, VK_ACCELERATION_STRUCTURE_TYPE_MID_LEVEL_AMDX

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-11-01
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - Interacts with ``VK_KHR_ray_tracing_pipeline``
  - Interacts with ``VK_KHR_ray_query``
*Contributors*::
  - Stu Smith, AMD
  - Holger Gruen, AMD
  - Aaron Hagan, AMD

### Description

This extension provides the ability to add up to 2 extra levels of instances
to the acceleration structure hierarchy, giving applications more control
over the granularity of large world updates, and enabling more possibilities
for reduced memory footprints due to geometry reuse.

### New Built-In Variables

  * `HitInstanceLevelAMDX`

### New SPIR-V Capabilities

  * RayTracingMultiLevelAccelerationStructureAMDX
  * RayQueryMultiLevelAccelerationStructureAMDX

### Issues

None.

### Examples

None.

### Version History

  * Revision 1, 2026-11-01 (Stu Smith)
  ** Initial revision.
