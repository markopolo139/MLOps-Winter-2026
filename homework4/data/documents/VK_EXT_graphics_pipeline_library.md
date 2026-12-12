# VK_EXT_graphics_pipeline_library

## Registry Metadata
- **Extension Name:** VK_EXT_graphics_pipeline_library
- **Extension Number:** 321
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Tobias Hector @tobski
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_KHR_pipeline_library
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (6):** VkPhysicalDeviceGraphicsPipelineLibraryFeaturesEXT, VkPhysicalDeviceGraphicsPipelineLibraryPropertiesEXT, VkGraphicsPipelineLibraryCreateInfoEXT, VkGraphicsPipelineLibraryFlagBitsEXT, VkGraphicsPipelineLibraryFlagsEXT, VkPipelineLayoutCreateFlagBits
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (8):** VK_EXT_GRAPHICS_PIPELINE_LIBRARY_SPEC_VERSION, VK_EXT_GRAPHICS_PIPELINE_LIBRARY_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_GRAPHICS_PIPELINE_LIBRARY_FEATURES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_GRAPHICS_PIPELINE_LIBRARY_PROPERTIES_EXT, VK_STRUCTURE_TYPE_GRAPHICS_PIPELINE_LIBRARY_CREATE_INFO_EXT, VK_PIPELINE_CREATE_RETAIN_LINK_TIME_OPTIMIZATION_INFO_BIT_EXT, VK_PIPELINE_CREATE_LINK_TIME_OPTIMIZATION_BIT_EXT, VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-08-17
*Contributors*::
  - Tobias Hector, AMD
  - Chris Glover, Google
  - Jeff Leger, Qualcomm
  - Jan-Harald Fredriksen, Arm
  - Piers Daniell, NVidia
  - Boris Zanin, Mobica
  - Krzysztof Niski, NVidia
  - Dan Ginsburg, Valve
  - Sebastian Aaltonen, Unity
  - Arseny Kapoulkine, Roblox
  - Calle Lejdfors, Ubisoft
  - Tiago Rodrigues, Ubisoft
  - Francois Duranleau, Gameloft

### Description

This extension allows the separate compilation of four distinct parts of
graphics pipelines, with the intent of allowing faster pipeline loading for
applications reusing the same shaders or state in multiple pipelines.
Each part can be independently compiled into a graphics pipeline library,
with a final link step required to create an executable pipeline that can be
bound to a command buffer.

### Version History

  * Revision 1, 2021-08-17 (Tobias Hector)
  ** Initial draft.
