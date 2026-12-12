# VK_HUAWEI_hdr_vivid

## Registry Metadata
- **Extension Name:** VK_HUAWEI_hdr_vivid
- **Extension Number:** 591
- **Type:** device
- **Author / Vendor:** HUAWEI
- **Contact:** Zehui Lin @bactlink
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_KHR_swapchain+VK_EXT_hdr_metadata
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkPhysicalDeviceHdrVividFeaturesHUAWEI, VkHdrVividDynamicMetadataHUAWEI
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_HUAWEI_HDR_VIVID_SPEC_VERSION, VK_HUAWEI_HDR_VIVID_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_HDR_VIVID_FEATURES_HUAWEI, VK_STRUCTURE_TYPE_HDR_VIVID_DYNAMIC_METADATA_HUAWEI

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-10-08
*IP Status*::
    No known IP claims.
*Contributors*::
  - Juntao Li, Huawei
  - Pan Gao, Huawei
  - Xiufeng Zhang, Huawei
  - Zehui Lin, Huawei

### Description

This extension allows applications to assign HDR Vivid (T/UWA 005.1-2022)
metadata to swapchains.

HDR Vivid is an HDR standard released by UWA (UHD World Association).
It defines tone mapping from the metadata to better preserve the creator's
intentions and achieve better consistency across devices with different
display capabilities.

### Version History

  * Revision 1, 2024-10-08 (Zehui Lin)
  ** Initial version
