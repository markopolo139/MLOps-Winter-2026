# VK_KHR_shader_bfloat16

## Registry Metadata
- **Extension Name:** VK_KHR_shader_bfloat16
- **Extension Number:** 142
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
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderBfloat16FeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_KHR_SHADER_BFLOAT16_SPEC_VERSION, VK_KHR_SHADER_BFLOAT16_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_BFLOAT16_FEATURES_KHR, VK_COMPONENT_TYPE_BFLOAT16_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-04-09
*IP Status*::
    No known IP claims.
*Contributors*::
  - Tobias Hector, AMD
  - Stu Smith, AMD
  - Jeff Bolz, Nvidia
  - Kévin Petit, Arm
  - David Neto, Google
  - Graeme Leese, Broadcom
  - Ruihao Zhang, Qualcomm
  - Mark Sheppard, Imagination
  - Ben Ashbaugh, Intel
  - Dmitry Sidorov, Intel
  - Victor Mustya, Intel

### Description

This extension enables support for bfloat16 ("`brain float`") operations in
shaders as defined in `SPV_KHR_bfloat16`.

### New SPIR-V Capabilities

  * BFloat16TypeKHR
  * BFloat16DotProductKHR
  * BFloat16CooperativeMatrixKHR

### Version History

  * Revision 1, 2024-04-09 (Stu Smith)
  ** Initial draft
