# VK_EXT_attachment_feedback_loop_dynamic_state

## Registry Metadata
- **Extension Name:** VK_EXT_attachment_feedback_loop_dynamic_state
- **Extension Number:** 525
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Mike Blumenkrantz @zmike
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_EXT_attachment_feedback_loop_layout
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceAttachmentFeedbackLoopDynamicStateFeaturesEXT
- **Introduced Commands (1):** vkCmdSetAttachmentFeedbackLoopEnableEXT
- **Introduced Enums / Constants (4):** VK_EXT_ATTACHMENT_FEEDBACK_LOOP_DYNAMIC_STATE_SPEC_VERSION, VK_EXT_ATTACHMENT_FEEDBACK_LOOP_DYNAMIC_STATE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_ATTACHMENT_FEEDBACK_LOOP_DYNAMIC_STATE_FEATURES_EXT, VK_DYNAMIC_STATE_ATTACHMENT_FEEDBACK_LOOP_ENABLE_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-04-28
*IP Status*::
    No known IP claims.
*Contributors*::
  - Mike Blumenkrantz, Valve
  - Daniel Story, Nintendo
  - Stu Smith, AMD
  - Samuel Pitoiset, Valve
  - Ricardo Garcia, Igalia

### Description

This extension adds support for setting attachment feedback loops
dynamically on command buffers.

### Version History

  * Revision 1, 2023-04-28 (Mike Blumenkrantz)
  ** Initial revision
