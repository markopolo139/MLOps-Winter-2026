# VK_VALVE_fragment_density_map_layered

## Registry Metadata
- **Extension Name:** VK_VALVE_fragment_density_map_layered
- **Extension Number:** 612
- **Type:** device
- **Author / Vendor:** VALVE
- **Contact:** Connor Abbott @cwabbott0
- **Platform:** cross-platform
- **Depends On:** (VK_VERSION_1_4,VK_KHR_extended_flags,VK_KHR_maintenance5)+VK_EXT_fragment_density_map
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkPhysicalDeviceFragmentDensityMapLayeredFeaturesVALVE, VkPhysicalDeviceFragmentDensityMapLayeredPropertiesVALVE, VkPipelineFragmentDensityMapLayeredCreateInfoVALVE
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (8):** VK_VALVE_FRAGMENT_DENSITY_MAP_LAYERED_SPEC_VERSION, VK_VALVE_FRAGMENT_DENSITY_MAP_LAYERED_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_FRAGMENT_DENSITY_MAP_LAYERED_FEATURES_VALVE, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_FRAGMENT_DENSITY_MAP_LAYERED_PROPERTIES_VALVE, VK_STRUCTURE_TYPE_PIPELINE_FRAGMENT_DENSITY_MAP_LAYERED_CREATE_INFO_VALVE, VK_RENDER_PASS_CREATE_PER_LAYER_FRAGMENT_DENSITY_BIT_VALVE, VK_RENDERING_PER_LAYER_FRAGMENT_DENSITY_BIT_VALVE, VK_PIPELINE_CREATE_2_PER_LAYER_FRAGMENT_DENSITY_BIT_VALVE

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-06-06
*Interactions and External Dependencies*::
  - Interacts with Vulkan 1.1.
  - Interacts with Vulkan 1.3.
  - Interacts with Vulkan 1.4.
  - Interacts with ``VK_EXT_fragment_density_map``.
*IP Status*::
    No known IP claims.
*Contributors*::
  - Connor Abbott, VALVE
  - Mike Blumenkrantz, VALVE

### Description

This extension enables the use of layered fragment density maps.

### Version History

  * Revision 1, 2025-06-06 (Mike Blumenkrantz)
  ** Initial version
