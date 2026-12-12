# VK_EXT_ray_tracing_invocation_reorder

## Registry Metadata
- **Extension Name:** VK_EXT_ray_tracing_invocation_reorder
- **Extension Number:** 582
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Eric Werness @ewerness-nv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_ray_tracing_pipeline
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (3):** VkRayTracingInvocationReorderModeEXT, VkPhysicalDeviceRayTracingInvocationReorderPropertiesEXT, VkPhysicalDeviceRayTracingInvocationReorderFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_RAY_TRACING_INVOCATION_REORDER_SPEC_VERSION, VK_EXT_RAY_TRACING_INVOCATION_REORDER_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_RAY_TRACING_INVOCATION_REORDER_FEATURES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_RAY_TRACING_INVOCATION_REORDER_PROPERTIES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-04-02
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/ext/GLSL_EXT_shader_invocation_reorder.txt[`GL_EXT_shader_invocation_reorder`]
*Contributors*::
  - Eric Werness, NVIDIA
  - Ashwin Lele, NVIDIA
  - Daniel Koch, NVIDIA
  - Vikram Kushwaha, NVIDIA
  - Piers Daniell, NVIDIA
  - Stu Smith, AMD
  - Aaron Hagan, AMD
  - Tyler Nowicki, AMD
  - Sebastian Neubauer, AMD
  - Radoslaw Drabinski, Intel
  - Sven Woop, Intel
  - Aleksandra Krstic, QUALCOMM
  - Andrew Garrard, Imagination Technologies
  - Mathieu Robart, Arm Limited
  - Tom Olson, Khronos
  - Ralph Potter, Samsung Electronics
  - Antonio Caggiano, LunarG

### Description

The ray tracing pipeline API provides some ability to reorder for locality,
but it is useful to have more control over how the reordering happens and
what information is included in the reordering.
The shader API provides a hit object to contain result information from the
hit which can be used as part of the explicit sorting plus options that
contain an integer for hint bits to use to add more coherency.

### Version History

  * Revision 2, 2026-04-02 (Vikram Kushwaha)
  ** Add `hitKind` overload for `hitObjectRecordFromQueryEXT` in
     `GL_EXT_shader_invocation_reorder`, and fix for
     https://github.com/KhronosGroup/SPIRV-Registry/issues/373
  * Revision 1, 2025-11-12 (Eric Werness)
  ** Internal development - forked from NV
