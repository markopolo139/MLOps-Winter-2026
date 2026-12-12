# VK_NV_device_diagnostics_config

## Registry Metadata
- **Extension Name:** VK_NV_device_diagnostics_config
- **Extension Number:** 301
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Kedarnath Thangudu @kthangudu
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (4):** VkPhysicalDeviceDiagnosticsConfigFeaturesNV, VkDeviceDiagnosticsConfigCreateInfoNV, VkDeviceDiagnosticsConfigFlagsNV, VkDeviceDiagnosticsConfigFlagBitsNV
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_NV_DEVICE_DIAGNOSTICS_CONFIG_SPEC_VERSION, VK_NV_DEVICE_DIAGNOSTICS_CONFIG_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DIAGNOSTICS_CONFIG_FEATURES_NV, VK_STRUCTURE_TYPE_DEVICE_DIAGNOSTICS_CONFIG_CREATE_INFO_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-04-06
*Contributors*::
  - Kedarnath Thangudu, NVIDIA
  - Thomas Klein, NVIDIA

### Description

Applications using Nvidia Nsight^(TM)^ Aftermath SDK for Vulkan to integrate
device crash dumps into their error reporting mechanisms, may use this
extension to configure options related to device crash dump creation.

Version 2 of this extension adds
`VK_DEVICE_DIAGNOSTICS_CONFIG_ENABLE_SHADER_ERROR_REPORTING_BIT_NV`
which when set enables enhanced reporting of shader execution errors.

### Version History

  * Revision 1, 2019-11-21 (Kedarnath Thangudu)
  ** Internal revisions
  * Revision 2, 2022-04-06 (Kedarnath Thangudu)
  ** Added a config bit
     `VK_DEVICE_DIAGNOSTICS_CONFIG_ENABLE_SHADER_ERROR_REPORTING_BIT_NV`
