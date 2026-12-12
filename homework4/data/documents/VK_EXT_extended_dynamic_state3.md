# VK_EXT_extended_dynamic_state3

## Registry Metadata
- **Extension Name:** VK_EXT_extended_dynamic_state3
- **Extension Number:** 456
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Piers Daniell @pdaniell-nv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (4):** VkPhysicalDeviceExtendedDynamicState3FeaturesEXT, VkPhysicalDeviceExtendedDynamicState3PropertiesEXT, VkColorBlendEquationEXT, VkColorBlendAdvancedEXT
- **Introduced Commands (31):** vkCmdSetDepthClampEnableEXT, vkCmdSetPolygonModeEXT, vkCmdSetRasterizationSamplesEXT, vkCmdSetSampleMaskEXT, vkCmdSetAlphaToCoverageEnableEXT, vkCmdSetAlphaToOneEnableEXT, vkCmdSetLogicOpEnableEXT, vkCmdSetColorBlendEnableEXT, vkCmdSetColorBlendEquationEXT, vkCmdSetColorWriteMaskEXT, vkCmdSetTessellationDomainOriginEXT, vkCmdSetRasterizationStreamEXT, vkCmdSetConservativeRasterizationModeEXT, vkCmdSetExtraPrimitiveOverestimationSizeEXT, vkCmdSetDepthClipEnableEXT, vkCmdSetSampleLocationsEnableEXT, vkCmdSetColorBlendAdvancedEXT, vkCmdSetProvokingVertexModeEXT, vkCmdSetLineRasterizationModeEXT, vkCmdSetLineStippleEnableEXT, vkCmdSetDepthClipNegativeOneToOneEXT, vkCmdSetViewportWScalingEnableNV, vkCmdSetViewportSwizzleNV, vkCmdSetCoverageToColorEnableNV, vkCmdSetCoverageToColorLocationNV, vkCmdSetCoverageModulationModeNV, vkCmdSetCoverageModulationTableEnableNV, vkCmdSetCoverageModulationTableNV, vkCmdSetShadingRateImageEnableNV, vkCmdSetRepresentativeFragmentTestEnableNV, vkCmdSetCoverageReductionModeNV
- **Introduced Enums / Constants (35):** VK_EXT_EXTENDED_DYNAMIC_STATE_3_SPEC_VERSION, VK_EXT_EXTENDED_DYNAMIC_STATE_3_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTENDED_DYNAMIC_STATE_3_FEATURES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTENDED_DYNAMIC_STATE_3_PROPERTIES_EXT, VK_DYNAMIC_STATE_DEPTH_CLAMP_ENABLE_EXT, VK_DYNAMIC_STATE_POLYGON_MODE_EXT, VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT, VK_DYNAMIC_STATE_SAMPLE_MASK_EXT, VK_DYNAMIC_STATE_ALPHA_TO_COVERAGE_ENABLE_EXT, VK_DYNAMIC_STATE_ALPHA_TO_ONE_ENABLE_EXT, VK_DYNAMIC_STATE_LOGIC_OP_ENABLE_EXT, VK_DYNAMIC_STATE_COLOR_BLEND_ENABLE_EXT, VK_DYNAMIC_STATE_COLOR_BLEND_EQUATION_EXT, VK_DYNAMIC_STATE_COLOR_WRITE_MASK_EXT, VK_DYNAMIC_STATE_TESSELLATION_DOMAIN_ORIGIN_EXT, VK_DYNAMIC_STATE_RASTERIZATION_STREAM_EXT, VK_DYNAMIC_STATE_CONSERVATIVE_RASTERIZATION_MODE_EXT, VK_DYNAMIC_STATE_EXTRA_PRIMITIVE_OVERESTIMATION_SIZE_EXT, VK_DYNAMIC_STATE_DEPTH_CLIP_ENABLE_EXT, VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_ENABLE_EXT, VK_DYNAMIC_STATE_COLOR_BLEND_ADVANCED_EXT, VK_DYNAMIC_STATE_PROVOKING_VERTEX_MODE_EXT, VK_DYNAMIC_STATE_LINE_RASTERIZATION_MODE_EXT, VK_DYNAMIC_STATE_LINE_STIPPLE_ENABLE_EXT, VK_DYNAMIC_STATE_DEPTH_CLIP_NEGATIVE_ONE_TO_ONE_EXT, VK_DYNAMIC_STATE_VIEWPORT_W_SCALING_ENABLE_NV, VK_DYNAMIC_STATE_VIEWPORT_SWIZZLE_NV, VK_DYNAMIC_STATE_COVERAGE_TO_COLOR_ENABLE_NV, VK_DYNAMIC_STATE_COVERAGE_TO_COLOR_LOCATION_NV, VK_DYNAMIC_STATE_COVERAGE_MODULATION_MODE_NV, VK_DYNAMIC_STATE_COVERAGE_MODULATION_TABLE_ENABLE_NV, VK_DYNAMIC_STATE_COVERAGE_MODULATION_TABLE_NV, VK_DYNAMIC_STATE_SHADING_RATE_IMAGE_ENABLE_NV, VK_DYNAMIC_STATE_REPRESENTATIVE_FRAGMENT_TEST_ENABLE_NV, VK_DYNAMIC_STATE_COVERAGE_REDUCTION_MODE_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-09-02
*IP Status*::
    No known IP claims.
*Contributors*::
  - Daniel Story, Nintendo
  - Jamie Madill, Google
  - Jan-Harald Fredriksen, Arm
  - Faith Ekstrand, Collabora
  - Mike Blumenkrantz, Valve
  - Ricardo Garcia, Igalia
  - Samuel Pitoiset, Valve
  - Shahbaz Youssefi, Google
  - Stu Smith, AMD
  - Tapani Pälli, Intel

### Description

This extension adds almost all of the remaining pipeline state as dynamic
state to help applications further reduce the number of monolithic pipelines
they need to create and bind.

### Issues

1) What about the VkPipelineMultisampleStateCreateInfo state
`sampleShadingEnable` and `minSampleShading`?

`sampleShadingEnable` and `minSampleShading` are required when compiling the
fragment shader, and it is not meaningful to set them dynamically since they
always need to match the fragment shader state, so this hardware state may
as well just come from the pipeline with the fragment shader.

### Version History

  * Revision 2, 2022-07-18 (Piers Daniell)
  ** Added rasterizationSamples

  * Revision 1, 2022-05-18 (Piers Daniell)
  ** Internal revisions
