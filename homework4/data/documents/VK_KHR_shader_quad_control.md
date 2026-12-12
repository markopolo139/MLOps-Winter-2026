# VK_KHR_shader_quad_control

## Registry Metadata
- **Extension Name:** VK_KHR_shader_quad_control
- **Extension Number:** 236
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Tobias Hector @tobski
- **Platform:** cross-platform
- **Depends On:** ((VK_VERSION_1_1+VK_KHR_vulkan_memory_model),VK_VERSION_1_2)+VK_KHR_shader_maximal_reconvergence
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderQuadControlFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_SHADER_QUAD_CONTROL_SPEC_VERSION, VK_KHR_SHADER_QUAD_CONTROL_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_QUAD_CONTROL_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-11-01
*IP Status*::
    No known IP claims.
*Contributors*::
  - Tobias Hector, AMD
  - Bill Licea-Kane, Qualcomm
  - Graeme Leese, Broadcom
  - Jan-Harald Fredriksen, Arm
  - Nicolai Hähnle, AMD
  - Jeff Bolz, NVidia
  - Alan Baker, Google
  - Hans-Kristian Arntzen, Valve

### Description

This extension adds new quad any/all operations, requires that derivatives
are well-defined in quad-uniform control flow, and adds the ability to
require helper invocations participate in group operations.

### New SPIR-V Capabilities

  * QuadControlKHR

### Version History

  * Revision 1, 2023-11-01 (Tobias Hector)
  ** Initial draft
