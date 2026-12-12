# VK_AMD_mixed_attachment_samples

## Registry Metadata
- **Extension Name:** VK_AMD_mixed_attachment_samples
- **Extension Number:** 137
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Matthaeus G. Chajdas @anteru
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkAttachmentSampleCountInfoAMD
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_AMD_MIXED_ATTACHMENT_SAMPLES_SPEC_VERSION, VK_AMD_MIXED_ATTACHMENT_SAMPLES_EXTENSION_NAME, VK_STRUCTURE_TYPE_ATTACHMENT_SAMPLE_COUNT_INFO_AMD

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-07-24
*Contributors*::
  - Mais Alnasser, AMD
  - Matthaeus G. Chajdas, AMD
  - Maciej Jesionowski, AMD
  - Daniel Rakos, AMD

### Description

This extension enables applications to use multisampled rendering with a
depth/stencil sample count that is larger than the color sample count.
Having a depth/stencil sample count larger than the color sample count
allows maintaining geometry and coverage information at a higher sample rate
than color information.
All samples are depth/stencil tested, but only the first color sample count
number of samples get a corresponding color output.

### Issues

None.

### Version History

  * Revision 1, 2017-07-24 (Daniel Rakos)
  ** Internal revisions
