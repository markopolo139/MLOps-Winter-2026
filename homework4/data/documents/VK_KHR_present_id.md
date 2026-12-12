# VK_KHR_present_id

## Registry Metadata
- **Extension Name:** VK_KHR_present_id
- **Extension Number:** 295
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Keith Packard @keithp
- **Platform:** cross-platform
- **Depends On:** VK_KHR_swapchain+(VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (2):** VkPresentIdKHR, VkPhysicalDevicePresentIdFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_KHR_PRESENT_ID_SPEC_VERSION, VK_KHR_PRESENT_ID_EXTENSION_NAME, VK_STRUCTURE_TYPE_PRESENT_ID_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PRESENT_ID_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-05-15
*IP Status*::
    No known IP claims.
*Contributors*::
  - Keith Packard, Valve
  - Ian Elliott, Google
  - Alon Or-bach, Samsung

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

  * Revision 1, 2019-05-15 (Keith Packard)
  ** Initial version
