# VK_NV_extended_sparse_address_space

## Registry Metadata
- **Extension Name:** VK_NV_extended_sparse_address_space
- **Extension Number:** 493
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Russell Chou @russellcnv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkPhysicalDeviceExtendedSparseAddressSpaceFeaturesNV, VkPhysicalDeviceExtendedSparseAddressSpacePropertiesNV
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_NV_EXTENDED_SPARSE_ADDRESS_SPACE_SPEC_VERSION, VK_NV_EXTENDED_SPARSE_ADDRESS_SPACE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTENDED_SPARSE_ADDRESS_SPACE_FEATURES_NV, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTENDED_SPARSE_ADDRESS_SPACE_PROPERTIES_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-10-03
*Contributors*::
  - Russell Chou, NVIDIA
  - Christoph Kubisch, NVIDIA
  - Eric Werness, NVIDIA
  - Jeff Bolz, NVIDIA

### Description

Implementations may be able to support an extended address space for sparse
memory resources, but only for a certain set of usages.

This extension adds a query for the extended limit, and the supported usages
that are allowed for that limit.
This limit is an increase to
`VkPhysicalDeviceLimits`::`sparseAddressSpaceSize` when the
`VkImage` or `VkBuffer` uses only usages that are supported.

### Version History

  * Revision 1, 2023-10-03 (Russell Chou)
  ** Initial draft
