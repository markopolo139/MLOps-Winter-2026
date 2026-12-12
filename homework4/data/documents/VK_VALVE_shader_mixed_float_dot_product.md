# VK_VALVE_shader_mixed_float_dot_product

## Registry Metadata
- **Extension Name:** VK_VALVE_shader_mixed_float_dot_product
- **Extension Number:** 674
- **Type:** device
- **Author / Vendor:** VALVE
- **Contact:** Georg Lehmann @DadSchoorse
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+(VK_KHR_shader_float16_int8,VK_VERSION_1_2)
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderMixedFloatDotProductFeaturesVALVE
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_VALVE_SHADER_MIXED_FLOAT_DOT_PRODUCT_SPEC_VERSION, VK_VALVE_SHADER_MIXED_FLOAT_DOT_PRODUCT_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_MIXED_FLOAT_DOT_PRODUCT_FEATURES_VALVE

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-02-04
*IP Status*::
    No known IP claims.
*Contributors*::
  - Georg Lehmann, Valve
  - Mike Blumenkrantz, Valve

### Description

This extension enables support for mixed precision dot product accumulate
operations in shaders as defined in `SPV_VALVE_mixed_float_dot_product`.

### New SPIR-V Capabilities

  * DotProductFloat16AccFloat32VALVE
  * DotProductFloat16AccFloat16VALVE
  * DotProductBFloat16AccVALVE
  * DotProductFloat8AccFloat32VALVE

### Version History

  * Revision 1, 2026-02-04 (Georg Lehmann)
  ** Initial specification
