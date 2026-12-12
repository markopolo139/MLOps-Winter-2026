# VK_EXT_descriptor_heap

## Registry Metadata
- **Extension Name:** VK_EXT_descriptor_heap
- **Extension Number:** 136
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Tobias Hector @tobski
- **Platform:** cross-platform
- **Depends On:** ((VK_KHR_extended_flags,VK_KHR_maintenance5)+(VK_KHR_buffer_device_address,VK_VERSION_1_2)),VK_VERSION_1_4
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (33):** VkHostAddressRangeEXT, VkHostAddressRangeConstEXT, VkDeviceAddressRangeEXT, VkTexelBufferDescriptorInfoEXT, VkImageDescriptorInfoEXT, VkResourceDescriptorInfoEXT, VkResourceDescriptorDataEXT, VkBindHeapInfoEXT, VkPushDataInfoEXT, VkDescriptorMappingSourceEXT, VkDescriptorMappingSourceConstantOffsetEXT, VkDescriptorMappingSourcePushIndexEXT, VkDescriptorMappingSourceIndirectIndexEXT, VkDescriptorMappingSourceHeapDataEXT, VkDescriptorMappingSourceIndirectAddressEXT, VkDescriptorMappingSourceShaderRecordIndexEXT, VkDescriptorMappingSourceDataEXT, VkDescriptorMappingSourceIndirectIndexArrayEXT, VkSpirvResourceTypeFlagsEXT, VkSpirvResourceTypeFlagBitsEXT, VkDescriptorSetAndBindingMappingEXT, VkShaderDescriptorSetAndBindingMappingInfoEXT, VkOpaqueCaptureDataCreateInfoEXT, VkPhysicalDeviceDescriptorHeapFeaturesEXT, VkPhysicalDeviceDescriptorHeapPropertiesEXT, VkCommandBufferInheritanceDescriptorHeapInfoEXT, VkSamplerCustomBorderColorIndexCreateInfoEXT, VkIndirectCommandsLayoutPushDataTokenNV, VkSubsampledImageFormatPropertiesEXT, VkTensorARM, VkTensorViewCreateFlagsARM, VkTensorViewCreateInfoARM, VkPhysicalDeviceDescriptorHeapTensorPropertiesARM
- **Introduced Commands (10):** vkWriteSamplerDescriptorsEXT, vkWriteResourceDescriptorsEXT, vkCmdBindSamplerHeapEXT, vkCmdBindResourceHeapEXT, vkCmdPushDataEXT, vkGetImageOpaqueCaptureDataEXT, vkGetPhysicalDeviceDescriptorSizeEXT, vkRegisterCustomBorderColorEXT, vkUnregisterCustomBorderColorEXT, vkGetTensorOpaqueCaptureDataARM
- **Introduced Enums / Constants (33):** VK_EXT_DESCRIPTOR_HEAP_SPEC_VERSION, VK_EXT_DESCRIPTOR_HEAP_EXTENSION_NAME, VK_BUFFER_USAGE_DESCRIPTOR_HEAP_BIT_EXT, VK_BUFFER_USAGE_2_DESCRIPTOR_HEAP_BIT_EXT, VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT, VK_IMAGE_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_EXT, VK_STRUCTURE_TYPE_TEXEL_BUFFER_DESCRIPTOR_INFO_EXT, VK_STRUCTURE_TYPE_IMAGE_DESCRIPTOR_INFO_EXT, VK_STRUCTURE_TYPE_RESOURCE_DESCRIPTOR_INFO_EXT, VK_STRUCTURE_TYPE_BIND_HEAP_INFO_EXT, VK_STRUCTURE_TYPE_PUSH_DATA_INFO_EXT, VK_STRUCTURE_TYPE_DESCRIPTOR_SET_AND_BINDING_MAPPING_EXT, VK_STRUCTURE_TYPE_SHADER_DESCRIPTOR_SET_AND_BINDING_MAPPING_INFO_EXT, VK_ACCESS_2_SAMPLER_HEAP_READ_BIT_EXT, VK_ACCESS_2_RESOURCE_HEAP_READ_BIT_EXT, VK_STRUCTURE_TYPE_OPAQUE_CAPTURE_DATA_CREATE_INFO_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DESCRIPTOR_HEAP_PROPERTIES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DESCRIPTOR_HEAP_FEATURES_EXT, VK_STRUCTURE_TYPE_COMMAND_BUFFER_INHERITANCE_DESCRIPTOR_HEAP_INFO_EXT, VK_STRUCTURE_TYPE_SAMPLER_CUSTOM_BORDER_COLOR_INDEX_CREATE_INFO_EXT, VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_EXT, VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_SEQUENCE_INDEX_EXT, VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_NV, VK_STRUCTURE_TYPE_INDIRECT_COMMANDS_LAYOUT_PUSH_DATA_TOKEN_NV, VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT, VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_SHADER_RECORD_INDEX_EXT, VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_DATA_EXT, VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT, VK_SPIRV_RESOURCE_TYPE_ACCELERATION_STRUCTURE_BIT_EXT, VK_STRUCTURE_TYPE_SUBSAMPLED_IMAGE_FORMAT_PROPERTIES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DESCRIPTOR_HEAP_TENSOR_PROPERTIES_ARM, VK_SPIRV_RESOURCE_TYPE_TENSOR_BIT_ARM, VK_TENSOR_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_ARM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-06-12
*IP Status*::
    No known IP claims.
