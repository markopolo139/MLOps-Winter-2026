# VK_EXT_index_type_uint8

## Registry Metadata
- **Extension Name:** VK_EXT_index_type_uint8
- **Extension Number:** 266
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Piers Daniell @pdaniell-nv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_KHR_index_type_uint8
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceIndexTypeUint8FeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_INDEX_TYPE_UINT8_SPEC_VERSION, VK_EXT_INDEX_TYPE_UINT8_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_INDEX_TYPE_UINT8_FEATURES_EXT, VK_INDEX_TYPE_UINT8_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-05-02
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jeff Bolz, NVIDIA

### Description

This extension allows `uint8_t` indices to be used with
`vkCmdBindIndexBuffer.`

### Promotion to `VK_KHR_index_type_uint8`

All functionality in this extension is included in
``VK_KHR_index_type_uint8``, with the suffix changed to KHR.
The original enum names are still available as aliases of the KHR
functionality.

### Version History

  * Revision 1, 2019-05-02 (Piers Daniell)
  ** Internal revisions
