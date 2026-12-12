# VK_QCOM_filter_cubic_weights

## Registry Metadata
- **Extension Name:** VK_QCOM_filter_cubic_weights
- **Extension Number:** 520
- **Type:** device
- **Author / Vendor:** QCOM
- **Contact:** Matthew Netsch @mnetsch
- **Platform:** cross-platform
- **Depends On:** VK_EXT_filter_cubic
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (4):** VkPhysicalDeviceCubicWeightsFeaturesQCOM, VkSamplerCubicWeightsCreateInfoQCOM, VkBlitImageCubicWeightsInfoQCOM, VkCubicFilterWeightsQCOM
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_QCOM_FILTER_CUBIC_WEIGHTS_SPEC_VERSION, VK_QCOM_FILTER_CUBIC_WEIGHTS_EXTENSION_NAME, VK_STRUCTURE_TYPE_SAMPLER_CUBIC_WEIGHTS_CREATE_INFO_QCOM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_CUBIC_WEIGHTS_FEATURES_QCOM, VK_STRUCTURE_TYPE_BLIT_IMAGE_CUBIC_WEIGHTS_INFO_QCOM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-06-23
*Contributors*::
  - Jeff Leger, Qualcomm Technologies, Inc.
  - Jonathan Wicks, Qualcomm Technologies, Inc.

### Description

This extension extends cubic filtering by adding the ability to select a set
of weights.
Without this extension, the weights used in cubic filtering are limited to
those corresponding to a Catmull-Rom spline.
This extension adds support for 3 additional spline weights.

This extension adds a new structure that can be added to the `pNext`
chain of `VkSamplerCreateInfo` that can be used to specify which set of
cubic weights are used in cubic filtering.
A similar structure can be added to the `pNext` chain of
`VkBlitImageInfo2` to specify cubic weights used in a blit operation.

With this extension weights corresponding to the following additional
splines can be selected for cubic filtered sampling and blits:

  * Zero Tangent Cardinal
  * B-Spline
  * Mitchell-Netravali

### Version History

  * Revision 1, 2023-06-23 (jleger)
  ** Initial version
