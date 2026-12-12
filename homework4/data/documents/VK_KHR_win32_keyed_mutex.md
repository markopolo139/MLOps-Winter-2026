# VK_KHR_win32_keyed_mutex

## Registry Metadata
- **Extension Name:** VK_KHR_win32_keyed_mutex
- **Extension Number:** 76
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Carsten Rohde @crohde
- **Platform:** win32
- **Depends On:** VK_KHR_external_memory_win32
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkWin32KeyedMutexAcquireReleaseInfoKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_WIN32_KEYED_MUTEX_SPEC_VERSION, VK_KHR_WIN32_KEYED_MUTEX_EXTENSION_NAME, VK_STRUCTURE_TYPE_WIN32_KEYED_MUTEX_ACQUIRE_RELEASE_INFO_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2016-10-21
*IP Status*::
    No known IP claims.
*Contributors*::
  - James Jones, NVIDIA
  - Jeff Juliano, NVIDIA
  - Carsten Rohde, NVIDIA

### Description

Applications that wish to import Direct3D 11 memory objects into the Vulkan
API may wish to use the native keyed mutex mechanism to synchronize access
to the memory between Vulkan and Direct3D.
This extension provides a way for an application to access the keyed mutex
associated with an imported Vulkan memory object when submitting command
buffers to a queue.

### Version History

  * Revision 1, 2016-10-21 (James Jones)
  ** Initial revision
