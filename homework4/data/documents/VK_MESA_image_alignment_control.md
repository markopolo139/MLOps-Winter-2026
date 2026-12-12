# VK_MESA_image_alignment_control

## Registry Metadata
- **Extension Name:** VK_MESA_image_alignment_control
- **Extension Number:** 576
- **Type:** device
- **Author / Vendor:** MESA
- **Contact:** Hans-Kristian Arntzen @HansKristian-Work
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkPhysicalDeviceImageAlignmentControlFeaturesMESA, VkPhysicalDeviceImageAlignmentControlPropertiesMESA, VkImageAlignmentControlCreateInfoMESA
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_MESA_IMAGE_ALIGNMENT_CONTROL_SPEC_VERSION, VK_MESA_IMAGE_ALIGNMENT_CONTROL_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_IMAGE_ALIGNMENT_CONTROL_FEATURES_MESA, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_IMAGE_ALIGNMENT_CONTROL_PROPERTIES_MESA, VK_STRUCTURE_TYPE_IMAGE_ALIGNMENT_CONTROL_CREATE_INFO_MESA

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-05-03
*IP Status*::
    No known IP claims.
*Contributors*::
  - Hans-Kristian Arntzen, Valve

### Description

This extension allows applications to request a narrower alignment for
images than an implementation would otherwise require.
Some implementations internally support multiple image layouts in
`VK_IMAGE_TILING_OPTIMAL`, each with different alignment requirements
and performance trade-offs.
In some API layering use cases such as D3D12, it is beneficial to be able to
control the alignment, since certain alignments for placed resources are
guaranteed to be supported, and emulating that expectation requires
unnecessary padding of allocations.

`VkImageAlignmentControlCreateInfoMESA` can be chained to
`VkImageCreateInfo`, requesting that the alignment is no more than the
provided alignment.
If the requested alignment is not supported for a given
`VkImageCreateInfo`, a larger alignment may be returned.

While something similar could be achieved with
``VK_EXT_image_drm_format_modifier`` in theory, this is not the
intended way to use that extension.
Format modifiers are generally used for externally shareable images, and
would not be platform portable.
It is also a cumbersome API to use just to lower the alignment.

### Version History

  * Revision 1, 2024-04-05 (Hans-Kristian Arntzen)
  ** Initial specification
