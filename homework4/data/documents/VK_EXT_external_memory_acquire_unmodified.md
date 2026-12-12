# VK_EXT_external_memory_acquire_unmodified

## Registry Metadata
- **Extension Name:** VK_EXT_external_memory_acquire_unmodified
- **Extension Number:** 454
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** James Jones @cubanismo
- **Platform:** cross-platform
- **Depends On:** VK_KHR_external_memory,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkExternalMemoryAcquireUnmodifiedEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_EXTERNAL_MEMORY_ACQUIRE_UNMODIFIED_SPEC_VERSION, VK_EXT_EXTERNAL_MEMORY_ACQUIRE_UNMODIFIED_EXTENSION_NAME, VK_STRUCTURE_TYPE_EXTERNAL_MEMORY_ACQUIRE_UNMODIFIED_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-03-09
*Contributors*::
  - Lina Versace, Google
  - Chia-I Wu, Google
  - James Jones, NVIDIA
  - Yiwei Zhang, Google

### Description

A memory barrier may have a performance penalty when acquiring ownership of
a subresource range from an external queue family.
This extension provides API that may reduce the performance penalty if
ownership of the subresource range was previously released to the external
queue family and if the resource's memory has remained unmodified between
the release and acquire operations.

### Version History

  * Revision 1, 2023-03-09 (Lina Versace)
  ** Initial revision
