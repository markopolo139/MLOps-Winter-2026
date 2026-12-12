# VK_EXT_ycbcr_2plane_444_formats

## Registry Metadata
- **Extension Name:** VK_EXT_ycbcr_2plane_444_formats
- **Extension Number:** 331
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Tony Zlatinski @tzlatinski
- **Platform:** cross-platform
- **Depends On:** VK_KHR_sampler_ycbcr_conversion,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_3
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkansc
- **Introduced Types / Structs (1):** VkPhysicalDeviceYcbcr2Plane444FormatsFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (7):** VK_EXT_YCBCR_2PLANE_444_FORMATS_SPEC_VERSION, VK_EXT_YCBCR_2PLANE_444_FORMATS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_YCBCR_2_PLANE_444_FORMATS_FEATURES_EXT, VK_FORMAT_G8_B8R8_2PLANE_444_UNORM_EXT, VK_FORMAT_G10X6_B10X6R10X6_2PLANE_444_UNORM_3PACK16_EXT, VK_FORMAT_G12X4_B12X4R12X4_2PLANE_444_UNORM_3PACK16_EXT, VK_FORMAT_G16_B16R16_2PLANE_444_UNORM_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2020-07-28
*IP Status*::
    No known IP claims.
*Contributors*::
  - Piers Daniell, NVIDIA
  - Ping Liu, Intel

### Description

This extension adds some {YCbCr} formats that are in common use for video
encode and decode, but were not part of the
``VK_KHR_sampler_ycbcr_conversion`` extension.

### Promotion to Vulkan 1.3

The format enumerants introduced by the extension are included in core
Vulkan 1.3, with the EXT suffix omitted.
However, runtime support for these formats is optional in core Vulkan 1.3,
while if this extension is supported, runtime support is mandatory.
The feature structure is not promoted.
The original enum names are still available as aliases of the core
functionality.

### Version History

  * Revision 1, 2020-03-08 (Piers Daniell)
  ** Initial draft
