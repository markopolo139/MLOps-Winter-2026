# VK_EXT_subpass_merge_feedback

## Registry Metadata
- **Extension Name:** VK_EXT_subpass_merge_feedback
- **Extension Number:** 459
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Ting Wei @catweiting
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (7):** VkPhysicalDeviceSubpassMergeFeedbackFeaturesEXT, VkRenderPassCreationControlEXT, VkRenderPassCreationFeedbackInfoEXT, VkRenderPassCreationFeedbackCreateInfoEXT, VkRenderPassSubpassFeedbackInfoEXT, VkRenderPassSubpassFeedbackCreateInfoEXT, VkSubpassMergeStatusEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (6):** VK_EXT_SUBPASS_MERGE_FEEDBACK_SPEC_VERSION, VK_EXT_SUBPASS_MERGE_FEEDBACK_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SUBPASS_MERGE_FEEDBACK_FEATURES_EXT, VK_STRUCTURE_TYPE_RENDER_PASS_CREATION_CONTROL_EXT, VK_STRUCTURE_TYPE_RENDER_PASS_CREATION_FEEDBACK_CREATE_INFO_EXT, VK_STRUCTURE_TYPE_RENDER_PASS_SUBPASS_FEEDBACK_CREATE_INFO_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-05-24
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jan-Harald Fredriksen, Arm
  - Jorg Wagner, Arm
  - Ting Wei, Arm

### Description

This extension adds a mechanism to provide feedback to an application about
whether the subpasses specified on render pass creation are merged by the
implementation.
Additionally, it provides a control to enable or disable subpass merging in
the render pass.

### Version History

  * Revision 1, 2022-03-10
  ** Initial draft.
  * Revision 2, 2022-05-24
  ** Fix structextends and constness issues.
