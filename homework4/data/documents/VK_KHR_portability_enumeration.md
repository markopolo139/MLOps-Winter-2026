# VK_KHR_portability_enumeration

## Registry Metadata
- **Extension Name:** VK_KHR_portability_enumeration
- **Extension Number:** 395
- **Type:** instance
- **Author / Vendor:** KHR
- **Contact:** Charles Giessen @charles-lunarg
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_PORTABILITY_ENUMERATION_SPEC_VERSION, VK_KHR_PORTABILITY_ENUMERATION_EXTENSION_NAME, VK_INSTANCE_CREATE_ENUMERATE_PORTABILITY_BIT_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-06-02
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - None
*Contributors*::
  - Lenny Komow, LunarG
  - Charles Giessen, LunarG
  - Richard Wright, LunarG

### Description

This extension allows applications to control whether non-conformant Vulkan
devices are included in the results of physical device enumeration.
This prevents applications from accidentally using non-conformant devices,
which may lack expected functionality or otherwise diverge from the
requirements of the Vulkan Specification.

The mechanism for identifying an implementation as non-conformant is
specific to each platforms Vulkan loader implementation.
Refer to platform-specific documentation for further details.

This extension is implemented in the loader.

### Version History

  * Revision 1, 2026-11-17 (Richard Wright)
  ** Initial version
