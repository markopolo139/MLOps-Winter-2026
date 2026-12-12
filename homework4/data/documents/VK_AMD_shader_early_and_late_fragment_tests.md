# VK_AMD_shader_early_and_late_fragment_tests

## Registry Metadata
- **Extension Name:** VK_AMD_shader_early_and_late_fragment_tests
- **Extension Number:** 322
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Tobias Hector @tobski
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderEarlyAndLateFragmentTestsFeaturesAMD
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_AMD_SHADER_EARLY_AND_LATE_FRAGMENT_TESTS_SPEC_VERSION, VK_AMD_SHADER_EARLY_AND_LATE_FRAGMENT_TESTS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_EARLY_AND_LATE_FRAGMENT_TESTS_FEATURES_AMD

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-09-14
*Interactions and External Dependencies*::
  - This extension interacts with ``VK_EXT_shader_stencil_export``
*Contributors*::
  - Tobias Hector, AMD

### Description

This extension adds support for the
{spirv}/AMD/SPV_AMD_shader_early_and_late_fragment_tests.html[`SPV_AMD_shader_early_and_late_fragment_tests`]
extension, allowing shaders to explicitly opt in to allowing both early
_and_ late fragment tests with the `EarlyAndLateFragmentTestsAMD`
execution mode.

If the ``VK_EXT_shader_stencil_export`` extension is supported,
additional execution modes allowing early depth tests similar to
`DepthUnchanged`, `DepthLess`, and `DepthGreater` are provided.

### Version History

  * Revision 1, 2021-09-14 (Tobias Hector)
  ** Initial draft
