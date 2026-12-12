# VK_KHR_internally_synchronized_queues

## Registry Metadata
- **Extension Name:** VK_KHR_internally_synchronized_queues
- **Extension Number:** 505
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Shahbaz Youssefi @syoussefi
- **Platform:** cross-platform
- **Depends On:** VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceInternallySynchronizedQueuesFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_KHR_INTERNALLY_SYNCHRONIZED_QUEUES_SPEC_VERSION, VK_KHR_INTERNALLY_SYNCHRONIZED_QUEUES_EXTENSION_NAME, VK_DEVICE_QUEUE_CREATE_INTERNALLY_SYNCHRONIZED_BIT_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_INTERNALLY_SYNCHRONIZED_QUEUES_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-02-04
*Contributors*::
  - Shahbaz Youssefi, Google
  - Daniel Rakos, RasterGrid
  - Jeff Bolz, Nvidia
  - Hans-Kristian Arntzen, Valve

### Description

`VK_KHR_internally_synchronized_queues` allows queues to opt into being
internally synchronized via the
`VK_DEVICE_QUEUE_CREATE_INTERNALLY_SYNCHRONIZED_BIT_KHR` flag.

### Issues

None.

### Version History

  * Revision 0, 2025-01-07 (Daniel Rakos)
  ** Initial proposal

  * Revision 1, 2025-02-04 (Shahbaz Youssefi)
  ** Initial revision
