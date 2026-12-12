# VK_KHR_shader_subgroup_extended_types

## Registry Metadata
- **Extension Name:** VK_KHR_shader_subgroup_extended_types
- **Extension Number:** 176
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Neil Henning @sheredom
- **Platform:** cross-platform
- **Depends On:** VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_2
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderSubgroupExtendedTypesFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_SHADER_SUBGROUP_EXTENDED_TYPES_SPEC_VERSION, VK_KHR_SHADER_SUBGROUP_EXTENDED_TYPES_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_SUBGROUP_EXTENDED_TYPES_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-01-08
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/ext/GLSL_EXT_shader_subgroup_extended_types.txt[`GLSL_EXT_shader_subgroup_extended_types`]
*Contributors*::
  - Jeff Bolz, NVIDIA
  - Jan-Harald Fredriksen, Arm
  - Neil Henning, AMD
  - Daniel Koch, NVIDIA
  - Jeff Leger, Qualcomm
  - Graeme Leese, Broadcom
  - David Neto, Google
  - Daniel Rakos, AMD

### Description

This extension enables the Non Uniform Group Operations in SPIR-V to support
8-bit integer, 16-bit integer, 64-bit integer, 16-bit floating-point, and
vectors of these types.

### Promotion to Vulkan 1.2

All functionality in this extension is included in core Vulkan 1.2, with the
KHR suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2019-01-08 (Neil Henning)
  ** Initial draft
