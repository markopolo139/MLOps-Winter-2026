# VK_KHR_load_store_op_none

## Registry Metadata
- **Extension Name:** VK_KHR_load_store_op_none
- **Extension Number:** 527
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Shahbaz Youssefi @syoussefi
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** VK_VERSION_1_4
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_KHR_LOAD_STORE_OP_NONE_SPEC_VERSION, VK_KHR_LOAD_STORE_OP_NONE_EXTENSION_NAME, VK_ATTACHMENT_LOAD_OP_NONE_KHR, VK_ATTACHMENT_STORE_OP_NONE_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-05-16
*Contributors*::
  - Shahbaz Youssefi, Google
  - Bill Licea-Kane, Qualcomm Technologies, Inc.
  - Tobias Hector, AMD

### Description

This extension provides `VK_ATTACHMENT_LOAD_OP_NONE_KHR` and
`VK_ATTACHMENT_STORE_OP_NONE_KHR`, which are identically promoted from
the ``VK_EXT_load_store_op_none`` extension.

### Promotion to Vulkan 1.4

Functionality in this extension is included in core Vulkan 1.4 with the KHR
suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

While `VK_ATTACHMENT_STORE_OP_NONE` is part of Vulkan 1.3, this
extension was not promoted to core Vulkan 1.3 either in whole or in part.
This functionality was promoted from ``VK_KHR_dynamic_rendering``.

### Version History

  * Revision 1, 2023-05-16 (Shahbaz Youssefi)
  ** Initial revision, based on VK_EXT_load_store_op_none.
