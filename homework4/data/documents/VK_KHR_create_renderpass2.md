# VK_KHR_create_renderpass2

## Registry Metadata
- **Extension Name:** VK_KHR_create_renderpass2
- **Extension Number:** 110
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Tobias Hector @tobias
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_multiview+VK_KHR_maintenance2),VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_2
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (7):** VkRenderPassCreateInfo2KHR, VkAttachmentDescription2KHR, VkAttachmentReference2KHR, VkSubpassDescription2KHR, VkSubpassDependency2KHR, VkSubpassBeginInfoKHR, VkSubpassEndInfoKHR
- **Introduced Commands (4):** vkCreateRenderPass2KHR, vkCmdBeginRenderPass2KHR, vkCmdNextSubpass2KHR, vkCmdEndRenderPass2KHR
- **Introduced Enums / Constants (9):** VK_KHR_CREATE_RENDERPASS_2_SPEC_VERSION, VK_KHR_CREATE_RENDERPASS_2_EXTENSION_NAME, VK_STRUCTURE_TYPE_ATTACHMENT_DESCRIPTION_2_KHR, VK_STRUCTURE_TYPE_ATTACHMENT_REFERENCE_2_KHR, VK_STRUCTURE_TYPE_SUBPASS_DESCRIPTION_2_KHR, VK_STRUCTURE_TYPE_SUBPASS_DEPENDENCY_2_KHR, VK_STRUCTURE_TYPE_RENDER_PASS_CREATE_INFO_2_KHR, VK_STRUCTURE_TYPE_SUBPASS_BEGIN_INFO_KHR, VK_STRUCTURE_TYPE_SUBPASS_END_INFO_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-02-07
*Contributors*::
  - Tobias Hector
  - Jeff Bolz

### Description

This extension provides a new command to create render passes in a way that
can be easily extended by other extensions through the substructures of
render pass creation.
The Vulkan 1.0 render pass creation sub-structures do not include
ptext:sType/ptext:pNext members.
Additionally, the render pass begin/next/end commands have been augmented
with new extensible structures for passing additional subpass information.

The `VkRenderPassMultiviewCreateInfo` and
`VkInputAttachmentAspectReference` structures that extended the original
`VkRenderPassCreateInfo` are not accepted into the new creation
functions, and instead their parameters are folded into this extension as
follows:

  * Elements of `VkRenderPassMultiviewCreateInfo`::`pViewMasks` are
    now specified in `VkSubpassDescription2KHR`::`viewMask.`
  * Elements of `VkRenderPassMultiviewCreateInfo`::`pViewOffsets`
    are now specified in `VkSubpassDependency2KHR`::`viewOffset.`
  * `VkRenderPassMultiviewCreateInfo`::`correlationMaskCount` and
    `VkRenderPassMultiviewCreateInfo`::`pCorrelationMasks` are
    directly specified in `VkRenderPassCreateInfo2KHR.`
  * `VkInputAttachmentAspectReference`::`aspectMask` is now
    specified in the relevant input attachment reference in
    `VkAttachmentReference2KHR`::`aspectMask`

The details of these mappings are explained fully in the new structures.

### Promotion to Vulkan 1.2

All functionality in this extension is included in core Vulkan 1.2, with the
KHR suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2018-02-07 (Tobias Hector)
  ** Internal revisions
