# VK_EXT_sampler_filter_minmax

## Registry Metadata
- **Extension Name:** VK_EXT_sampler_filter_minmax
- **Extension Number:** 131
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_2
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkSamplerReductionModeEXT, VkSamplerReductionModeCreateInfoEXT, VkPhysicalDeviceSamplerFilterMinmaxPropertiesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (8):** VK_EXT_SAMPLER_FILTER_MINMAX_SPEC_VERSION, VK_EXT_SAMPLER_FILTER_MINMAX_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SAMPLER_FILTER_MINMAX_PROPERTIES_EXT, VK_STRUCTURE_TYPE_SAMPLER_REDUCTION_MODE_CREATE_INFO_EXT, VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_MINMAX_BIT_EXT, VK_SAMPLER_REDUCTION_MODE_WEIGHTED_AVERAGE_EXT, VK_SAMPLER_REDUCTION_MODE_MIN_EXT, VK_SAMPLER_REDUCTION_MODE_MAX_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-05-19
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jeff Bolz, NVIDIA
  - Piers Daniell, NVIDIA

### Description

In unextended Vulkan, minification and magnification filters such as LINEAR
allow sampled image lookups to return a filtered texel value produced by
computing a weighted average of a collection of texels in the neighborhood
of the texture coordinate provided.

This extension provides a new sampler parameter which allows applications to
produce a filtered texel value by computing a component-wise minimum (MIN)
or maximum (MAX) of the texels that would normally be averaged.
The reduction mode is orthogonal to the minification and magnification
filter parameters.
The filter parameters are used to identify the set of texels used to produce
a final filtered value; the reduction mode identifies how these texels are
combined.

### Promotion to Vulkan 1.2

All functionality in this extension is included in core Vulkan 1.2, with the
EXT suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 2, 2017-05-19 (Piers Daniell)
  ** Renamed to EXT

  * Revision 1, 2017-03-25 (Jeff Bolz)
  ** Internal revisions
