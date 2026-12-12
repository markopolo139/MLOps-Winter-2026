# VK_EXT_border_color_swizzle

## Registry Metadata
- **Extension Name:** VK_EXT_border_color_swizzle
- **Extension Number:** 412
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Piers Daniell @pdaniell-nv
- **Platform:** cross-platform
- **Depends On:** VK_EXT_custom_border_color
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (2):** VkPhysicalDeviceBorderColorSwizzleFeaturesEXT, VkSamplerBorderColorComponentMappingCreateInfoEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_BORDER_COLOR_SWIZZLE_SPEC_VERSION, VK_EXT_BORDER_COLOR_SWIZZLE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_BORDER_COLOR_SWIZZLE_FEATURES_EXT, VK_STRUCTURE_TYPE_SAMPLER_BORDER_COLOR_COMPONENT_MAPPING_CREATE_INFO_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-10-12
*IP Status*::
    No known IP claims.
*Contributors*::
  - Graeme Leese, Broadcom
  - Jan-Harald Fredriksen, Arm
  - Ricardo Garcia, Igalia
  - Shahbaz Youssefi, Google
  - Stu Smith, AMD

### Description

After the publication of VK_EXT_custom_border_color, it was discovered that
some implementations had undefined behavior when combining a sampler that
uses a custom border color with image views whose component mapping is not
the identity mapping.

Since VK_EXT_custom_border_color has already shipped, this new extension
VK_EXT_border_color_swizzle was created to define the interaction between
custom border colors and non-identity image view swizzles, and provide a
work-around for implementations that must pre-swizzle the sampler border
color to match the image view component mapping it is combined with.

This extension also defines the behavior between samplers with an opaque
black border color and image views with a non-identity component swizzle,
which was previously left undefined.

### Issues

None.

### Version History

  * Revision 1, 2021-10-12 (Piers Daniell)
  ** Internal revisions.
