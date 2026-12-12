# VK_KHR_uniform_buffer_standard_layout

## Registry Metadata
- **Extension Name:** VK_KHR_uniform_buffer_standard_layout
- **Extension Number:** 254
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Graeme Leese @gnl21
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_2
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceUniformBufferStandardLayoutFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_UNIFORM_BUFFER_STANDARD_LAYOUT_SPEC_VERSION, VK_KHR_UNIFORM_BUFFER_STANDARD_LAYOUT_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_UNIFORM_BUFFER_STANDARD_LAYOUT_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-01-25
*Contributors*::
  - Graeme Leese, Broadcom
  - Jeff Bolz, NVIDIA
  - Tobias Hector, AMD
  - Faith Ekstrand, Intel
  - Neil Henning, AMD

### Description

This extension enables tighter array and structure packing to be used with
uniform buffers.

It modifies the alignment rules for uniform buffers, allowing for tighter
packing of arrays and structures.
This allows, for example, the std430 layout, as defined in
https://registry.khronos.org/OpenGL/specs/gl/GLSLangSpec.4.60.pdf[GLSL] to
be supported in uniform buffers.

### Promotion to Vulkan 1.2

All functionality in this extension is included in core Vulkan 1.2, with the
KHR suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2019-01-25 (Graeme Leese)
  ** Initial draft
