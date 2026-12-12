# VK_AMD_anti_lag

## Registry Metadata
- **Extension Name:** VK_AMD_anti_lag
- **Extension Number:** 477
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Stu Smith
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (5):** VkPhysicalDeviceAntiLagFeaturesAMD, VkAntiLagDataAMD, VkAntiLagPresentationInfoAMD, VkAntiLagModeAMD, VkAntiLagStageAMD
- **Introduced Commands (1):** vkAntiLagUpdateAMD
- **Introduced Enums / Constants (5):** VK_AMD_ANTI_LAG_SPEC_VERSION, VK_AMD_ANTI_LAG_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_ANTI_LAG_FEATURES_AMD, VK_STRUCTURE_TYPE_ANTI_LAG_DATA_AMD, VK_STRUCTURE_TYPE_ANTI_LAG_PRESENTATION_INFO_AMD

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-06-06
*IP Status*::
    No known IP claims.
*Contributors*::
  - Tobias Hector, AMD
  - Stuart Smith, AMD
  - Arkadiusz Sarwa, AMD

### Description

This extension automatically paces the CPU to make sure it does not get too
far ahead of the GPU, reducing the latency between inputs received and
updates on the screen.
Additionally, Anti-Lag+ offers applications the ability to inform the driver
when input processing begins, in order to align the timing of display
updates, enabling even lower latency between receiving input and displaying
on the screen.

### Version History

  * Revision 1, 2024-06-06 (Arkadiusz Sarw)
  ** Initial version
