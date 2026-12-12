# VK_GGP_frame_token

## Registry Metadata
- **Extension Name:** VK_GGP_frame_token
- **Extension Number:** 192
- **Type:** device
- **Author / Vendor:** GGP
- **Contact:** Jean-Francois Roy @jfroy
- **Platform:** ggp
- **Depends On:** VK_KHR_swapchain+VK_GGP_stream_descriptor_surface
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPresentFrameTokenGGP
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_GGP_FRAME_TOKEN_SPEC_VERSION, VK_GGP_FRAME_TOKEN_EXTENSION_NAME, VK_STRUCTURE_TYPE_PRESENT_FRAME_TOKEN_GGP

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-01-28
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jean-Francois Roy, Google
  - Richard O'Grady, Google

### Description

This extension allows an application that uses the ``VK_KHR_swapchain``
extension in combination with a Google Games Platform surface provided by
the ``VK_GGP_stream_descriptor_surface`` extension to associate a
Google Games Platform frame token with a present operation.

### Version History

  * Revision 1, 2018-11-26 (Jean-Francois Roy)
  ** Initial revision.
