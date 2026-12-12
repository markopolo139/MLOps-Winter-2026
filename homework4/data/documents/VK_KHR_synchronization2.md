# VK_KHR_synchronization2

## Registry Metadata
- **Extension Name:** VK_KHR_synchronization2
- **Extension Number:** 315
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Tobias Hector @tobski
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_3
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (15):** VkFlags64, VkPipelineStageFlags2KHR, VkPipelineStageFlagBits2KHR, VkAccessFlags2KHR, VkAccessFlagBits2KHR, VkMemoryBarrier2KHR, VkBufferMemoryBarrier2KHR, VkImageMemoryBarrier2KHR, VkDependencyInfoKHR, VkSubmitInfo2KHR, VkSemaphoreSubmitInfoKHR, VkCommandBufferSubmitInfoKHR, VkSubmitFlagBitsKHR, VkSubmitFlagsKHR, VkPhysicalDeviceSynchronization2FeaturesKHR
- **Introduced Commands (6):** vkCmdSetEvent2KHR, vkCmdResetEvent2KHR, vkCmdWaitEvents2KHR, vkCmdPipelineBarrier2KHR, vkCmdWriteTimestamp2KHR, vkQueueSubmit2KHR
- **Introduced Enums / Constants (94):** VK_KHR_SYNCHRONIZATION_2_SPEC_VERSION, VK_KHR_SYNCHRONIZATION_2_EXTENSION_NAME, VK_STRUCTURE_TYPE_MEMORY_BARRIER_2_KHR, VK_STRUCTURE_TYPE_BUFFER_MEMORY_BARRIER_2_KHR, VK_STRUCTURE_TYPE_IMAGE_MEMORY_BARRIER_2_KHR, VK_STRUCTURE_TYPE_DEPENDENCY_INFO_KHR, VK_STRUCTURE_TYPE_SUBMIT_INFO_2_KHR, VK_STRUCTURE_TYPE_SEMAPHORE_SUBMIT_INFO_KHR, VK_STRUCTURE_TYPE_COMMAND_BUFFER_SUBMIT_INFO_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SYNCHRONIZATION_2_FEATURES_KHR, VK_EVENT_CREATE_DEVICE_ONLY_BIT_KHR, VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR, VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL_KHR, VK_PIPELINE_STAGE_NONE_KHR, VK_ACCESS_NONE_KHR, VK_ACCESS_2_NONE_KHR, VK_ACCESS_2_INDIRECT_COMMAND_READ_BIT_KHR, VK_ACCESS_2_INDEX_READ_BIT_KHR, VK_ACCESS_2_VERTEX_ATTRIBUTE_READ_BIT_KHR, VK_ACCESS_2_UNIFORM_READ_BIT_KHR, VK_ACCESS_2_INPUT_ATTACHMENT_READ_BIT_KHR, VK_ACCESS_2_SHADER_READ_BIT_KHR, VK_ACCESS_2_SHADER_WRITE_BIT_KHR, VK_ACCESS_2_COLOR_ATTACHMENT_READ_BIT_KHR, VK_ACCESS_2_COLOR_ATTACHMENT_WRITE_BIT_KHR, VK_ACCESS_2_DEPTH_STENCIL_ATTACHMENT_READ_BIT_KHR, VK_ACCESS_2_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT_KHR, VK_ACCESS_2_TRANSFER_READ_BIT_KHR, VK_ACCESS_2_TRANSFER_WRITE_BIT_KHR, VK_ACCESS_2_HOST_READ_BIT_KHR, VK_ACCESS_2_HOST_WRITE_BIT_KHR, VK_ACCESS_2_MEMORY_READ_BIT_KHR, VK_ACCESS_2_MEMORY_WRITE_BIT_KHR, VK_ACCESS_2_SHADER_SAMPLED_READ_BIT_KHR, VK_ACCESS_2_SHADER_STORAGE_READ_BIT_KHR, VK_ACCESS_2_SHADER_STORAGE_WRITE_BIT_KHR, VK_PIPELINE_STAGE_2_NONE_KHR, VK_PIPELINE_STAGE_2_TOP_OF_PIPE_BIT_KHR, VK_PIPELINE_STAGE_2_DRAW_INDIRECT_BIT_KHR, VK_PIPELINE_STAGE_2_VERTEX_INPUT_BIT_KHR, VK_PIPELINE_STAGE_2_VERTEX_SHADER_BIT_KHR, VK_PIPELINE_STAGE_2_TESSELLATION_CONTROL_SHADER_BIT_KHR, VK_PIPELINE_STAGE_2_TESSELLATION_EVALUATION_SHADER_BIT_KHR, VK_PIPELINE_STAGE_2_GEOMETRY_SHADER_BIT_KHR, VK_PIPELINE_STAGE_2_FRAGMENT_SHADER_BIT_KHR, VK_PIPELINE_STAGE_2_EARLY_FRAGMENT_TESTS_BIT_KHR, VK_PIPELINE_STAGE_2_LATE_FRAGMENT_TESTS_BIT_KHR, VK_PIPELINE_STAGE_2_COLOR_ATTACHMENT_OUTPUT_BIT_KHR, VK_PIPELINE_STAGE_2_COMPUTE_SHADER_BIT_KHR, VK_PIPELINE_STAGE_2_ALL_TRANSFER_BIT_KHR, VK_PIPELINE_STAGE_2_TRANSFER_BIT_KHR, VK_PIPELINE_STAGE_2_BOTTOM_OF_PIPE_BIT_KHR, VK_PIPELINE_STAGE_2_HOST_BIT_KHR, VK_PIPELINE_STAGE_2_ALL_GRAPHICS_BIT_KHR, VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT_KHR, VK_PIPELINE_STAGE_2_COPY_BIT_KHR, VK_PIPELINE_STAGE_2_RESOLVE_BIT_KHR, VK_PIPELINE_STAGE_2_BLIT_BIT_KHR, VK_PIPELINE_STAGE_2_CLEAR_BIT_KHR, VK_PIPELINE_STAGE_2_INDEX_INPUT_BIT_KHR, VK_PIPELINE_STAGE_2_VERTEX_ATTRIBUTE_INPUT_BIT_KHR, VK_PIPELINE_STAGE_2_PRE_RASTERIZATION_SHADERS_BIT_KHR, VK_SUBMIT_PROTECTED_BIT_KHR, VK_PIPELINE_STAGE_2_TRANSFORM_FEEDBACK_BIT_EXT, VK_ACCESS_2_TRANSFORM_FEEDBACK_WRITE_BIT_EXT, VK_ACCESS_2_TRANSFORM_FEEDBACK_COUNTER_READ_BIT_EXT, VK_ACCESS_2_TRANSFORM_FEEDBACK_COUNTER_WRITE_BIT_EXT, VK_PIPELINE_STAGE_2_CONDITIONAL_RENDERING_BIT_EXT, VK_ACCESS_2_CONDITIONAL_RENDERING_READ_BIT_EXT, VK_PIPELINE_STAGE_2_COMMAND_PREPROCESS_BIT_NV, VK_ACCESS_2_COMMAND_PREPROCESS_READ_BIT_NV, VK_ACCESS_2_COMMAND_PREPROCESS_WRITE_BIT_NV, VK_PIPELINE_STAGE_2_COMMAND_PREPROCESS_BIT_EXT, VK_ACCESS_2_COMMAND_PREPROCESS_READ_BIT_EXT, VK_ACCESS_2_COMMAND_PREPROCESS_WRITE_BIT_EXT, VK_PIPELINE_STAGE_2_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR, VK_ACCESS_2_FRAGMENT_SHADING_RATE_ATTACHMENT_READ_BIT_KHR, VK_PIPELINE_STAGE_2_SHADING_RATE_IMAGE_BIT_NV, VK_ACCESS_2_SHADING_RATE_IMAGE_READ_BIT_NV, VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR, VK_ACCESS_2_ACCELERATION_STRUCTURE_READ_BIT_KHR, VK_ACCESS_2_ACCELERATION_STRUCTURE_WRITE_BIT_KHR, VK_PIPELINE_STAGE_2_RAY_TRACING_SHADER_BIT_KHR, VK_PIPELINE_STAGE_2_RAY_TRACING_SHADER_BIT_NV, VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_NV, VK_ACCESS_2_ACCELERATION_STRUCTURE_READ_BIT_NV, VK_ACCESS_2_ACCELERATION_STRUCTURE_WRITE_BIT_NV, VK_PIPELINE_STAGE_2_FRAGMENT_DENSITY_PROCESS_BIT_EXT, VK_ACCESS_2_FRAGMENT_DENSITY_MAP_READ_BIT_EXT, VK_ACCESS_2_COLOR_ATTACHMENT_READ_NONCOHERENT_BIT_EXT, VK_PIPELINE_STAGE_2_TASK_SHADER_BIT_NV, VK_PIPELINE_STAGE_2_MESH_SHADER_BIT_NV, VK_PIPELINE_STAGE_2_TASK_SHADER_BIT_EXT, VK_PIPELINE_STAGE_2_MESH_SHADER_BIT_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2020-12-03
*Interactions and External Dependencies*::
  - Interacts with ``VK_KHR_create_renderpass2``
