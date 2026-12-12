# VK_EXT_descriptor_buffer

## Registry Metadata
- **Extension Name:** VK_EXT_descriptor_buffer
- **Extension Number:** 317
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Tobias Hector @tobski
- **Platform:** cross-platform
- **Depends On:** ((((VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_KHR_buffer_device_address+VK_EXT_descriptor_indexing),VK_VERSION_1_2)+VK_KHR_synchronization2),VK_VERSION_1_3
- **Promoted To:** None
- **Deprecated By:** VK_EXT_descriptor_heap
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (14):** VkPhysicalDeviceDescriptorBufferPropertiesEXT, VkPhysicalDeviceDescriptorBufferFeaturesEXT, VkDescriptorAddressInfoEXT, VkDescriptorBufferBindingInfoEXT, VkDescriptorBufferBindingPushDescriptorBufferHandleEXT, VkDescriptorDataEXT, VkDescriptorGetInfoEXT, VkBufferCaptureDescriptorDataInfoEXT, VkImageCaptureDescriptorDataInfoEXT, VkImageViewCaptureDescriptorDataInfoEXT, VkSamplerCaptureDescriptorDataInfoEXT, VkOpaqueCaptureDescriptorDataCreateInfoEXT, VkAccelerationStructureCaptureDescriptorDataInfoEXT, VkPhysicalDeviceDescriptorBufferDensityMapPropertiesEXT
- **Introduced Commands (11):** vkGetDescriptorSetLayoutSizeEXT, vkGetDescriptorSetLayoutBindingOffsetEXT, vkGetDescriptorEXT, vkCmdBindDescriptorBuffersEXT, vkCmdSetDescriptorBufferOffsetsEXT, vkCmdBindDescriptorBufferEmbeddedSamplersEXT, vkGetBufferOpaqueCaptureDescriptorDataEXT, vkGetImageOpaqueCaptureDescriptorDataEXT, vkGetImageViewOpaqueCaptureDescriptorDataEXT, vkGetSamplerOpaqueCaptureDescriptorDataEXT, vkGetAccelerationStructureOpaqueCaptureDescriptorDataEXT
- **Introduced Enums / Constants (27):** VK_EXT_DESCRIPTOR_BUFFER_SPEC_VERSION, VK_EXT_DESCRIPTOR_BUFFER_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DESCRIPTOR_BUFFER_PROPERTIES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DESCRIPTOR_BUFFER_DENSITY_MAP_PROPERTIES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DESCRIPTOR_BUFFER_FEATURES_EXT, VK_STRUCTURE_TYPE_DESCRIPTOR_ADDRESS_INFO_EXT, VK_STRUCTURE_TYPE_DESCRIPTOR_GET_INFO_EXT, VK_STRUCTURE_TYPE_BUFFER_CAPTURE_DESCRIPTOR_DATA_INFO_EXT, VK_STRUCTURE_TYPE_IMAGE_CAPTURE_DESCRIPTOR_DATA_INFO_EXT, VK_STRUCTURE_TYPE_IMAGE_VIEW_CAPTURE_DESCRIPTOR_DATA_INFO_EXT, VK_STRUCTURE_TYPE_SAMPLER_CAPTURE_DESCRIPTOR_DATA_INFO_EXT, VK_STRUCTURE_TYPE_OPAQUE_CAPTURE_DESCRIPTOR_DATA_CREATE_INFO_EXT, VK_STRUCTURE_TYPE_DESCRIPTOR_BUFFER_BINDING_INFO_EXT, VK_STRUCTURE_TYPE_DESCRIPTOR_BUFFER_BINDING_PUSH_DESCRIPTOR_BUFFER_HANDLE_EXT, VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT, VK_DESCRIPTOR_SET_LAYOUT_CREATE_EMBEDDED_IMMUTABLE_SAMPLERS_BIT_EXT, VK_BUFFER_USAGE_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT, VK_BUFFER_USAGE_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT, VK_BUFFER_USAGE_PUSH_DESCRIPTORS_DESCRIPTOR_BUFFER_BIT_EXT, VK_BUFFER_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT, VK_IMAGE_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT, VK_IMAGE_VIEW_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT, VK_SAMPLER_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT, VK_ACCELERATION_STRUCTURE_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT, VK_ACCESS_2_DESCRIPTOR_BUFFER_READ_BIT_EXT, VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT, VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_CAPTURE_DESCRIPTOR_DATA_INFO_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-06-07
*IP Status*::
    No known IP claims.
*Contributors*::
  - Tobias Hector, AMD
  - Stu Smith, AMD
  - Maciej Jesionowski, AMD
  - Boris Zanin, AMD
  - Hans-Kristian Arntzen, Valve
  - Connor Abbott, Valve
  - Baldur Karlsson, Valve
  - Mike Blumenkrantz, Valve
  - Graeme Leese, Broadcom
  - Jan-Harald Fredriksen, Arm
  - Rodrigo Locatti, NVIDIA
  - Jeff Bolz, NVIDIA
  - Piers Daniell, NVIDIA
  - Jeff Leger, QUALCOMM
  - Lionel Landwerlin, Intel
  - Slawomir Grajewski, Intel

### Description

This extension introduces new commands to put shader-accessible descriptors
directly in memory, making the management of descriptor data more explicit.

### Deprecation by `VK_EXT_descriptor_heap`

Functionality in this extension is deprecated by the
`VK_EXT_descriptor_heap` extension.
See <<legacy-descriptor-sets, Descriptor Management: Replaced by Descriptor
Heaps>>.

### Version History

  * Revision 1, 2021-06-07 (Stu Smith)
  ** Initial revision
