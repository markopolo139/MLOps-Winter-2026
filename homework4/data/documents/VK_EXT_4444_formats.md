# VK_EXT_4444_formats

## Registry Metadata
- **Extension Name:** VK_EXT_4444_formats
- **Extension Number:** 341
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Joshua Ashton @Joshua-Ashton
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_3
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkansc
- **Introduced Types / Structs (1):** VkPhysicalDevice4444FormatsFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_EXT_4444_FORMATS_SPEC_VERSION, VK_EXT_4444_FORMATS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_4444_FORMATS_FEATURES_EXT, VK_FORMAT_A4R4G4B4_UNORM_PACK16_EXT, VK_FORMAT_A4B4G4R4_UNORM_PACK16_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2020-07-28
*IP Status*::
    No known IP claims.
*Contributors*::
  - Joshua Ashton, Valve
  - Faith Ekstrand, Intel

### Description

This extension defines the `VK_FORMAT_A4R4G4B4_UNORM_PACK16_EXT` and
`VK_FORMAT_A4B4G4R4_UNORM_PACK16_EXT` formats which are defined in other
current graphics APIs.

This extension may be useful for building translation layers for those APIs
or for porting applications that use these formats without having to resort
to swizzles.

When VK_EXT_custom_border_color is used, these formats are not subject to
the same restrictions for border color without format as with
VK_FORMAT_B4G4R4A4_UNORM_PACK16.

### Promotion to Vulkan 1.3

The format enumerants introduced by the extension are included in core
Vulkan 1.3, with the EXT suffix omitted.
However, runtime support for these formats is optional in core Vulkan 1.3,
while if this extension is supported, runtime support is mandatory.
The feature structure is not promoted.
The original enum names are still available as aliases of the core
functionality.

### Version History

  * Revision 1, 2020-07-04 (Joshua Ashton)
  ** Initial draft
