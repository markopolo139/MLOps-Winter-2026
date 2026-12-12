# VK_LUNARG_direct_driver_loading

## Registry Metadata
- **Extension Name:** VK_LUNARG_direct_driver_loading
- **Extension Number:** 460
- **Type:** instance
- **Author / Vendor:** LUNARG
- **Contact:** Charles Giessen @charles-lunarg
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (5):** VkDirectDriverLoadingFlagsLUNARG, VkDirectDriverLoadingModeLUNARG, VkDirectDriverLoadingInfoLUNARG, VkDirectDriverLoadingListLUNARG, PFN_vkGetInstanceProcAddrLUNARG
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_LUNARG_DIRECT_DRIVER_LOADING_SPEC_VERSION, VK_LUNARG_DIRECT_DRIVER_LOADING_EXTENSION_NAME, VK_STRUCTURE_TYPE_DIRECT_DRIVER_LOADING_INFO_LUNARG, VK_STRUCTURE_TYPE_DIRECT_DRIVER_LOADING_LIST_LUNARG

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-11-29
*Contributors*::
  - Charles Giessen, LunarG

### Description

This extension provides a mechanism for applications to add drivers to the
implementation.
This allows drivers to be included with an application without requiring
installation and is capable of being used in any execution environment, such
as a process running with elevated privileges.

### Version History

  * Revision 1, 2022-11-29 (Charles Giessen)
  ** Initial version
