# VK_KHR_device_address_commands

## Registry Metadata
- **Extension Name:** VK_KHR_device_address_commands
- **Extension Number:** 319
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Tobias Hector @tobski
- **Platform:** cross-platform
- **Depends On:** ((((VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_KHR_buffer_device_address),VK_VERSION_1_2)+VK_KHR_synchronization2+VK_EXT_extended_dynamic_state),VK_VERSION_1_3
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (20):** VkDeviceAddressRangeKHR, VkStridedDeviceAddressRangeKHR, VkDeviceMemoryCopyKHR, VkCopyDeviceMemoryInfoKHR, VkDeviceMemoryImageCopyKHR, VkCopyDeviceMemoryImageInfoKHR, VkMemoryRangeBarriersInfoKHR, VkMemoryRangeBarrierKHR, VkPhysicalDeviceDeviceAddressCommandsFeaturesKHR, VkAddressCommandFlagBitsKHR, VkAddressCommandFlagsKHR, VkBindIndexBuffer3InfoKHR, VkBindVertexBuffer3InfoKHR, VkDrawIndirect2InfoKHR, VkDrawIndirectCount2InfoKHR, VkDispatchIndirect2InfoKHR, VkConditionalRenderingBeginInfo2EXT, VkBindTransformFeedbackBuffer2InfoEXT, VkMemoryMarkerInfoAMD, VkAccelerationStructureCreateInfo2KHR
- **Introduced Commands (22):** vkCmdBindIndexBuffer3KHR, vkCmdBindVertexBuffers3KHR, vkCmdDrawIndirect2KHR, vkCmdDrawIndexedIndirect2KHR, vkCmdDispatchIndirect2KHR, vkCmdCopyMemoryKHR, vkCmdCopyMemoryToImageKHR, vkCmdCopyImageToMemoryKHR, vkCmdUpdateMemoryKHR, vkCmdFillMemoryKHR, vkCmdCopyQueryPoolResultsToMemoryKHR, vkCmdDrawIndirectCount2KHR, vkCmdDrawIndexedIndirectCount2KHR, vkCmdBeginConditionalRendering2EXT, vkCmdBindTransformFeedbackBuffers2EXT, vkCmdBeginTransformFeedback2EXT, vkCmdEndTransformFeedback2EXT, vkCmdDrawIndirectByteCount2EXT, vkCmdDrawMeshTasksIndirect2EXT, vkCmdDrawMeshTasksIndirectCount2EXT, vkCmdWriteMarkerToMemoryAMD, vkCreateAccelerationStructure2KHR
- **Introduced Enums / Constants (20):** VK_KHR_DEVICE_ADDRESS_COMMANDS_SPEC_VERSION, VK_KHR_DEVICE_ADDRESS_COMMANDS_EXTENSION_NAME, VK_STRUCTURE_TYPE_DEVICE_MEMORY_COPY_KHR, VK_STRUCTURE_TYPE_COPY_DEVICE_MEMORY_INFO_KHR, VK_STRUCTURE_TYPE_DEVICE_MEMORY_IMAGE_COPY_KHR, VK_STRUCTURE_TYPE_COPY_DEVICE_MEMORY_IMAGE_INFO_KHR, VK_STRUCTURE_TYPE_MEMORY_RANGE_BARRIERS_INFO_KHR, VK_STRUCTURE_TYPE_MEMORY_RANGE_BARRIER_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DEVICE_ADDRESS_COMMANDS_FEATURES_KHR, VK_STRUCTURE_TYPE_BIND_INDEX_BUFFER_3_INFO_KHR, VK_STRUCTURE_TYPE_BIND_VERTEX_BUFFER_3_INFO_KHR, VK_STRUCTURE_TYPE_DRAW_INDIRECT_2_INFO_KHR, VK_STRUCTURE_TYPE_DRAW_INDIRECT_COUNT_2_INFO_KHR, VK_STRUCTURE_TYPE_DISPATCH_INDIRECT_2_INFO_KHR, VK_STRUCTURE_TYPE_CONDITIONAL_RENDERING_BEGIN_INFO_2_EXT, VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR, VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR, VK_STRUCTURE_TYPE_BIND_TRANSFORM_FEEDBACK_BUFFER_2_INFO_EXT, VK_STRUCTURE_TYPE_MEMORY_MARKER_INFO_AMD, VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_CREATE_INFO_2_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-03-10
*Contributors*::
  - Tobias Hector, AMD
  - Matthew Netsch, Qualcomm Technologies, Inc
  - Jan-Harald Fredriksen, Arm
  - Mike Blumenkrantz, Valve
  - Allan MacKinnon, Google
  - Daniel Koch, NVIDIA
  - Autumn Ashton, Valve
  - Piers Daniell, NVIDIA
  - Stuart Smith, AMD
  - Caterina Shablia, Collabora
  - Piotr Byszewski, Cognizant
  - James Fitzpatrick, Imagination
  - Daniel Story, Nintendo
  - Baldur Karlsson, Valve
  - Jon Leech, Khronos
  - Samuel Pitoiset, Valve
  - Lionel Landwerlin, Intel
  - Hans-Kristian Arntzen, Valve
  - Žiga Markuš, LunarG
  - Spencer Fricke, Lunarg
  - Per Inge Mathisen, Arm
  - Vikram Kushwaha, NVIDIA
  - Ralph Potter, Samsung
  - Marijn Suijten, Traverse Research
  - Ricard Garcia, Igalia
  - Mengyang Liu, AMD
  - Artem Kharytoniuk, LunarG
  - Marty Johnson, Khronos
  - Alyssa Rosenzweig, Valve

### Description

This extension enables applications to use device addresses in place of
buffer objects for most functionality.

### Version History

  * Revision 1, 2026-03-10 (Tobias Hector)
  ** Initial revision
