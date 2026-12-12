# VK_KHR_calibrated_timestamps

## Registry Metadata
- **Extension Name:** VK_KHR_calibrated_timestamps
- **Extension Number:** 544
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Daniel Rakos @aqnuep
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (2):** VkTimeDomainKHR, VkCalibratedTimestampInfoKHR
- **Introduced Commands (2):** vkGetPhysicalDeviceCalibrateableTimeDomainsKHR, vkGetCalibratedTimestampsKHR
- **Introduced Enums / Constants (3):** VK_KHR_CALIBRATED_TIMESTAMPS_SPEC_VERSION, VK_KHR_CALIBRATED_TIMESTAMPS_EXTENSION_NAME, VK_STRUCTURE_TYPE_CALIBRATED_TIMESTAMP_INFO_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-07-12
*IP Status*::
    No known IP claims.
*Contributors*::
  - Matthaeus G. Chajdas, AMD
  - Alan Harrison, AMD
  - Derrick Owens, AMD
  - Daniel Rakos, RasterGrid
  - Faith Ekstrand, Intel
  - Keith Packard, Valve

### Description

This extension provides an interface to query calibrated timestamps obtained
quasi simultaneously from two time domains.

### Version History

  * Revision 1, 2023-07-12 (Daniel Rakos)
  ** Initial draft.
