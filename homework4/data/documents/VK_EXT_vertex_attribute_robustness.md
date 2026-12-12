# VK_EXT_vertex_attribute_robustness

## Registry Metadata
- **Extension Name:** VK_EXT_vertex_attribute_robustness
- **Extension Number:** 609
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Piers Daniell @pdaniell-nv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_KHR_maintenance9
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceVertexAttributeRobustnessFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_VERTEX_ATTRIBUTE_ROBUSTNESS_SPEC_VERSION, VK_EXT_VERTEX_ATTRIBUTE_ROBUSTNESS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VERTEX_ATTRIBUTE_ROBUSTNESS_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-11-01
*IP Status*::
    No known IP claims.
*Contributors*::
  - Daniel Story, Nintendo

### Description

It can be detrimental to performance for applications to have to define fake
vertex attribute locations and buffer bindings for vertex shaders that may
reference attribute locations for which there is no vertex data.

This extension allows applications to not have to specify fake vertex
attribute locations, and if the vertex shader reads those attributes it will
read (0,0,0,0) or (0,0,0,1).

### Promotion to `VK_KHR_maintenance9`

The same functionality is provided by `VK_KHR_maintenance9`, but
enabled by the `maintenance9` feature instead.
The `VkPhysicalDeviceVertexAttributeRobustnessFeaturesEXT` structure was
not included in the maintenance extension.

### Issues

None

### Version History

  * Revision 1, 2024-11-01 (Piers Daniell)
  ** Internal revisions
