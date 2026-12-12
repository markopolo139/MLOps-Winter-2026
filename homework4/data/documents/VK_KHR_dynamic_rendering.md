# VK_KHR_dynamic_rendering

## Registry Metadata
- **Extension Name:** VK_KHR_dynamic_rendering
- **Extension Number:** 45
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Tobias Hector @tobski
- **Platform:** cross-platform
- **Depends On:** ((VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_KHR_depth_stencil_resolve),VK_VERSION_1_2
- **Promoted To:** VK_VERSION_1_3
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (7):** VkRenderingInfoKHR, VkRenderingAttachmentInfoKHR, VkPipelineRenderingCreateInfoKHR, VkPhysicalDeviceDynamicRenderingFeaturesKHR, VkCommandBufferInheritanceRenderingInfoKHR, VkRenderingFlagsKHR, VkRenderingFlagBitsKHR
- **Introduced Commands (2):** vkCmdBeginRenderingKHR, vkCmdEndRenderingKHR
- **Introduced Enums / Constants (11):** VK_KHR_DYNAMIC_RENDERING_SPEC_VERSION, VK_KHR_DYNAMIC_RENDERING_EXTENSION_NAME, VK_STRUCTURE_TYPE_RENDERING_INFO_KHR, VK_STRUCTURE_TYPE_RENDERING_ATTACHMENT_INFO_KHR, VK_STRUCTURE_TYPE_PIPELINE_RENDERING_CREATE_INFO_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DYNAMIC_RENDERING_FEATURES_KHR, VK_STRUCTURE_TYPE_COMMAND_BUFFER_INHERITANCE_RENDERING_INFO_KHR, VK_ATTACHMENT_STORE_OP_NONE_KHR, VK_RENDERING_CONTENTS_SECONDARY_COMMAND_BUFFERS_BIT_KHR, VK_RENDERING_SUSPENDING_BIT_KHR, VK_RENDERING_RESUMING_BIT_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-10-06
*Contributors*::
  - Tobias Hector, AMD
  - Arseny Kapoulkine, Roblox
  - François Duranleau, Gameloft
  - Stuart Smith, AMD
  - Hai Nguyen, Google
  - Jean-François Roy, Google
  - Jeff Leger, Qualcomm
  - Jan-Harald Fredriksen, Arm
  - Piers Daniell, Nvidia
  - James Fitzpatrick, Imagination
  - Piotr Byszewski, Mobica
  - Jesse Hall, Google
  - Mike Blumenkrantz, Valve

### Description

This extension allows applications to create single-pass render pass
instances without needing to create render pass objects or framebuffers.
Dynamic render passes can also span across multiple primary command buffers,
rather than relying on secondary command buffers.

This extension also incorporates `VK_ATTACHMENT_STORE_OP_NONE_KHR` from
``VK_QCOM_render_pass_store_ops``, enabling applications to avoid
unnecessary synchronization when an attachment is not written during a
render pass.

### Promotion to Vulkan 1.3

Vulkan APIs in this extension are included in core Vulkan 1.3, with the KHR
suffix omitted.
External interactions defined by this extension, such as SPIR-V token names,
retain their original names.
The original Vulkan API names are still available as aliases of the core
functionality.

### Version History

  * Revision 1, 2021-10-06 (Tobias Hector)
  ** Initial revision
