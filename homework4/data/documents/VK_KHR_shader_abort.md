# VK_KHR_shader_abort

## Registry Metadata
- **Extension Name:** VK_KHR_shader_abort
- **Extension Number:** 234
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Tobias Hector @tobski
- **Platform:** cross-platform
- **Depends On:** VK_KHR_device_fault+VK_KHR_shader_constant_data
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (3):** VkPhysicalDeviceShaderAbortFeaturesKHR, VkDeviceFaultShaderAbortMessageInfoKHR, VkPhysicalDeviceShaderAbortPropertiesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_KHR_SHADER_ABORT_SPEC_VERSION, VK_KHR_SHADER_ABORT_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_ABORT_FEATURES_KHR, VK_STRUCTURE_TYPE_DEVICE_FAULT_SHADER_ABORT_MESSAGE_INFO_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_ABORT_PROPERTIES_KHR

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
  - Erik Hogeman, ARM
  - Ralph Potter, Samsung
  - Vikram Tarikere, IMG

### Description

This extension enables the use of the `OpAbortKHR` instruction in
shaders.

### Version History

  * Revision 1, 2024-08-22 (Tobias Hector)
  ** Initial revision
