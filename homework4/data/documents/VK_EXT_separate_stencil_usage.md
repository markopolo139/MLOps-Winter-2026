# VK_EXT_separate_stencil_usage

## Registry Metadata
- **Extension Name:** VK_EXT_separate_stencil_usage
- **Extension Number:** 247
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Daniel Rakos @drakos-amd
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** VK_VERSION_1_2
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkImageStencilUsageCreateInfoEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_SEPARATE_STENCIL_USAGE_SPEC_VERSION, VK_EXT_SEPARATE_STENCIL_USAGE_EXTENSION_NAME, VK_STRUCTURE_TYPE_IMAGE_STENCIL_USAGE_CREATE_INFO_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-11-08
*IP Status*::
    No known IP claims.
*Contributors*::
  - Daniel Rakos, AMD
  - Jordan Logan, AMD

### Description

This extension allows specifying separate usage flags for the stencil aspect
of images with a depth-stencil format at image creation time.

### Promotion to Vulkan 1.2

All functionality in this extension is included in core Vulkan 1.2, with the
EXT suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2018-11-08 (Daniel Rakos)
  ** Internal revisions.