*Contributors*::
  - Tobias Hector, AMD
  - Jan-Harald Fredriksen, Arm
  - Daniel Story, Nintendo
  - Connor Abbot, Valve
  - Hans-Kristian Arntzen, Valve
  - Matthew Netsch, Qualcomm
  - Jeff Bolz, NVIDIA
  - Alyssa Rosenzweig, Valve
  - Lionel Landerwerlin, Intel
  - Baldur Karlsson, Valve
  - Faith Ekstrand, Collabora
  - Slawomir Grajewski, Intel
  - Mike Blumenkrantz, Valve
  - Yiwei Zhang, Google
  - Stu Smith, AMD
  - Piers Daniell, NVIDIA
  - Jon Leech, Khronos
  - Rodrigo Locatti, NVIDIA
  - Krzysztof Niski, NVIDIA
  - Alan Baker, Google
  - James Fitzpatrick, Imagination
  - Samuel (Sheng-Wen) Huang, Mediatek
  - Hai Nguyen, Google
  - Jeff Leger, Qualcomm
  - Marty Johnson, Khronos
  - Tom Olson, Arm
  - Chris Glover, Google
  - Daniel Koch, NVIDIA
  - Robert Simpson, Qualcomm
  - Dan Ginsburg, Valve
  - Andreas Süßenbach, NVIDIA
  - Anna Maniscalco, Valve
  - Artem Kharytoniuk, LunarG
  - Younggwan Kim, Arm
  - Konstantin Seurer, Valve
  - Catarina Shablia, Collabora
  - Spencer Fricke, LunarG
  - Chris Bieneman, Microsoft
  - Ting Wei, Arm
  - Boris Zanin, AMD
  - Samuel Pitoiset, Valve
  - Erik Hogeman, Arm
  - Jesse Natalie, Microsoft
  - Guang Xu, AMD
  - Embla Flatlandsmo, Arm
*Interactions and External Dependencies*::
  - `VK_KHR_shader_untyped_pointers` must be supported, but it does not
    need to be enabled for applications using only the
    binding interface.

### Description

This extension allows explicit management of descriptors, and the memory
used to store descriptors, conceptualised as descriptor heaps.
Descriptor heap memory can be accessed as any other memory, enabling
management of descriptors on both CPU and the GPU.

This extension was developed based on issues discovered with
`VK_EXT_descriptor_buffer.`
There are more constraints on how it is implemented, to provide more
portable guarantees and more predictable performance characteristics.
For instance, rather than an arbitrary number of sampler or resource
buffers, there is exactly one sampler heap and exactly one resource heap.

This extension also eliminates descriptor sets and pipeline layouts
completely; instead applications can look descriptors up solely by their
offset into a heap.
Shaders still using descriptor set and binding decorations can still be
mapped to heaps through an API that maps set and binding decorations to heap
offsets, either as constants or through push data.
This new mapping API also enables a much more straightforward mapping to
HLSL shaders using the root signature and descriptor table interfaces.

The push constant API has also been replaced with the _push data_ interface,
which aims to provide much more clarity about how data is passed to the
shader, without requiring any mapping information to be provided during
pipeline or shader creation.
Mappings are still available for shaders written for the legacy interface.

There is also a much clearer path for mapping shader constant data, with two
recommended options for mapping constant data through push data; either
directly in push data, or through a device address stored in push data, both
of which can be mapped to shaders with set and binding interfaces.

### Version History

  * Revision 1, 2024-06-12 (Tobias Hector)
  ** Initial revision.
