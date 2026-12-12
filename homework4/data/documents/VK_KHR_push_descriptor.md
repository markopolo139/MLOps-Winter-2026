# VK_KHR_push_descriptor

## Registry Metadata
- **Extension Name:** VK_KHR_push_descriptor
- **Extension Number:** 81
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_4
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDevicePushDescriptorPropertiesKHR
- **Introduced Commands (2):** vkCmdPushDescriptorSetKHR, vkCmdPushDescriptorSetWithTemplateKHR
- **Introduced Enums / Constants (5):** VK_KHR_PUSH_DESCRIPTOR_SPEC_VERSION, VK_KHR_PUSH_DESCRIPTOR_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PUSH_DESCRIPTOR_PROPERTIES_KHR, VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT_KHR, VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_PUSH_DESCRIPTORS_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-09-12
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jeff Bolz, NVIDIA
  - Michael Worcester, Imagination Technologies

### Description

This extension allows descriptors to be written into the command buffer,
while the implementation is responsible for managing their memory.
Push descriptors may enable easier porting from older APIs and in some cases
can be more efficient than writing descriptors into descriptor sets.

### Promotion to Vulkan 1.4

Functionality in this extension is included in core Vulkan 1.4 with the KHR
suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2016-10-15 (Jeff Bolz)
  ** Internal revisions

  * Revision 2, 2017-09-12 (Tobias Hector)
  ** Added interactions with Vulkan 1.1
