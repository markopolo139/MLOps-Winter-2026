# VK_AMD_draw_indirect_count

## Registry Metadata
- **Extension Name:** VK_AMD_draw_indirect_count
- **Extension Number:** 34
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Daniel Rakos @drakos-amd
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** VK_KHR_draw_indirect_count
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (0):** None
- **Introduced Commands (2):** vkCmdDrawIndirectCountAMD, vkCmdDrawIndexedIndirectCountAMD
- **Introduced Enums / Constants (2):** VK_AMD_DRAW_INDIRECT_COUNT_SPEC_VERSION, VK_AMD_DRAW_INDIRECT_COUNT_EXTENSION_NAME

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2016-08-23
*IP Status*::
    No known IP claims.
*Contributors*::
  - Matthaeus G. Chajdas, AMD
  - Derrick Owens, AMD
  - Graham Sellers, AMD
  - Daniel Rakos, AMD
  - Dominik Witczak, AMD

### Description

This extension allows an application to source the number of draws for
indirect drawing commands from a buffer.
This enables applications to generate an arbitrary number of drawing
commands and execute them without host intervention.

### Promotion to `VK_KHR_draw_indirect_count`

All functionality in this extension is included in
``VK_KHR_draw_indirect_count``, with the suffix changed to KHR.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 2, 2016-08-23 (Dominik Witczak)
  ** Minor fixes
  * Revision 1, 2016-07-21 (Matthaeus Chajdas)
  ** Initial draft
