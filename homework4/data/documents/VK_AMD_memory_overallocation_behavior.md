# VK_AMD_memory_overallocation_behavior

## Registry Metadata
- **Extension Name:** VK_AMD_memory_overallocation_behavior
- **Extension Number:** 190
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Martin Dinkov @mdinkov
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkMemoryOverallocationBehaviorAMD, VkDeviceMemoryOverallocationCreateInfoAMD
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_AMD_MEMORY_OVERALLOCATION_BEHAVIOR_SPEC_VERSION, VK_AMD_MEMORY_OVERALLOCATION_BEHAVIOR_EXTENSION_NAME, VK_STRUCTURE_TYPE_DEVICE_MEMORY_OVERALLOCATION_CREATE_INFO_AMD

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-09-19
*IP Status*::
    No known IP claims.
*Contributors*::
  - Martin Dinkov, AMD
  - Matthaeus Chajdas, AMD
  - Daniel Rakos, AMD
  - Jon Campbell, AMD

### Description

This extension allows controlling whether explicit overallocation beyond the
device memory heap sizes (reported by
`VkPhysicalDeviceMemoryProperties`) is allowed or not.
Overallocation may lead to performance loss and is not supported for all
platforms.

### Version History

  * Revision 1, 2018-09-19 (Martin Dinkov)
  ** Initial draft.
