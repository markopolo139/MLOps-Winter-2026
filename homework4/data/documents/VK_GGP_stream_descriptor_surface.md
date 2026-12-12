# VK_GGP_stream_descriptor_surface

## Registry Metadata
- **Extension Name:** VK_GGP_stream_descriptor_surface
- **Extension Number:** 50
- **Type:** instance
- **Author / Vendor:** GGP
- **Contact:** Jean-Francois Roy @jfroy
- **Platform:** ggp
- **Depends On:** VK_KHR_surface
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkStreamDescriptorSurfaceCreateFlagsGGP, VkStreamDescriptorSurfaceCreateInfoGGP
- **Introduced Commands (1):** vkCreateStreamDescriptorSurfaceGGP
- **Introduced Enums / Constants (3):** VK_GGP_STREAM_DESCRIPTOR_SURFACE_SPEC_VERSION, VK_GGP_STREAM_DESCRIPTOR_SURFACE_EXTENSION_NAME, VK_STRUCTURE_TYPE_STREAM_DESCRIPTOR_SURFACE_CREATE_INFO_GGP

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-01-28
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jean-Francois Roy, Google
  - Brad Grantham, Google
  - Connor Smith, Google
  - Cort Stratton, Google
  - Hai Nguyen, Google
  - Ian Elliott, Google
  - Jesse Hall, Google
  - Jim Ray, Google
  - Katherine Wu, Google
  - Kaye Mason, Google
  - Kuangye Guo, Google
  - Mark Segal, Google
  - Nicholas Vining, Google
  - Paul Lalonde, Google
  - Richard O'Grady, Google

### Description

The `VK_GGP_stream_descriptor_surface` extension is an instance extension.
It provides a mechanism to create a `VkSurfaceKHR` object (defined by
the ``VK_KHR_surface`` extension) that refers to a Google Games
Platform `GgpStreamDescriptor.`

### Version History

  * Revision 1, 2018-11-26 (Jean-Francois Roy)
  ** Initial revision.
