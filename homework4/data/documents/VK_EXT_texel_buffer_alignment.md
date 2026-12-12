# VK_EXT_texel_buffer_alignment

## Registry Metadata
- **Extension Name:** VK_EXT_texel_buffer_alignment
- **Extension Number:** 282
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_3
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkansc
- **Introduced Types / Structs (2):** VkPhysicalDeviceTexelBufferAlignmentFeaturesEXT, VkPhysicalDeviceTexelBufferAlignmentPropertiesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_TEXEL_BUFFER_ALIGNMENT_SPEC_VERSION, VK_EXT_TEXEL_BUFFER_ALIGNMENT_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_TEXEL_BUFFER_ALIGNMENT_FEATURES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_TEXEL_BUFFER_ALIGNMENT_PROPERTIES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-06-06
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jeff Bolz, NVIDIA

### Description

This extension adds more expressive alignment requirements for uniform and
storage texel buffers.
Some implementations have single texel alignment requirements that cannot be
expressed via
`VkPhysicalDeviceLimits`::`minTexelBufferOffsetAlignment.`

### Promotion to Vulkan 1.3

Vulkan APIs in this extension are included in core Vulkan 1.3, with the EXT
suffix omitted.
However, only the properties structure is promoted.
The feature structure is not promoted and `texelBufferAlignment` is
enabled if using a Vulkan 1.3 instance.
External interactions defined by this extension, such as SPIR-V token names,
retain their original names.
The original Vulkan API name is still available as an alias of the core
functionality.

### Version History

  * Revision 1, 2019-06-06 (Jeff Bolz)
  ** Initial draft
