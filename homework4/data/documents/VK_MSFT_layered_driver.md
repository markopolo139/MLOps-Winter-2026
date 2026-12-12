# VK_MSFT_layered_driver

## Registry Metadata
- **Extension Name:** VK_MSFT_layered_driver
- **Extension Number:** 531
- **Type:** device
- **Author / Vendor:** MSFT
- **Contact:** Jesse Natalie @jenatali
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkLayeredDriverUnderlyingApiMSFT, VkPhysicalDeviceLayeredDriverPropertiesMSFT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_MSFT_LAYERED_DRIVER_SPEC_VERSION, VK_MSFT_LAYERED_DRIVER_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_LAYERED_DRIVER_PROPERTIES_MSFT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-06-21
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jesse Natalie, Microsoft

### Description

This extension adds new physical device properties to allow applications and
the Vulkan ICD loader to understand when a physical device is implemented as
a layered driver on top of another underlying API.

### Examples

None.

### Version History

  * Revision 1, 2023-06-21 (Jesse Natalie)
  ** Initial revision
