# VK_QCOM_tile_properties

## Registry Metadata
- **Extension Name:** VK_QCOM_tile_properties
- **Extension Number:** 485
- **Type:** device
- **Author / Vendor:** QCOM
- **Contact:** Matthew Netsch @mnetsch
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkPhysicalDeviceTilePropertiesFeaturesQCOM, VkTilePropertiesQCOM, VkRenderingInfoKHR
- **Introduced Commands (2):** vkGetFramebufferTilePropertiesQCOM, vkGetDynamicRenderingTilePropertiesQCOM
- **Introduced Enums / Constants (4):** VK_QCOM_TILE_PROPERTIES_SPEC_VERSION, VK_QCOM_TILE_PROPERTIES_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_TILE_PROPERTIES_FEATURES_QCOM, VK_STRUCTURE_TYPE_TILE_PROPERTIES_QCOM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-07-11
*Interactions and External Dependencies*::
  - This extension interacts with ``VK_EXT_subpass_merge_feedback``
*Contributors*::
  - Jonathan Wicks, Qualcomm Technologies, Inc.
  - Jonathan Tinkham, Qualcomm Technologies, Inc.
  - Arpit Agarwal, Qualcomm Technologies, Inc.
  - Jeff Leger, Qualcomm Technologies, Inc.

### Description

This extension allows an application to query the tile properties.
This extension supports both renderpasses and dynamic rendering.

### Version History

  * Revision 1, 2022-07-11 (Arpit Agarwal)
  ** Initial version
