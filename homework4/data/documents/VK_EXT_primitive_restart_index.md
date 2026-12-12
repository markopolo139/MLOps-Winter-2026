# VK_EXT_primitive_restart_index

## Registry Metadata
- **Extension Name:** VK_EXT_primitive_restart_index
- **Extension Number:** 679
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Mike Blumenkrantz @zmike
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDevicePrimitiveRestartIndexFeaturesEXT
- **Introduced Commands (1):** vkCmdSetPrimitiveRestartIndexEXT
- **Introduced Enums / Constants (3):** VK_EXT_PRIMITIVE_RESTART_INDEX_SPEC_VERSION, VK_EXT_PRIMITIVE_RESTART_INDEX_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PRIMITIVE_RESTART_INDEX_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-03-10
*IP Status*::
    No known IP claims.
*Contributors*::
  - Mike Blumenkrantz, Valve
  - Spencer Fricke, LunarG
  - Ricardo Garcia, Igalia
  - Piers Daniell, NVIDIA

### Description

This extension allows setting a custom primitive restart index.
It is primarily intended to support GL emulation.

### Version History

  * Revision 1, 2026-03-10 (Mike Blumenkrantz)
  ** Internal revisions
