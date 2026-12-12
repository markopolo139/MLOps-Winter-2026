# VK_KHR_vertex_attribute_divisor

## Registry Metadata
- **Extension Name:** VK_KHR_vertex_attribute_divisor
- **Extension Number:** 526
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Shahbaz Youssefi @syoussefi
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_4
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (4):** VkPhysicalDeviceVertexAttributeDivisorPropertiesKHR, VkVertexInputBindingDivisorDescriptionKHR, VkPipelineVertexInputDivisorStateCreateInfoKHR, VkPhysicalDeviceVertexAttributeDivisorFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_KHR_VERTEX_ATTRIBUTE_DIVISOR_SPEC_VERSION, VK_KHR_VERTEX_ATTRIBUTE_DIVISOR_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VERTEX_ATTRIBUTE_DIVISOR_PROPERTIES_KHR, VK_STRUCTURE_TYPE_PIPELINE_VERTEX_INPUT_DIVISOR_STATE_CREATE_INFO_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VERTEX_ATTRIBUTE_DIVISOR_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-09-20
*IP Status*::
    No known IP claims.
*Contributors*::
  - Shahbaz Youssefi, Google
  - Contributors to ``VK_EXT_vertex_attribute_divisor``

### Description

This extension is based on the ``VK_EXT_vertex_attribute_divisor``
extension.
The only difference is the new property `supportsNonZeroFirstInstance`,
which indicates support for non-zero values in `firstInstance.`
This allows the extension to be supported on implementations that have
traditionally only supported OpenGL ES.

### Promotion to Vulkan 1.4

Functionality in this extension is included in core Vulkan 1.4 with the KHR
suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2023-09-20 (Shahbaz Youssefi)
  ** First Version, based on ``VK_EXT_vertex_attribute_divisor``
