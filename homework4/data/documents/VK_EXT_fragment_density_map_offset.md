# VK_EXT_fragment_density_map_offset

## Registry Metadata
- **Extension Name:** VK_EXT_fragment_density_map_offset
- **Extension Number:** 620
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Connor Abbott @cwabbott0
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_EXT_fragment_density_map+(VK_KHR_create_renderpass2,VK_VERSION_1_2)+(VK_VERSION_1_3,VK_KHR_dynamic_rendering)
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (4):** VkRenderingEndInfoEXT, VkPhysicalDeviceFragmentDensityMapOffsetFeaturesEXT, VkPhysicalDeviceFragmentDensityMapOffsetPropertiesEXT, VkRenderPassFragmentDensityMapOffsetEndInfoEXT
- **Introduced Commands (1):** vkCmdEndRendering2EXT
- **Introduced Enums / Constants (7):** VK_EXT_FRAGMENT_DENSITY_MAP_OFFSET_SPEC_VERSION, VK_EXT_FRAGMENT_DENSITY_MAP_OFFSET_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_FRAGMENT_DENSITY_MAP_OFFSET_FEATURES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_FRAGMENT_DENSITY_MAP_OFFSET_PROPERTIES_EXT, VK_STRUCTURE_TYPE_RENDER_PASS_FRAGMENT_DENSITY_MAP_OFFSET_END_INFO_EXT, VK_STRUCTURE_TYPE_RENDERING_END_INFO_EXT, VK_IMAGE_CREATE_FRAGMENT_DENSITY_MAP_OFFSET_BIT_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-02-14
*Contributors*::
  - Connor Abbott, Valve Corporation
  - Matthew Netsch, Qualcomm Technologies, Inc.
  - Jonathan Wicks, Qualcomm Technologies, Inc.
  - Jonathan Tinkham, Qualcomm Technologies, Inc.
  - Jeff Leger, Qualcomm Technologies, Inc.
  - Manan Katwala, Qualcomm Technologies, Inc.
  - Mike Blumenkrantz, Valve Corporation

### Description

This extension allows an application to specify offsets to a fragment
density map attachment, changing the framebuffer location where density
values are applied to without having to regenerate the fragment density map.

### Version History

  * Revision 1, 2025-02-14 (Connor Abbott)
  ** Initial version
