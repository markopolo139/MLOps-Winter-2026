# VK_NV_dedicated_allocation_image_aliasing

## Registry Metadata
- **Extension Name:** VK_NV_dedicated_allocation_image_aliasing
- **Extension Number:** 241
- **Type:** device
- **Author / Vendor:** NVIDIA
- **Contact:** Nuno Subtil @nsubtil
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_dedicated_allocation+VK_KHR_get_physical_device_properties2),VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceDedicatedAllocationImageAliasingFeaturesNV
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_NV_DEDICATED_ALLOCATION_IMAGE_ALIASING_SPEC_VERSION, VK_NV_DEDICATED_ALLOCATION_IMAGE_ALIASING_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DEDICATED_ALLOCATION_IMAGE_ALIASING_FEATURES_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-01-04
*Contributors*::
  - Nuno Subtil, NVIDIA
  - Jeff Bolz, NVIDIA
  - Eric Werness, NVIDIA
  - Axel Gneiting, id Software

### Description

This extension allows applications to alias images on dedicated allocations,
subject to specific restrictions: the extent and the number of layers in the
image being aliased must be less than or equal to those of the original
image for which the allocation was created, and every other image parameter
must match.

### Version History

  * Revision 1, 2019-01-04 (Nuno Subtil)
  ** Internal revisions
