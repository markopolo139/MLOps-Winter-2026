# VK_KHR_maintenance3

## Registry Metadata
- **Extension Name:** VK_KHR_maintenance3
- **Extension Number:** 169
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_1
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (2):** VkPhysicalDeviceMaintenance3PropertiesKHR, VkDescriptorSetLayoutSupportKHR
- **Introduced Commands (1):** vkGetDescriptorSetLayoutSupportKHR
- **Introduced Enums / Constants (6):** VK_KHR_MAINTENANCE_3_SPEC_VERSION, VK_KHR_MAINTENANCE_3_EXTENSION_NAME, VK_KHR_MAINTENANCE3_SPEC_VERSION, VK_KHR_MAINTENANCE3_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MAINTENANCE_3_PROPERTIES_KHR, VK_STRUCTURE_TYPE_DESCRIPTOR_SET_LAYOUT_SUPPORT_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-09-05
*Contributors*::
  - Jeff Bolz, NVIDIA

### Description

`VK_KHR_maintenance3` adds a collection of minor features that were
intentionally left out or overlooked from the original Vulkan 1.0 release.

The new features are as follows:

  * A limit on the maximum number of descriptors that are supported in a
    single descriptor set layout.
    Some implementations have a limit on the total size of descriptors in a
    set, which cannot be expressed in terms of the limits in Vulkan 1.0.
  * A limit on the maximum size of a single memory allocation.
    Some platforms have kernel interfaces that limit the maximum size of an
    allocation.

### Promotion to Vulkan 1.1

All functionality in this extension is included in core Vulkan 1.1, with the
KHR suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2017-08-22
