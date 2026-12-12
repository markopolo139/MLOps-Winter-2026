# VK_KHR_copy_commands2

## Registry Metadata
- **Extension Name:** VK_KHR_copy_commands2
- **Extension Number:** 338
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Matthew Netsch @mnetsch
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_3
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (11):** VkCopyBufferInfo2KHR, VkCopyImageInfo2KHR, VkCopyBufferToImageInfo2KHR, VkCopyImageToBufferInfo2KHR, VkBlitImageInfo2KHR, VkResolveImageInfo2KHR, VkBufferCopy2KHR, VkImageCopy2KHR, VkImageBlit2KHR, VkBufferImageCopy2KHR, VkImageResolve2KHR
- **Introduced Commands (6):** vkCmdCopyBuffer2KHR, vkCmdCopyImage2KHR, vkCmdCopyBufferToImage2KHR, vkCmdCopyImageToBuffer2KHR, vkCmdBlitImage2KHR, vkCmdResolveImage2KHR
- **Introduced Enums / Constants (13):** VK_KHR_COPY_COMMANDS_2_SPEC_VERSION, VK_KHR_COPY_COMMANDS_2_EXTENSION_NAME, VK_STRUCTURE_TYPE_COPY_BUFFER_INFO_2_KHR, VK_STRUCTURE_TYPE_COPY_IMAGE_INFO_2_KHR, VK_STRUCTURE_TYPE_COPY_BUFFER_TO_IMAGE_INFO_2_KHR, VK_STRUCTURE_TYPE_COPY_IMAGE_TO_BUFFER_INFO_2_KHR, VK_STRUCTURE_TYPE_BLIT_IMAGE_INFO_2_KHR, VK_STRUCTURE_TYPE_RESOLVE_IMAGE_INFO_2_KHR, VK_STRUCTURE_TYPE_BUFFER_COPY_2_KHR, VK_STRUCTURE_TYPE_IMAGE_COPY_2_KHR, VK_STRUCTURE_TYPE_IMAGE_BLIT_2_KHR, VK_STRUCTURE_TYPE_BUFFER_IMAGE_COPY_2_KHR, VK_STRUCTURE_TYPE_IMAGE_RESOLVE_2_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2020-07-06
*Contributors*::
  - Jeff Leger, Qualcomm
  - Tobias Hector, AMD
  - Jan-Harald Fredriksen, ARM
  - Tom Olson, ARM

### Description

This extension provides extensible versions of the Vulkan buffer and image
copy commands.
The new commands are functionally identical to the core commands, except
that their copy parameters are specified using extensible structures that
can be used to pass extension-specific information.

The following extensible copy commands are introduced with this extension:
`vkCmdCopyBuffer2KHR`, `vkCmdCopyImage2KHR`,
`vkCmdCopyBufferToImage2KHR`, `vkCmdCopyImageToBuffer2KHR`,
`vkCmdBlitImage2KHR`, and `vkCmdResolveImage2KHR.`
Each command contains an stext:*Info2KHR structure parameter that includes
ptext:sType/ptext:pNext members.
Lower level structures describing each region to be copied are also extended
with ptext:sType/ptext:pNext members.

### Promotion to Vulkan 1.3

Vulkan APIs in this extension are included in core Vulkan 1.3, with the KHR
suffix omitted.
External interactions defined by this extension, such as SPIR-V token names,
retain their original names.
The original Vulkan API names are still available as aliases of the core
functionality.

### Version History

  * Revision 1, 2020-07-06 (Jeff Leger)
  ** Internal revisions
