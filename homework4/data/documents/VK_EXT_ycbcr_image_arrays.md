# VK_EXT_ycbcr_image_arrays

## Registry Metadata
- **Extension Name:** VK_EXT_ycbcr_image_arrays
- **Extension Number:** 253
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Piers Daniell @pdaniell-nv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_sampler_ycbcr_conversion,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (1):** VkPhysicalDeviceYcbcrImageArraysFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_YCBCR_IMAGE_ARRAYS_SPEC_VERSION, VK_EXT_YCBCR_IMAGE_ARRAYS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_YCBCR_IMAGE_ARRAYS_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-01-15
*Contributors*::
  - Piers Daniell, NVIDIA

### Description

This extension allows images of a format that requires
 {YCbCr} conversion to be
created with multiple array layers, which is otherwise restricted.

### Version History

  * Revision 1, 2019-01-15 (Piers Daniell)
  ** Initial revision
