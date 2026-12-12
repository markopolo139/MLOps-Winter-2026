# VK_GOOGLE_hdr_smpte_st_209450_metadata

## Registry Metadata
- **Extension Name:** VK_GOOGLE_hdr_smpte_st_209450_metadata
- **Extension Number:** 719
- **Type:** device
- **Author / Vendor:** GOOGLE
- **Contact:** Christopher Cameron @ccameron
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_KHR_get_surface_capabilities2+VK_KHR_swapchain+VK_EXT_hdr_metadata
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (4):** VkPhysicalDeviceHdrSmpteSt209450FeaturesGOOGLE, VkHdrSmpteSt209450PowerPreferenceGOOGLE, VkHdrSmpteSt209450GOOGLE, VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_GOOGLE_HDR_SMPTE_ST_209450_METADATA_SPEC_VERSION, VK_GOOGLE_HDR_SMPTE_ST_209450_METADATA_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_HDR_SMPTE_ST_209450_FEATURES_GOOGLE, VK_STRUCTURE_TYPE_HDR_SMPTE_ST_209450_GOOGLE, VK_STRUCTURE_TYPE_SURFACE_CAPABILITIES_HDR_SMPTE_ST_209450_GOOGLE

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-10-08
*IP Status*::
    No known IP claims.
*Contributors*::
  - Alec Mouri, Google
  - Christopher Cameron, Google
  - John Reck, Google

### Description

This extension provides a mechanism for an application to attach SMPTE ST
2094-50 dynamic metadata to a swapchain via the
`VkHdrSmpteSt209450GOOGLE` structure.

The SMPTE ST 2094-50 standard defines dynamic metadata for use in high
dynamic range (HDR) image sequences.
This metadata provides information for tone mapping of image content to
displays characterized by their HDR headroom.

### Version History

  * Revision 1, 2026-10-08 (Christopher Cameron)
  ** Initial version
