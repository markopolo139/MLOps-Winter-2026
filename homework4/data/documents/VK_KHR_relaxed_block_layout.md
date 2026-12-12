# VK_KHR_relaxed_block_layout

## Registry Metadata
- **Extension Name:** VK_KHR_relaxed_block_layout
- **Extension Number:** 145
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** John Kessenich @johnkslang
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** VK_VERSION_1_1
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (2):** VK_KHR_RELAXED_BLOCK_LAYOUT_SPEC_VERSION, VK_KHR_RELAXED_BLOCK_LAYOUT_EXTENSION_NAME

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-03-26
*IP Status*::
    No known IP claims.
*Contributors*::
  - John Kessenich, Google

### Description

The `VK_KHR_relaxed_block_layout` extension allows implementations to
indicate they can support more variation in block `Offset` decorations.
For example, placing a vector of three floats at an offset of
[eq]#16{times}N {plus} 4#.

See Offset and Stride Assignment for
details.

### Promotion to Vulkan 1.1

All functionality in this extension is included in core Vulkan 1.1, with the
KHR suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2017-03-26 (JohnK)
