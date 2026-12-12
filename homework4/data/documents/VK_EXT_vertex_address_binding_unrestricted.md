# VK_EXT_vertex_address_binding_unrestricted

## Registry Metadata
- **Extension Name:** VK_EXT_vertex_address_binding_unrestricted
- **Extension Number:** 680
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Mike Blumenkrantz @zmike
- **Platform:** cross-platform
- **Depends On:** VK_KHR_device_address_commands
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceVertexAddressBindingUnrestrictedFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_VERTEX_ADDRESS_BINDING_UNRESTRICTED_SPEC_VERSION, VK_EXT_VERTEX_ADDRESS_BINDING_UNRESTRICTED_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VERTEX_ADDRESS_BINDING_UNRESTRICTED_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-03-23
*Interactions and External Dependencies*::
  - Interacts with ``VK_KHR_device_address_commands``.
*IP Status*::
    No known IP claims.
*Contributors*::
  - Mike Blumenkrantz, VALVE

### Description

When optimizing vertex attribute updates for a draw command which reads only
from the updated offset, attribute data can be split off into a separate
buffer for that draw.
For this scenario, the vertex buffer data can be bound using
`vkCmdBindVertexBuffers3KHR` such that only the effective offset read during
vertex processing is non-negative in order to reduce memory because the
calculated draw-time parameters will access valid data.
Using this extension disables address validation for this scenario.

### Version History

  * Revision 1, 2026-03-23 (Mike Blumenkrantz)
  ** Initial version
