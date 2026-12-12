# VK_KHR_external_memory_fd

## Registry Metadata
- **Extension Name:** VK_KHR_external_memory_fd
- **Extension Number:** 75
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** James Jones @cubanismo
- **Platform:** cross-platform
- **Depends On:** VK_KHR_external_memory,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (3):** VkImportMemoryFdInfoKHR, VkMemoryFdPropertiesKHR, VkMemoryGetFdInfoKHR
- **Introduced Commands (2):** vkGetMemoryFdKHR, vkGetMemoryFdPropertiesKHR
- **Introduced Enums / Constants (5):** VK_KHR_EXTERNAL_MEMORY_FD_SPEC_VERSION, VK_KHR_EXTERNAL_MEMORY_FD_EXTENSION_NAME, VK_STRUCTURE_TYPE_IMPORT_MEMORY_FD_INFO_KHR, VK_STRUCTURE_TYPE_MEMORY_FD_PROPERTIES_KHR, VK_STRUCTURE_TYPE_MEMORY_GET_FD_INFO_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2016-10-21
*IP Status*::
    No known IP claims.
*Contributors*::
  - James Jones, NVIDIA
  - Jeff Juliano, NVIDIA

### Description

An application may wish to reference device memory in multiple Vulkan
logical devices or instances, in multiple processes, and/or in multiple
APIs.
This extension enables an application to export POSIX file descriptor
handles from Vulkan memory objects and to import Vulkan memory objects from
POSIX file descriptor handles exported from other Vulkan memory objects or
from similar resources in other APIs.

### Issues

1) Does the application need to close the file descriptor returned by
`vkGetMemoryFdKHR`?

*RESOLVED*: Yes, unless it is passed back in to a driver instance to import
the memory.
A successful get call transfers ownership of the file descriptor to the
application, and a successful import transfers it back to the driver.
Destroying the original memory object will not close the file descriptor or
remove its reference to the underlying memory resource associated with it.

2) Do drivers ever need to expose multiple file descriptors per memory
object?

*RESOLVED*: No.
This would indicate there are actually multiple memory objects, rather than
a single memory object.

3) How should the valid size and memory type for POSIX file descriptor
memory handles created outside of Vulkan be specified?

*RESOLVED*: The valid memory types are queried directly from the external
handle.
The size will be specified by future extensions that introduce such external
memory handle types.

### Version History

  * Revision 1, 2016-10-21 (James Jones)
  ** Initial revision
