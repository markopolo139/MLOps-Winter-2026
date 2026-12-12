# VK_KHR_shader_terminate_invocation

## Registry Metadata
- **Extension Name:** VK_KHR_shader_terminate_invocation
- **Extension Number:** 216
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Jesse Hall @critsec
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_3
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderTerminateInvocationFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_SHADER_TERMINATE_INVOCATION_SPEC_VERSION, VK_KHR_SHADER_TERMINATE_INVOCATION_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_TERMINATE_INVOCATION_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2020-08-11
*IP Status*::
    No known IP claims.
*Contributors*::
  - Alan Baker, Google
  - Jeff Bolz, NVIDIA
  - Jesse Hall, Google
  - Ralph Potter, Samsung
  - Tom Olson, Arm

### Description

This extension adds Vulkan support for the
{spirv}/KHR/SPV_KHR_terminate_invocation.html[`SPV_KHR_terminate_invocation`]
SPIR-V extension.
That SPIR-V extension provides a new instruction,
`OpTerminateInvocation`, which causes a shader invocation to immediately
terminate and sets the coverage of shaded samples to `0`; only previously
executed instructions will have observable effects.
The `OpTerminateInvocation` instruction, along with the
`OpDemoteToHelperInvocation` instruction from the
``VK_EXT_shader_demote_to_helper_invocation`` extension, together
replace the `OpKill` instruction, which could behave like either of these
instructions.
`OpTerminateInvocation` provides the behavior required by the GLSL
`discard` statement, and should be used when available by GLSL compilers
and applications that need the GLSL `discard` behavior.

### Promotion to Vulkan 1.3

Vulkan APIs in this extension are included in core Vulkan 1.3, with the KHR
suffix omitted.
External interactions defined by this extension, such as SPIR-V token names,
retain their original names.
The original Vulkan API names are still available as aliases of the core
functionality.

### Version History

  * Revision 1, 2020-08-11 (Jesse Hall)