*Contributors*::
  - Tobias Hector

### Description

This extension modifies the original core synchronization APIs to simplify
the interface and improve usability of these APIs.
It also adds new pipeline stage and access flag types that extend into the
64-bit range, as we have run out within the 32-bit range.
The new flags are identical to the old values within the 32-bit range, with
new stages and bits beyond that.

Pipeline stages and access flags are now specified together in memory
barrier structures, making the connection between the two more obvious.
Additionally, scoping the pipeline stages into the barrier structs allows
the use of the `MEMORY_READ` and `MEMORY_WRITE` flags without
sacrificing precision.
The per-stage access flags should be used to disambiguate specific accesses
in a given stage or set of stages - for instance, between uniform reads and
sampling operations.

Layout transitions have been simplified as well; rather than requiring a
different set of layouts for depth/stencil/color attachments, there are
generic `VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL_KHR` and
`VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR` layouts which are contextually
applied based on the image format.
For example, for a depth format image,
`VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR` is equivalent to
`VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL_KHR.`
`VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR` also functionally replaces
`VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL.`

Events are now more efficient, because they include memory dependency
information when you set them on the device.
Previously, this information was only known when waiting on an event, so the
dependencies could not be satisfied until the wait occurred.
That sometimes meant stalling the pipeline when the wait occurred.
The new API provides enough information for implementations to satisfy these
dependencies in parallel with other tasks.

