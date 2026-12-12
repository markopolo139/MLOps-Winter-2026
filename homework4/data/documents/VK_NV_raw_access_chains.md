# VK_NV_raw_access_chains

## Registry Metadata
- **Extension Name:** VK_NV_raw_access_chains
- **Extension Number:** 556
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Rodrigo Locatti @rlocatti
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceRawAccessChainsFeaturesNV
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_NV_RAW_ACCESS_CHAINS_SPEC_VERSION, VK_NV_RAW_ACCESS_CHAINS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_RAW_ACCESS_CHAINS_FEATURES_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-12-04
*Interactions and External Dependencies*::
  - This extension requires
    {spirv}/NV/SPV_NV_raw_access_chains.html[`SPV_NV_raw_access_chains`]
*Contributors*::
  - Hans-Kristian Arntzen, Valve
  - Rodrigo Locatti, NVIDIA

### Description

This extension allows the use of the `SPV_NV_raw_access_chains` extension in
SPIR-V shader modules.
This enables SPIR-V producers to efficiently implement interfaces similar to
Direct3D structured buffers and byte address buffers, allowing shaders
compiled from an HLSL source to generate more efficient code.

### New SPIR-V Capabilities

  * RawAccessChainsNV

### Version History

  * Revision 1, 2023-12-04 (Rodrigo Locatti)
  ** Initial revision
