# VK_KHR_device_fault

## Registry Metadata
- **Extension Name:** VK_KHR_device_fault
- **Extension Number:** 574
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Ralph Potter gitlab:@r_potter
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (11):** VkPhysicalDeviceFaultFeaturesKHR, VkPhysicalDeviceFaultPropertiesKHR, VkDeviceFaultInfoKHR, VkDeviceFaultDebugInfoKHR, VkDeviceFaultAddressInfoKHR, VkDeviceFaultAddressTypeKHR, VkDeviceFaultVendorInfoKHR, VkDeviceFaultVendorBinaryHeaderVersionKHR, VkDeviceFaultVendorBinaryHeaderVersionOneKHR, VkDeviceFaultFlagBitsKHR, VkDeviceFaultFlagsKHR
- **Introduced Commands (2):** vkGetDeviceFaultReportsKHR, vkGetDeviceFaultDebugInfoKHR
- **Introduced Enums / Constants (6):** VK_KHR_DEVICE_FAULT_SPEC_VERSION, VK_KHR_DEVICE_FAULT_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_FAULT_FEATURES_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_FAULT_PROPERTIES_KHR, VK_STRUCTURE_TYPE_DEVICE_FAULT_INFO_KHR, VK_STRUCTURE_TYPE_DEVICE_FAULT_DEBUG_INFO_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-03-18
*IP Status*::
    No known IP claims.
*Contributors*::
  - Ralph Potter, Samsung
  - Craig Graham, Samsung
  - Stuart Smith, AMD
  - Jan-Harald Fredriksen, ARM
  - Mark Bellamy, ARM
  - Andrew Ellem, Google
  - Alex Walters, IMG
  - Jeff Bolz, NVIDIA
  - Baldur Karlsson, Valve
  - Adrian Ravai, Samsung
  - Peter Gal, Samsung
  - Matthew Netsch, QUALCOMM
  - Tobias Hector, AMD
  - Alan Harrison, AMD
  - Vikram Tarikere, IMG
  - Jon Leech, Khronos
  - Samuel Pitoiset, Valve

### Description

Device loss can be triggered by a variety of issues, including invalid API
usage, implementation errors, or hardware failures.
This extension introduces two new commands:

- `vkGetDeviceFaultReportsKHR`
- `vkGetDeviceFaultDebugInfoKHR`

`vkGetDeviceFaultReportsKHR` allows developers to query for additional
information on GPU faults which may have caused device loss, and to generate
binary crash dumps, which may be loaded into external tools for further
diagnosis.
Additionally this command allows developers to query for additional
information on GPU faults which were internally recovered by the
implementation.

`vkGetDeviceFaultReportsKHR` differs from `vkGetDeviceFaultInfoEXT`
in that it can be called at any time, is able to report faults which do not
result in `VK_ERROR_DEVICE_LOST` and allows the caller to wait for such
an error to occur.

`vkGetDeviceFaultDebugInfoKHR` provides a separate interface which must
only be called when a device loss has occurred to provide extended GPU
vendor specific crash post-mortem information.

### Version History

  * Revision 0, 2024-03-01 (Ralph Potter)
  ** Internal Revision
  * Revision 1, 2025-06-10 (Craig Graham)
  ** Revised API to support async fault queries.
