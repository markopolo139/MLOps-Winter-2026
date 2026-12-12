# VK_KHR_present_id2

## Registry Metadata
- **Extension Name:** VK_KHR_present_id2
- **Extension Number:** 480
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Daniel Stone
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_surface_capabilities2+VK_KHR_surface+VK_KHR_swapchain
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (3):** VkSurfaceCapabilitiesPresentId2KHR, VkPresentId2KHR, VkPhysicalDevicePresentId2FeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (6):** VK_KHR_PRESENT_ID_2_SPEC_VERSION, VK_KHR_PRESENT_ID_2_EXTENSION_NAME, VK_SWAPCHAIN_CREATE_PRESENT_ID_2_BIT_KHR, VK_STRUCTURE_TYPE_SURFACE_CAPABILITIES_PRESENT_ID_2_KHR, VK_STRUCTURE_TYPE_PRESENT_ID_2_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PRESENT_ID_2_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-01-06
*IP Status*::
    No known IP claims.
*Contributors*::
  - Hans-Kristian Arntzen, Valve
  - James Jones, NVIDIA
  - Daniel Stone, Collabora
  - Derek Foreman, Collabora
  - _contributors to ``VK_KHR_present_id``_

### Description

This device extension allows an application that uses the
``VK_KHR_swapchain`` extension to provide an identifier for present
operations on a swapchain.
An application can use this to reference specific present operations in
other extensions.

### Issues

None.

### Examples

### Version History

  * Revision 1, 2022-05-10 (Daniel Stone)
  ** Repurposed VK_KHR_present_id to be driven by surface capabilities
