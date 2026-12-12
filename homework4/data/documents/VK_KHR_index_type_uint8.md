# VK_KHR_index_type_uint8

## Registry Metadata
- **Extension Name:** VK_KHR_index_type_uint8
- **Extension Number:** 534
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Piers Daniell @pdaniell-nv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_4
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (1):** VkPhysicalDeviceIndexTypeUint8FeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_KHR_INDEX_TYPE_UINT8_SPEC_VERSION, VK_KHR_INDEX_TYPE_UINT8_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_INDEX_TYPE_UINT8_FEATURES_KHR, VK_INDEX_TYPE_UINT8_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-06-06
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jeff Bolz, NVIDIA

### Description

This extension allows `uint8_t` indices to be used with
`vkCmdBindIndexBuffer.`

### Promotion to Vulkan 1.4

Functionality in this extension is included in core Vulkan 1.4 with the KHR
suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2023-06-06 (Piers Daniell)
  ** Internal revisions
