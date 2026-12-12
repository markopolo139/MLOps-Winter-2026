# VK_AMD_buffer_marker

## Registry Metadata
- **Extension Name:** VK_AMD_buffer_marker
- **Extension Number:** 180
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Daniel Rakos @drakos-amd
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (0):** None
- **Introduced Commands (2):** vkCmdWriteBufferMarkerAMD, vkCmdWriteBufferMarker2AMD
- **Introduced Enums / Constants (2):** VK_AMD_BUFFER_MARKER_SPEC_VERSION, VK_AMD_BUFFER_MARKER_EXTENSION_NAME

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-01-26
*IP Status*::
    No known IP claims.
*Contributors*::
  - Matthaeus G. Chajdas, AMD
  - Jaakko Konttinen, AMD
  - Daniel Rakos, AMD

### Description

This extension adds a new operation to execute pipelined writes of small
marker values into a `VkBuffer` object.

The primary purpose of these markers is to facilitate the development of
debugging tools for tracking which pipelined command contributed to device
loss.

### Examples

None.

### Version History

  * Revision 1, 2018-01-26 (Jaakko Konttinen)
  ** Initial revision
