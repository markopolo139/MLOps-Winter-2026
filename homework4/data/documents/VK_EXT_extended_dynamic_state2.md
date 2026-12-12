# VK_EXT_extended_dynamic_state2

## Registry Metadata
- **Extension Name:** VK_EXT_extended_dynamic_state2
- **Extension Number:** 378
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Vikram Kushwaha @vkushwaha-nv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_3
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (1):** VkPhysicalDeviceExtendedDynamicState2FeaturesEXT
- **Introduced Commands (5):** vkCmdSetPatchControlPointsEXT, vkCmdSetRasterizerDiscardEnableEXT, vkCmdSetDepthBiasEnableEXT, vkCmdSetLogicOpEXT, vkCmdSetPrimitiveRestartEnableEXT
- **Introduced Enums / Constants (8):** VK_EXT_EXTENDED_DYNAMIC_STATE_2_SPEC_VERSION, VK_EXT_EXTENDED_DYNAMIC_STATE_2_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTENDED_DYNAMIC_STATE_2_FEATURES_EXT, VK_DYNAMIC_STATE_PATCH_CONTROL_POINTS_EXT, VK_DYNAMIC_STATE_RASTERIZER_DISCARD_ENABLE_EXT, VK_DYNAMIC_STATE_DEPTH_BIAS_ENABLE_EXT, VK_DYNAMIC_STATE_LOGIC_OP_EXT, VK_DYNAMIC_STATE_PRIMITIVE_RESTART_ENABLE_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-04-12
*IP Status*::
    No known IP claims.
*Contributors*::
  - Vikram Kushwaha, NVIDIA
  - Piers Daniell, NVIDIA
  - Jeff Bolz, NVIDIA

### Description

This extension adds some more dynamic state to support applications that
need to reduce the number of pipeline state objects they compile and bind.

### Promotion to Vulkan 1.3

The dynamic state enumerants `VK_DYNAMIC_STATE_DEPTH_BIAS_ENABLE_EXT`,
`VK_DYNAMIC_STATE_PRIMITIVE_RESTART_ENABLE_EXT`, and
`VK_DYNAMIC_STATE_RASTERIZER_DISCARD_ENABLE_EXT`; and the corresponding
commands in this extension are included in core Vulkan 1.3, with the EXT
suffix omitted.
The enumerants and commands for dynamic logic operation and patch control
points are not promoted, nor is the feature structure.
Extension interfaces that were promoted remain available as aliases of the
core functionality.

### Version History

  * Revision 1, 2021-04-12 (Vikram Kushwaha)
  ** Internal revisions
