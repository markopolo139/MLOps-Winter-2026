# VK_KHR_shader_fma

## Registry Metadata
- **Extension Name:** VK_KHR_shader_fma
- **Extension Number:** 580
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Graeme Leese @gnl21
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderFmaFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_SHADER_FMA_SPEC_VERSION, VK_KHR_SHADER_FMA_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_FMA_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-06-10
*Contributors*::
  - Graeme Leese, Broadcom

### Description

This extension allows applications to use the SPV_KHR_fma extension to
obtain correctly-rounded results for fused-multiply add (fma) operations.

Fused-multiply add is a building block of many high-precision numerical
functions.
It provides better accuracy than separate operations, because of the removal
of the intermediate rounding step, and often costs less than the pair of
separate operations.

Vulkan currently exposes an fma primitive that can give the reduced cost,
but it is not guaranteed to be a fused operation, so the accuracy cannot be
relied on.
For applications which require the high accuracy, therefore, the operation
must be emulated or the algorithm changed so as not to require fma.
This is often vastly more costly, even though fma is supported in much of
the underlying hardware.

### Version History

  * Revision 1, 2025-06-10 (Graeme Leese)
  ** Initial draft
