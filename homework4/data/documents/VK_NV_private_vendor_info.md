# VK_NV_private_vendor_info

## Registry Metadata
- **Extension Name:** VK_NV_private_vendor_info
- **Extension Number:** 52
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Daniel Koch @dgkoch
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_NV_PRIVATE_VENDOR_INFO_SPEC_VERSION, VK_NV_PRIVATE_VENDOR_INFO_EXTENSION_NAME, VK_STRUCTURE_TYPE_PRIVATE_VENDOR_INFO_PLACEHOLDER_OFFSET_0_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-08-10
*Contributors*::
  - Daniel Koch, NVIDIA
  - Jonathan McCaffrey, NVIDIA
  - Jeff Bolz, NVIDIA

### Description
This extension provides the application with access to vendor-specific enums
and structures that are not expected to be publicly documented.

### Issues

1) What should we call this extension?

RESOLVED.
``VK_NV_private_vendor_info`` as this contains details of NVIDIA's
implementation that we do not expect to publicly document.

### Version History

  * Revision 1, 2022-05-03 (Daniel Koch)
  ** Internal revisions
  * Revision 2, 2022-08-10 (Daniel Koch)
  ** change number for extension (373 to 52) to avoid conflict
