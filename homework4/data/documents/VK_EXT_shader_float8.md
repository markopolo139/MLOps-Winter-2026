# VK_EXT_shader_float8

## Registry Metadata
- **Extension Name:** VK_EXT_shader_float8
- **Extension Number:** 568
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Kevin Petit @kpet
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderFloat8FeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_EXT_SHADER_FLOAT8_SPEC_VERSION, VK_EXT_SHADER_FLOAT8_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_FLOAT8_FEATURES_EXT, VK_COMPONENT_TYPE_FLOAT8_E4M3_EXT, VK_COMPONENT_TYPE_FLOAT8_E5M2_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-04-16
*IP Status*::
    No known IP claims.
*Contributors*::
  - Kévin Petit, Arm Ltd.
  - Stu Smith, AMD
  - Jeff Bolz, NVIDIA
  - Craig Graham, Samsung

### Description

This extension enables support for 8-bit floating-point data types as
defined in SPV_EXT_float8.

### New SPIR-V Capabilities

  * Float8EXT
  * Float8CooperativeMatrixEXT

### Issues

1) Resolve interactions with the changes VK_KHR_shader_float16 makes to
rules for denorm flushing (always allowed by default for all FP formats).
How to describe the requirement to preserve subnormals?
+
*RESOLVED*: Subnormals are always preserved when converting FP8 values to
IEEE 754 binary 16.
In all other cases, subnormals may be flushed to zero.
+

### Version History

  * Revision 1, 2025-04-16 (Kévin Petit)
  ** Initial draft
