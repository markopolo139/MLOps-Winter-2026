# VK_AMD_gpa_interface

## Registry Metadata
- **Extension Name:** VK_AMD_gpa_interface
- **Extension Number:** 134
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Stu Smith @stu-s
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (17):** VkGpaSqShaderStageFlagBitsAMD, VkGpaSqShaderStageFlagsAMD, VkGpaPerfBlockAMD, VkGpaPerfBlockPropertiesAMD, VkGpaPerfBlockPropertiesFlagsAMD, VkPhysicalDeviceGpaFeaturesAMD, VkPhysicalDeviceGpaPropertiesAMD, VkPhysicalDeviceGpaPropertiesFlagsAMD, VkPhysicalDeviceGpaProperties2AMD, VkGpaSampleTypeAMD, VkGpaPerfCounterAMD, VkGpaSampleBeginInfoAMD, VkGpaDeviceClockModeAMD, VkGpaDeviceClockModeInfoAMD, VkGpaDeviceGetClockInfoAMD, VkGpaSessionAMD, VkGpaSessionCreateInfoAMD
- **Introduced Commands (12):** vkCreateGpaSessionAMD, vkDestroyGpaSessionAMD, vkSetGpaDeviceClockModeAMD, vkGetGpaDeviceClockInfoAMD, vkCmdBeginGpaSessionAMD, vkCmdEndGpaSessionAMD, vkCmdBeginGpaSampleAMD, vkCmdEndGpaSampleAMD, vkGetGpaSessionStatusAMD, vkGetGpaSessionResultsAMD, vkResetGpaSessionAMD, vkCmdCopyGpaSessionResultsAMD
- **Introduced Enums / Constants (10):** VK_AMD_GPA_INTERFACE_SPEC_VERSION, VK_AMD_GPA_INTERFACE_EXTENSION_NAME, VK_OBJECT_TYPE_GPA_SESSION_AMD, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_GPA_FEATURES_AMD, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_GPA_PROPERTIES_AMD, VK_STRUCTURE_TYPE_GPA_SAMPLE_BEGIN_INFO_AMD, VK_STRUCTURE_TYPE_GPA_SESSION_CREATE_INFO_AMD, VK_STRUCTURE_TYPE_GPA_DEVICE_CLOCK_MODE_INFO_AMD, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_GPA_PROPERTIES_2_AMD, VK_STRUCTURE_TYPE_GPA_DEVICE_GET_CLOCK_INFO_AMD

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-05-01
*IP Status*::
    No known IP claims.
*Contributors*::
  - Stu Smith, AMD
  - Tobias Hector, AMD
  - Noah Fredriks, AMD
  - Peter Lohrmann, AMD
  - Maciej Dziuban, AMD

### Description

This extension adds GPU Performance API (GPA) interface support for
accessing GPU global performance counters, streaming performance monitors
(SPM), and thread traces (SQTT), on AMD Radeon™ GPUs.

### Version History

  * Revision 1, 2026-05-01 (Stu Smith)
  ** Initial revision
