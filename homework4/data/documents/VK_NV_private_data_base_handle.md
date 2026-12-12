# VK_NV_private_data_base_handle

## Registry Metadata
- **Extension Name:** VK_NV_private_data_base_handle
- **Extension Number:** 708
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Piers Daniell @pdaniell-nv
- **Platform:** cross-platform
- **Depends On:** VK_VERSION_1_3,VK_EXT_private_data
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDevicePrivateDataBaseHandleFeaturesNV
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_NV_PRIVATE_DATA_BASE_HANDLE_SPEC_VERSION, VK_NV_PRIVATE_DATA_BASE_HANDLE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PRIVATE_DATA_BASE_HANDLE_FEATURES_NV, VK_PRIVATE_DATA_SLOT_CREATE_BASE_OBJECT_HANDLE_BIT_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-08-14
*IP Status*::
    No known IP claims.
*Contributors*::
  - Kedarnath Thangudu, NVIDIA

### Description

Layers commonly wrap Vulkan device-level object handles.
When a tool or application needs the driver's underlying handle (for
example, to communicate directly with the driver outside the layer chain),
it has no standard way to recover it from a wrapped handle.

This extension exposes a mechanism that NVIDIA already ships internally:
creating a `VkPrivateDataSlot` with
`VK_PRIVATE_DATA_SLOT_CREATE_BASE_OBJECT_HANDLE_BIT_NV` and then calling
`vkGetPrivateData` with that slot causes the implementation to return
its own base handle for the object rather than any previously set private
data.

Because `vkGetPrivateData` is already forwarded through the layer
dispatch chain with each layer substituting the real handle for its wrapper,
no new dispatch entry points are required.

### Issues

None.

### Version History

  * Revision 1, 2026-08-14 (Piers Daniell)
  ** Initial revision
