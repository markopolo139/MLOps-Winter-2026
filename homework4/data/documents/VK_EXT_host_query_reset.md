# VK_EXT_host_query_reset

## Registry Metadata
- **Extension Name:** VK_EXT_host_query_reset
- **Extension Number:** 262
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Bas Nieuwenhuizen @BNieuwenhuizen
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_2
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceHostQueryResetFeaturesEXT
- **Introduced Commands (1):** vkResetQueryPoolEXT
- **Introduced Enums / Constants (3):** VK_EXT_HOST_QUERY_RESET_SPEC_VERSION, VK_EXT_HOST_QUERY_RESET_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_HOST_QUERY_RESET_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-03-06
*IP Status*::
    No known IP claims.
*Contributors*::
  - Bas Nieuwenhuizen, Google
  - Faith Ekstrand, Intel
  - Jeff Bolz, NVIDIA
  - Piers Daniell, NVIDIA

### Description

This extension adds a new function to reset queries from the host.

### Promotion to Vulkan 1.2

All functionality in this extension is included in core Vulkan 1.2, with the
EXT suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2019-03-12 (Bas Nieuwenhuizen)
  ** Initial draft
