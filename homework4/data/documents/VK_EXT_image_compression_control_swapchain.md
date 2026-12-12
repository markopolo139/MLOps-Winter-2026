# VK_EXT_image_compression_control_swapchain

## Registry Metadata
- **Extension Name:** VK_EXT_image_compression_control_swapchain
- **Extension Number:** 438
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Jan-Harald Fredriksen @janharaldfredriksen-arm
- **Platform:** cross-platform
- **Depends On:** VK_EXT_image_compression_control+VK_KHR_swapchain
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceImageCompressionControlSwapchainFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_IMAGE_COMPRESSION_CONTROL_SWAPCHAIN_SPEC_VERSION, VK_EXT_IMAGE_COMPRESSION_CONTROL_SWAPCHAIN_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_IMAGE_COMPRESSION_CONTROL_SWAPCHAIN_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-05-02
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jan-Harald Fredriksen, Arm
  - Graeme Leese, Broadcom
  - Andrew Garrard, Imagination
  - Lisa Wu, Arm
  - Peter Kohaut, Arm
  - Ian Elliott, Google

### Description

This extension enables fixed-rate image compression and adds the ability to
control when this kind of compression can be applied to swapchain images.

### Version History

  * Revision 1, 2022-05-02 (Jan-Harald Fredriksen)
  ** Initial draft
