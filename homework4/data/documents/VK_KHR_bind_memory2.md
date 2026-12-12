# VK_KHR_bind_memory2

## Registry Metadata
- **Extension Name:** VK_KHR_bind_memory2
- **Extension Number:** 158
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Tobias Hector @tobski
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** VK_VERSION_1_1
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (2):** VkBindBufferMemoryInfoKHR, VkBindImageMemoryInfoKHR
- **Introduced Commands (2):** vkBindBufferMemory2KHR, vkBindImageMemory2KHR
- **Introduced Enums / Constants (5):** VK_KHR_BIND_MEMORY_2_SPEC_VERSION, VK_KHR_BIND_MEMORY_2_EXTENSION_NAME, VK_STRUCTURE_TYPE_BIND_BUFFER_MEMORY_INFO_KHR, VK_STRUCTURE_TYPE_BIND_IMAGE_MEMORY_INFO_KHR, VK_IMAGE_CREATE_ALIAS_BIT_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-09-05
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jeff Bolz, NVIDIA
  - Tobias Hector, Imagination Technologies

### Description

This extension provides versions of `vkBindBufferMemory` and
`vkBindImageMemory` that allow multiple bindings to be performed at
once, and are extensible.

This extension also introduces `VK_IMAGE_CREATE_ALIAS_BIT_KHR`, which
allows "`identical`" images that alias the same memory to interpret the
contents consistently, even across image layout changes.

### Promotion to Vulkan 1.1

All functionality in this extension is included in core Vulkan 1.1, with the
KHR suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2017-05-19 (Tobias Hector)
  ** Pulled bind memory functions into their own extension
