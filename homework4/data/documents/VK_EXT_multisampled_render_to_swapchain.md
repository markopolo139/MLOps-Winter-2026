# VK_EXT_multisampled_render_to_swapchain

## Registry Metadata
- **Extension Name:** VK_EXT_multisampled_render_to_swapchain
- **Extension Number:** 617
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Shahbaz Youssefi @syoussefi
- **Platform:** cross-platform
- **Depends On:** VK_KHR_swapchain+VK_EXT_multisampled_render_to_single_sampled
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (2):** VkPhysicalDeviceMultisampledRenderToSwapchainFeaturesEXT, VkSwapchainFlagsSurfaceCapabilitiesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_EXT_MULTISAMPLED_RENDER_TO_SWAPCHAIN_SPEC_VERSION, VK_EXT_MULTISAMPLED_RENDER_TO_SWAPCHAIN_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MULTISAMPLED_RENDER_TO_SWAPCHAIN_FEATURES_EXT, VK_STRUCTURE_TYPE_SWAPCHAIN_FLAGS_SURFACE_CAPABILITIES_EXT, VK_SWAPCHAIN_CREATE_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_BIT_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-05-20
*IP Status*::
    No known IP claims.
*Contributors*::
  - Shahbaz Youssefi, Google
  - Mike Blumenkrantz, Valve
  - James Jones, NVIDIA

### Description

This extension adds the equivalent of
`VK_IMAGE_CREATE_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_BIT_EXT` to
swapchain create flags such that the functionality of the
``VK_EXT_multisampled_render_to_single_sampled`` extension can be used
with its images.

### Version History

  * Revision 1, 2025-05-20 (Shahbaz Youssefi)
