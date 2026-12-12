# VK_KHR_get_display_properties2

## Registry Metadata
- **Extension Name:** VK_KHR_get_display_properties2
- **Extension Number:** 122
- **Type:** instance
- **Author / Vendor:** KHR
- **Contact:** James Jones @cubanismo
- **Platform:** cross-platform
- **Depends On:** VK_KHR_display
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (5):** VkDisplayProperties2KHR, VkDisplayPlaneProperties2KHR, VkDisplayModeProperties2KHR, VkDisplayPlaneInfo2KHR, VkDisplayPlaneCapabilities2KHR
- **Introduced Commands (4):** vkGetPhysicalDeviceDisplayProperties2KHR, vkGetPhysicalDeviceDisplayPlaneProperties2KHR, vkGetDisplayModeProperties2KHR, vkGetDisplayPlaneCapabilities2KHR
- **Introduced Enums / Constants (7):** VK_KHR_GET_DISPLAY_PROPERTIES_2_SPEC_VERSION, VK_KHR_GET_DISPLAY_PROPERTIES_2_EXTENSION_NAME, VK_STRUCTURE_TYPE_DISPLAY_PROPERTIES_2_KHR, VK_STRUCTURE_TYPE_DISPLAY_PLANE_PROPERTIES_2_KHR, VK_STRUCTURE_TYPE_DISPLAY_MODE_PROPERTIES_2_KHR, VK_STRUCTURE_TYPE_DISPLAY_PLANE_INFO_2_KHR, VK_STRUCTURE_TYPE_DISPLAY_PLANE_CAPABILITIES_2_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-02-21
*IP Status*::
    No known IP claims.
*Contributors*::
  - Ian Elliott, Google
  - James Jones, NVIDIA

### Description

This extension provides new queries for device display properties and
capabilities that can be easily extended by other extensions, without
introducing any further queries.
This extension can be considered the ``VK_KHR_display`` equivalent of
the ``VK_KHR_get_physical_device_properties2`` extension.

### Issues

1) What should this extension be named?

*RESOLVED*: `VK_KHR_get_display_properties2`.
Other alternatives:

  * `VK_KHR_display2`
  * One extension, combined with `VK_KHR_surface_capabilites2`.

2) Should extensible input structs be added for these new functions:

*RESOLVED*:

  * `vkGetPhysicalDeviceDisplayProperties2KHR`: No.
    The only current input is a `VkPhysicalDevice.`
    Other inputs would not make sense.
  * `vkGetPhysicalDeviceDisplayPlaneProperties2KHR`: No.
    The only current input is a `VkPhysicalDevice.`
    Other inputs would not make sense.
  * `vkGetDisplayModeProperties2KHR`: No.
    The only current inputs are a `VkPhysicalDevice` and a
    `VkDisplayModeKHR.`
    Other inputs would not make sense.

3) Should additional display query functions be extended?

*RESOLVED*:

  * `vkGetDisplayPlaneSupportedDisplaysKHR`: No.
    Extensions should instead extend
    `vkGetDisplayPlaneCapabilitiesKHR`().

### Version History

  * Revision 1, 2017-02-21 (James Jones)
  ** Initial draft.
