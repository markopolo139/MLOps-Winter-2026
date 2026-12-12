# VK_KHR_shader_clock

## Registry Metadata
- **Extension Name:** VK_KHR_shader_clock
- **Extension Number:** 182
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Aaron Hagan @ahagan
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderClockFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_SHADER_CLOCK_SPEC_VERSION, VK_KHR_SHADER_CLOCK_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_CLOCK_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-4-25
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLregistry}/ARB/ARB_shader_clock.txt[`GL_ARB_shader_clock`] and
    {GLSLregistry}/ext/GL_EXT_shader_realtime_clock.txt[`GL_EXT_shader_realtime_clock`]
*Contributors*::
  - Aaron Hagan, AMD
  - Daniel Koch, NVIDIA

### Description

This extension advertises the SPIR-V `ShaderClockKHR` capability for
Vulkan, which allows a shader to query a real-time or monotonically
incrementing counter at the subgroup level or across the device level.
The two valid SPIR-V scopes for `OpReadClockKHR` are `Subgroup` and
`Device.`

When using GLSL source-based shading languages, the `clockRealtime*EXT`()
timing functions map to the `OpReadClockKHR` instruction with a scope of
`Device`, and the `clock*ARB`() timing functions map to the
`OpReadClockKHR` instruction with a scope of `Subgroup.`

### New SPIR-V Capabilities

  *  `ShaderClockKHR`

### Version History

  * Revision 1, 2019-4-25 (Aaron Hagan)
  ** Initial revision
