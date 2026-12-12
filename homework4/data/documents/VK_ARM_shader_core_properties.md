# VK_ARM_shader_core_properties

## Registry Metadata
- **Extension Name:** VK_ARM_shader_core_properties
- **Extension Number:** 416
- **Type:** device
- **Author / Vendor:** ARM
- **Contact:** Jan-Harald Fredriksen @janharaldfredriksen-arm
- **Platform:** cross-platform
- **Depends On:** VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderCorePropertiesARM
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_ARM_SHADER_CORE_PROPERTIES_SPEC_VERSION, VK_ARM_SHADER_CORE_PROPERTIES_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_CORE_PROPERTIES_ARM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-02-07
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jan-Harald Fredriksen, Arm Ltd.

### Description

This extension provides the ability to determine device-specific performance
properties of Arm GPUs.

It exposes properties for the number of texel, pixel, and fused multiply-add
operations per clock per shader core.
This can be used in combination with the
``VK_ARM_shader_core_builtins`` extension that provides the ability to
query the number of shader cores on the physical device.

### Version History

  * Revision 1, 2023-02-07 (Jan-Harald Fredriksen)
  ** Initial draft.
