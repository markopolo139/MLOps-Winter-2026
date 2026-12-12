# VK_KHR_shader_constant_data

## Registry Metadata
- **Extension Name:** VK_KHR_shader_constant_data
- **Extension Number:** 232
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Tobias Hector @tobski
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderConstantDataFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_SHADER_CONSTANT_DATA_SPEC_VERSION, VK_KHR_SHADER_CONSTANT_DATA_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_CONSTANT_DATA_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-03-18
*IP Status*::
    No known IP claims.
*Contributors*::
  - Tobias Hector, AMD
  - Piers Daniell, Nvidia
  - Craig Graham, Samsung
  - Vikram Tarikere, IMG

### Description

This extension allows the use of the
{spirv}/KHR/SPV_KHR_constant_data.html[`SPV_KHR_constant_data`] extension in
SPIR-V shader modules, which enables the specification and specialization of
arrays of constant data.

### New SPIR-V Capabilities

  * ConstantDataKHR

### Version History

  * Revision 1, 2024-10-30 (Tobias Hector)
  ** Initial revision
