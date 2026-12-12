# VK_KHR_cooperative_matrix

## Registry Metadata
- **Extension Name:** VK_KHR_cooperative_matrix
- **Extension Number:** 507
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Kevin Petit @kpet
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (5):** VkCooperativeMatrixPropertiesKHR, VkScopeKHR, VkComponentTypeKHR, VkPhysicalDeviceCooperativeMatrixFeaturesKHR, VkPhysicalDeviceCooperativeMatrixPropertiesKHR
- **Introduced Commands (1):** vkGetPhysicalDeviceCooperativeMatrixPropertiesKHR
- **Introduced Enums / Constants (5):** VK_KHR_COOPERATIVE_MATRIX_SPEC_VERSION, VK_KHR_COOPERATIVE_MATRIX_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COOPERATIVE_MATRIX_FEATURES_KHR, VK_STRUCTURE_TYPE_COOPERATIVE_MATRIX_PROPERTIES_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COOPERATIVE_MATRIX_PROPERTIES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-05-03
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/khr/GLSL_KHR_cooperative_matrix.txt[`GLSL_KHR_cooperative_matrix`]
*Contributors*::
  - Jeff Bolz, NVIDIA
  - Markus Tavenrath, NVIDIA
  - Daniel Koch, NVIDIA
  - Kevin Petit, Arm Ltd.
  - Boris Zanin, AMD

### Description

This extension adds support for using cooperative matrix types in SPIR-V.
Cooperative matrix types are medium-sized matrices that are primarily
supported in compute shaders, where the storage for the matrix is spread
across all invocations in some scope (usually a subgroup) and those
invocations cooperate to efficiently perform matrix multiplies.

Cooperative matrix types are defined by the
{spirv}/KHR/SPV_KHR_cooperative_matrix.html[`SPV_KHR_cooperative_matrix`]
SPIR-V extension and can be used with the
{GLSLregistry}/khr/GLSL_KHR_cooperative_matrix.txt[`GLSL_KHR_cooperative_matrix`]
GLSL extension.

This extension includes support for enumerating the matrix types and
dimensions that are supported by the implementation.

### New SPIR-V Capabilities

  * CooperativeMatrixKHR

### Issues

1.) How does cooperativeMatrixRobustBufferAccess interact with
nullDescriptor?

*RESOLVED*: nullDescriptor is not allowed here While drivers can handle
going OOB into a buffer, if there is not buffer, via nullDescriptor, it is
invalid to load/store from the cooperative matrix.

### Version History

  * Revision 2, 2023-05-03 (Kevin Petit)
  ** First KHR revision
  * Revision 1, 2019-02-05 (Jeff Bolz)
  ** NVIDIA vendor extension
