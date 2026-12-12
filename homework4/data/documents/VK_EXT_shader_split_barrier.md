# VK_EXT_shader_split_barrier

## Registry Metadata
- **Extension Name:** VK_EXT_shader_split_barrier
- **Extension Number:** 306
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Matthew Netsch @mnetsch
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (2):** VkPhysicalDeviceShaderSplitBarrierFeaturesEXT, VkPhysicalDeviceShaderSplitBarrierPropertiesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_SHADER_SPLIT_BARRIER_SPEC_VERSION, VK_EXT_SHADER_SPLIT_BARRIER_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_SPLIT_BARRIER_FEATURES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_SPLIT_BARRIER_PROPERTIES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-05-08
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/ext/GLSL_EXT_split_barrier.txt[`GLSL_EXT_split_barrier`]

*Contributors*::
  - Matthew Netsch, Qualcomm Technologies, Inc.
  - Elina Kamenetskaya, Qualcomm Technologies, Inc.
  - Wooyoung Kim, Qualcomm Technologies, Inc.
  - John Li, Qualcomm Technologies, Inc.
  - Jeff Bolz, Nvidia
  - Ben Ashbaugh, Intel

### Description

This extension splits `OpControlBarrier` by exposing two new barrier
operations with
{spirv}/EXT/SPV_EXT_split_barrier.html[`SPV_EXT_split_barrier`]:

  * `OpControlBarrierArriveEXT` - notifies that invocation has arrived
    here
  * `OpControlBarrierWaitEXT` - waits on all invocations before
    proceeding execution

In the Vulkan context, this allows apps to synchronize Subgroup execution
flow within a Workgroup without requiring all Subgroups to wait at the
arrival condition before proceeding to execute independent work.
It also permits synchronizing memory access like other control barriers.

### Version History

  * Revision 1, 2026-05-08 (Matthew Netsch)
  ** Initial version
