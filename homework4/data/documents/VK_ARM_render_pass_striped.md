# VK_ARM_render_pass_striped

## Registry Metadata
- **Extension Name:** VK_ARM_render_pass_striped
- **Extension Number:** 425
- **Type:** device
- **Author / Vendor:** ARM
- **Contact:** Jan-Harald Fredriksen @janharaldfredriksen-arm
- **Platform:** cross-platform
- **Depends On:** ((VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_KHR_synchronization2),VK_VERSION_1_3
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (5):** VkPhysicalDeviceRenderPassStripedFeaturesARM, VkPhysicalDeviceRenderPassStripedPropertiesARM, VkRenderPassStripeBeginInfoARM, VkRenderPassStripeInfoARM, VkRenderPassStripeSubmitInfoARM
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (7):** VK_ARM_RENDER_PASS_STRIPED_SPEC_VERSION, VK_ARM_RENDER_PASS_STRIPED_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_RENDER_PASS_STRIPED_FEATURES_ARM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_RENDER_PASS_STRIPED_PROPERTIES_ARM, VK_STRUCTURE_TYPE_RENDER_PASS_STRIPE_BEGIN_INFO_ARM, VK_STRUCTURE_TYPE_RENDER_PASS_STRIPE_INFO_ARM, VK_STRUCTURE_TYPE_RENDER_PASS_STRIPE_SUBMIT_INFO_ARM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-11-21
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jan-Harald Fredriksen, Arm
  - Lisa Wu, Arm
  - Torbjorn Nilsson, Arm
  - Ying-Chieh Chen, Mediatek
  - Jim Chiu, Mediatek

### Description

This extension adds the ability to split a render pass instance into
stripes, and to get a notification when rendering has completed for each
stripe.

### Examples

None.

### Version History

  * Revision 1, 2023-11-21
  ** Initial revision
