# VK_EXT_primitive_topology_list_restart

## Registry Metadata
- **Extension Name:** VK_EXT_primitive_topology_list_restart
- **Extension Number:** 357
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Shahbaz Youssefi @syoussefi
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDevicePrimitiveTopologyListRestartFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_PRIMITIVE_TOPOLOGY_LIST_RESTART_SPEC_VERSION, VK_EXT_PRIMITIVE_TOPOLOGY_LIST_RESTART_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PRIMITIVE_TOPOLOGY_LIST_RESTART_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-01-11
*IP Status*::
    No known IP claims.
*Contributors*::
  - Courtney Goeltzenleuchter, Google
  - Shahbaz Youssefi, Google

### Description

This extension allows list primitives to use the primitive restart index
value.
This provides a more efficient implementation when layering OpenGL
functionality on Vulkan by avoiding emulation which incurs data copies.

### Version History

  * Revision 0, 2020-09-14 (Courtney Goeltzenleuchter)
  ** Internal revisions

  * Revision 1, 2021-01-11 (Shahbaz Youssefi)
  ** Add the `primitiveTopologyPatchListRestart` feature
  ** Internal revisions
