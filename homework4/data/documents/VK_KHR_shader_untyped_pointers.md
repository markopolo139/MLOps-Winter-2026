# VK_KHR_shader_untyped_pointers

## Registry Metadata
- **Extension Name:** VK_KHR_shader_untyped_pointers
- **Extension Number:** 388
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Alan Baker @alan-baker
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderUntypedPointersFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_SHADER_UNTYPED_POINTERS_SPEC_VERSION, VK_KHR_SHADER_UNTYPED_POINTERS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_UNTYPED_POINTERS_FEATURES_KHR

## Specification Notes

*Last Modified Date*::
    2024-03-26
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - Requires the
    {spirv}/KHR/SPV_KHR_untyped_pointers.html[`SPV_KHR_untyped_pointers`]
    SPIR-V extension.
*Contributors*::
  - Alan Baker, Google
  - Jan-Harald Fredriksen, Arm
  - Tom Olson, Arm
  - Spencer Fricke, LunarG
  - Shahbaz Youssefi, Google
  - Tobias Hector, AMD

This extension adds Vulkan support for the
{spirv}/KHR/SPV_KHR_untyped_pointers.html[`SPV_KHR_untyped_pointers`] SPIR-V
extension.
It provides an alternative to strongly-typed pointers.
Untyped pointers allow shader authors to reinterpret data accessed through
memory and atomic instructions versus the data type declared in the variable
without extra conversion instructions.
Untyped pointers also provide an efficient translation from templated
load/store operations in high-level languages and simplify shaders that
support operations, but not storage, on smaller data types (e.g. 16-bit
floating-point types).

### Version History

  * Revision 1, 2024-03-26 (Alan Baker)
  ** Internal draft version
