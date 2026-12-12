# VK_NV_fragment_coverage_to_color

## Registry Metadata
- **Extension Name:** VK_NV_fragment_coverage_to_color
- **Extension Number:** 150
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkPipelineCoverageToColorStateCreateFlagsNV, VkPipelineCoverageToColorStateCreateInfoNV
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_NV_FRAGMENT_COVERAGE_TO_COLOR_SPEC_VERSION, VK_NV_FRAGMENT_COVERAGE_TO_COLOR_EXTENSION_NAME, VK_STRUCTURE_TYPE_PIPELINE_COVERAGE_TO_COLOR_STATE_CREATE_INFO_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-05-21
*Contributors*::
  - Jeff Bolz, NVIDIA

### Description

This extension allows the fragment coverage value, represented as an integer
bitmask, to be substituted for a color output being written to a
single-component color attachment with integer components (e.g.
`VK_FORMAT_R8_UINT`).
The functionality provided by this extension is different from simply
writing the `SampleMask` fragment shader output, in that the coverage
value written to the framebuffer is taken after stencil test and depth test,
as well as after fragment operations such as alpha-to-coverage.

This functionality may be useful for deferred rendering algorithms, where
the second pass needs to know which samples belong to which original
fragments.

### Version History

  * Revision 1, 2017-05-21 (Jeff Bolz)
  ** Internal revisions
