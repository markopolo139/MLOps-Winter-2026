# VK_EXT_shader_early_and_late_fragment_tests

## Registry Metadata
- **Extension Name:** VK_EXT_shader_early_and_late_fragment_tests
- **Extension Number:** 706
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Pranjal Dubey @prdubey-nv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderEarlyAndLateFragmentTestsFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_SHADER_EARLY_AND_LATE_FRAGMENT_TESTS_SPEC_VERSION, VK_EXT_SHADER_EARLY_AND_LATE_FRAGMENT_TESTS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_EARLY_AND_LATE_FRAGMENT_TESTS_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-12-02
*Interactions and External Dependencies*::
  - This extension requires
    {spirv}/EXT/SPV_EXT_shader_early_and_late_fragment_tests.html[`SPV_EXT_shader_early_and_late_fragment_tests`]
  - This extension provides API support for
    {GLSLregistry}/ext/GLSL_EXT_shader_early_and_late_fragment_tests.txt[`GL_EXT_shader_early_and_late_fragment_tests`]
*Contributors*::
  - Pranjal Dubey, NVIDIA
  - Piers Daniell, NVIDIA
  - Jeff Bolz, NVIDIA
  - Tobias Hector, AMD
  - Spencer Fricke, LunarG, Inc.
  - Matthew Netsch, Qualcomm
  - Jan-Harald Fredriksen, Arm
  - Contributors to the VK_AMD_shader_early_and_late_fragment_tests
    specification

### Description

This extension adds the `EarlyAndLateFragmentTestsEXT` SPIR-V execution
mode.

If a fragment shader writes to storage resources, the depth and stencil
tests normally run after the shader, so those writes always happen.
This execution mode lets the shader also allow the depth and stencil tests
to run before it, so occluded fragments can be discarded without being
shaded.

If a fragment is discarded by these early tests, the shader does not run for
it and its storage writes do not happen.
Applications must not rely on those writes for fragments that are discarded
this way.

This is a multi-vendor version of
``VK_AMD_shader_early_and_late_fragment_tests``, and adds only the
`EarlyAndLateFragmentTestsEXT` execution mode.

### Version History

  * Revision 1, 2026-08-05 (Pranjal Dubey)
  ** Initial draft
