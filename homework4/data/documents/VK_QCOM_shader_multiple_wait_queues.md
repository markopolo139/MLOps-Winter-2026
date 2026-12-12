# VK_QCOM_shader_multiple_wait_queues

## Registry Metadata
- **Extension Name:** VK_QCOM_shader_multiple_wait_queues
- **Extension Number:** 305
- **Type:** device
- **Author / Vendor:** QCOM
- **Contact:** Matthew Netsch @mnetsch
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkPhysicalDeviceShaderMultipleWaitQueuesFeaturesQCOM, VkPhysicalDeviceShaderMultipleWaitQueuesPropertiesQCOM
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_QCOM_SHADER_MULTIPLE_WAIT_QUEUES_SPEC_VERSION, VK_QCOM_SHADER_MULTIPLE_WAIT_QUEUES_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_MULTIPLE_WAIT_QUEUES_FEATURES_QCOM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_MULTIPLE_WAIT_QUEUES_PROPERTIES_QCOM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-05-04
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/qcom/GLSL_QCOM_multiple_wait_queues.txt[`GLSL_QCOM_multiple_wait_queues`]

*Contributors*::
  - Matthew Netsch, Qualcomm Technologies, Inc.
  - Elina Kamenetskaya, Qualcomm Technologies, Inc.
  - Wooyoung Kim, Qualcomm Technologies, Inc.

### Description

This extension adds a new loop control hint to the SPIR-V execution
environment, instructing the compiler that it should use multiple wait
queues to optimize a loop.

This can improve performance for loops that have high latency instructions
such as for ``VK_KHR_cooperative_matrix`` operations, by allowing the
compiler to issue instructions for future iterations while waiting for the
current iteration to complete.

### Version History

  * Revision 1, 2026-05-04 (Matthew Netsch)
