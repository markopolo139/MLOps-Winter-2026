# VK_EXT_conditional_rendering

## Registry Metadata
- **Extension Name:** VK_EXT_conditional_rendering
- **Extension Number:** 82
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Vikram Kushwaha @vkushwaha
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (5):** VkConditionalRenderingFlagsEXT, VkConditionalRenderingFlagBitsEXT, VkConditionalRenderingBeginInfoEXT, VkPhysicalDeviceConditionalRenderingFeaturesEXT, VkCommandBufferInheritanceConditionalRenderingInfoEXT
- **Introduced Commands (2):** vkCmdBeginConditionalRenderingEXT, vkCmdEndConditionalRenderingEXT
- **Introduced Enums / Constants (8):** VK_EXT_CONDITIONAL_RENDERING_SPEC_VERSION, VK_EXT_CONDITIONAL_RENDERING_EXTENSION_NAME, VK_STRUCTURE_TYPE_COMMAND_BUFFER_INHERITANCE_CONDITIONAL_RENDERING_INFO_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_CONDITIONAL_RENDERING_FEATURES_EXT, VK_STRUCTURE_TYPE_CONDITIONAL_RENDERING_BEGIN_INFO_EXT, VK_ACCESS_CONDITIONAL_RENDERING_READ_BIT_EXT, VK_BUFFER_USAGE_CONDITIONAL_RENDERING_BIT_EXT, VK_PIPELINE_STAGE_CONDITIONAL_RENDERING_BIT_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-05-21
*IP Status*::
    No known IP claims.
*Contributors*::
  - Vikram Kushwaha, NVIDIA
  - Daniel Rakos, AMD
  - Jesse Hall, Google
  - Jeff Bolz, NVIDIA
  - Piers Daniell, NVIDIA
  - Stuart Smith, Imagination Technologies

### Description

This extension allows the execution of one or more rendering commands to be
conditional on a value in buffer memory.
This may help an application reduce the latency by conditionally discarding
rendering commands without application intervention.
The conditional rendering commands are limited to draws, compute dispatches
and clearing attachments within a conditional rendering block.

### Issues

1) Should conditional rendering affect copy and blit commands?

*RESOLVED*: Conditional rendering should not affect copies and blits.

2) Should secondary command buffers be allowed to execute while conditional
rendering is active in the primary command buffer?

*RESOLVED*: The rendering commands in secondary command buffer will be
affected by an active conditional rendering in primary command buffer if the
`conditionalRenderingEnable` is set to `VK_TRUE.`
Conditional rendering must not be active in the primary command buffer if
`conditionalRenderingEnable` is `VK_FALSE.`

### Examples

None.

### Version History

  * Revision 1, 2018-04-19 (Vikram Kushwaha)
  ** First Version

  * Revision 2, 2018-05-21 (Vikram Kushwaha)
  ** Add new pipeline stage, access flags and limit conditional rendering to
     a subpass or entire render pass.
