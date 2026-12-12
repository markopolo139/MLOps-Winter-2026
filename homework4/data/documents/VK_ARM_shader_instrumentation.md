# VK_ARM_shader_instrumentation

## Registry Metadata
- **Extension Name:** VK_ARM_shader_instrumentation
- **Extension Number:** 608
- **Type:** device
- **Author / Vendor:** ARM
- **Contact:** Jan-Harald Fredriksen @janharaldfredriksen-arm
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (7):** VkPhysicalDeviceShaderInstrumentationFeaturesARM, VkPhysicalDeviceShaderInstrumentationPropertiesARM, VkShaderInstrumentationCreateInfoARM, VkShaderInstrumentationMetricDescriptionARM, VkShaderInstrumentationMetricDataHeaderARM, VkShaderInstrumentationARM, VkShaderInstrumentationValuesFlagsARM
- **Introduced Commands (7):** vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM, vkCreateShaderInstrumentationARM, vkDestroyShaderInstrumentationARM, vkCmdBeginShaderInstrumentationARM, vkCmdEndShaderInstrumentationARM, vkGetShaderInstrumentationValuesARM, vkClearShaderInstrumentationMetricsARM
- **Introduced Enums / Constants (9):** VK_ARM_SHADER_INSTRUMENTATION_SPEC_VERSION, VK_ARM_SHADER_INSTRUMENTATION_EXTENSION_NAME, VK_OBJECT_TYPE_SHADER_INSTRUMENTATION_ARM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_INSTRUMENTATION_FEATURES_ARM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_INSTRUMENTATION_PROPERTIES_ARM, VK_STRUCTURE_TYPE_SHADER_INSTRUMENTATION_CREATE_INFO_ARM, VK_STRUCTURE_TYPE_SHADER_INSTRUMENTATION_METRIC_DESCRIPTION_ARM, VK_PIPELINE_CREATE_2_INSTRUMENT_SHADERS_BIT_ARM, VK_SHADER_CREATE_INSTRUMENT_SHADER_BIT_ARM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-02-26
*IP Status*::
    No known IP claims.
*Contributors*::
  - Embla Flatlandsmo, Arm Ltd.
  - Jan-Harald Fredriksen, Arm Ltd.
  - Mikel Garai, Arm Ltd.
  - Peter Harris, Arm Ltd.
  - Ting Wei, Arm Ltd.
  - Torbjörn Nilsson, Arm Ltd.

### Description

This extension provides the ability to instrument shaders and capture
performance metrics per shader type from commands executed by a queue.

### Version History

  * Revision 1, 2026-02-26 (Embla Flatlandsmo, Jan-Harald Fredriksen)
  ** Initial draft.