Queue submission has been changed to wrap command buffers and semaphores in
extensible structures, which incorporate changes from Vulkan 1.1,
``VK_KHR_device_group``, and ``VK_KHR_timeline_semaphore``.
This also adds a pipeline stage to the semaphore signal operation, mirroring
the existing pipeline stage specification for wait operations.

Other miscellaneous changes include:

  * Events can now be specified as interacting only with the device,
    allowing more efficient access to the underlying object.
  * Image memory barriers that do not perform an image layout transition can
    be specified by setting `oldLayout` equal to `newLayout.`
  ** E.g. the old and new layout can both be set to
     `VK_IMAGE_LAYOUT_UNDEFINED`, without discarding data in the image.
  * Queue family ownership transfer parameters are simplified in some cases.
  * Extensions with commands or functions with a `VkPipelineStageFlags`
    or `VkPipelineStageFlagBits` parameter have had those APIs replaced
    with equivalents using `VkPipelineStageFlags2KHR.`
  * The new event and barrier interfaces are now more extensible for future
    changes.
  * Relevant pipeline stage masks can now be specified as empty with the new
    `VK_PIPELINE_STAGE_NONE_KHR` and `VK_PIPELINE_STAGE_2_NONE_KHR`
    values.
  * `VkMemoryBarrier2KHR` can be chained to `VkSubpassDependency2`,
    overriding the original 32-bit stage and access masks.

### Promotion to Vulkan 1.3

Vulkan APIs in this extension are included in core Vulkan 1.3, with the KHR
suffix omitted.
External interactions defined by this extension, such as SPIR-V token names,
retain their original names.
The original Vulkan API names are still available as aliases of the core
functionality.

### Examples

See
https://github.com/KhronosGroup/Vulkan-Docs/wiki/Synchronization-Examples

### Version History

  * Revision 1, 2020-12-03 (Tobias Hector)
  ** Internal revisions
