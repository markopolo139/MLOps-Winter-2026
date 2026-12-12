# VK_QCOM_cooperative_matrix_conversion

## Registry Metadata
- **Extension Name:** VK_QCOM_cooperative_matrix_conversion
- **Extension Number:** 173
- **Type:** device
- **Author / Vendor:** QCOM
- **Contact:** Matthew Netsch @mnetsch
- **Platform:** cross-platform
- **Depends On:** VK_KHR_cooperative_matrix
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceCooperativeMatrixConversionFeaturesQCOM
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_QCOM_COOPERATIVE_MATRIX_CONVERSION_SPEC_VERSION, VK_QCOM_COOPERATIVE_MATRIX_CONVERSION_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COOPERATIVE_MATRIX_CONVERSION_FEATURES_QCOM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-01-28
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/qcom/GLSL_QCOM_cooperative_matrix_conversion.txt[`GLSL_QCOM_cooperative_matrix_conversion`]
*Contributors*::
  - Matthew Netsch, Qualcomm Technologies, Inc
  - Elina Kamenetskaya, Qualcomm Technologies, Inc
  - Alex Bourd, Qualcomm Technologies, Inc
  - Ruihao Zhang, Qualcomm Technologies, Inc
  - Wooyoung Kim, Qualcomm Technologies, Inc

### Description

This extension adds support for new SPIR-V shader instructions that allow
loading and storing a cooperative matrix without needing to stage through
shared memory and to allow bit casting arrays.

These instructions are defined by the
{spirv}/QCOM/SPV_QCOM_cooperative_matrix_conversion.html[`SPV_QCOM_cooperative_matrix_conversion`]
SPIR-V extension and can be used with the
{GLSLregistry}/qcom/GLSL_QCOM_cooperative_matrix_conversion.txt[`GLSL_QCOM_cooperative_matrix_conversion`]
GLSL extension.

### New SPIR-V Capabilities

  * CooperativeMatrixConversionQCOM

### Version History

  * Revision 1, 2026-01-28 (Matthew Netsch)
  ** Initial draft
