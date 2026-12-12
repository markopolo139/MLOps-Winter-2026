# VK_KHR_storage_buffer_storage_class

## Registry Metadata
- **Extension Name:** VK_KHR_storage_buffer_storage_class
- **Extension Number:** 132
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Alexander Galazin @alegal-arm
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** VK_VERSION_1_1
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (2):** VK_KHR_STORAGE_BUFFER_STORAGE_CLASS_SPEC_VERSION, VK_KHR_STORAGE_BUFFER_STORAGE_CLASS_EXTENSION_NAME

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-09-05
*IP Status*::
    No known IP claims.
*Contributors*::
  - Alexander Galazin, ARM
  - David Neto, Google

### Description

This extension adds support for the following SPIR-V extension in Vulkan:

  * `SPV_KHR_storage_buffer_storage_class`

This extension provides a new SPIR-V `StorageBuffer` storage class.
A `Block-decorated` object in this class is equivalent to a
`BufferBlock-decorated` object in the `Uniform` storage class.

### Promotion to Vulkan 1.1

All functionality in this extension is included in core Vulkan 1.1.

### Version History

  * Revision 1, 2017-03-23 (Alexander Galazin)
  ** Initial draft
