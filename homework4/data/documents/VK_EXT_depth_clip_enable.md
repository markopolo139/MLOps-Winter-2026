# VK_EXT_depth_clip_enable

## Registry Metadata
- **Extension Name:** VK_EXT_depth_clip_enable
- **Extension Number:** 103
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Piers Daniell @pdaniell-nv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (3):** VkPhysicalDeviceDepthClipEnableFeaturesEXT, VkPipelineRasterizationDepthClipStateCreateInfoEXT, VkPipelineRasterizationDepthClipStateCreateFlagsEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_DEPTH_CLIP_ENABLE_SPEC_VERSION, VK_EXT_DEPTH_CLIP_ENABLE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DEPTH_CLIP_ENABLE_FEATURES_EXT, VK_STRUCTURE_TYPE_PIPELINE_RASTERIZATION_DEPTH_CLIP_STATE_CREATE_INFO_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-12-20
*Contributors*::
  - Daniel Rakos, AMD
  - Henri Verbeet, CodeWeavers
  - Jeff Bolz, NVIDIA
  - Philip Rebohle, DXVK
  - Tobias Hector, AMD

### Description

This extension allows the depth clipping operation, that is normally
implicitly controlled by
`VkPipelineRasterizationStateCreateInfo`::`depthClampEnable`, to
instead be controlled explicitly by
`VkPipelineRasterizationDepthClipStateCreateInfoEXT`::`depthClipEnable.`

This is useful for translating DX content which assumes depth clamping is
always enabled, but depth clip can be controlled by the DepthClipEnable
rasterization state (D3D12_RASTERIZER_DESC).

### Version History

  * Revision 1, 2018-12-20 (Piers Daniell)
  ** Internal revisions
