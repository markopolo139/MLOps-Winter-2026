# VK_INTEL_performance_query

## Registry Metadata
- **Extension Name:** VK_INTEL_performance_query
- **Extension Number:** 211
- **Type:** device
- **Author / Vendor:** INTEL
- **Contact:** Lionel Landwerlin @llandwerlin
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (15):** VkPerformanceConfigurationTypeINTEL, VkQueryPoolSamplingModeINTEL, VkPerformanceOverrideTypeINTEL, VkPerformanceParameterTypeINTEL, VkPerformanceValueTypeINTEL, VkPerformanceValueDataINTEL, VkPerformanceValueINTEL, VkInitializePerformanceApiInfoINTEL, VkQueryPoolCreateInfoINTEL, VkQueryPoolPerformanceQueryCreateInfoINTEL, VkPerformanceMarkerInfoINTEL, VkPerformanceStreamMarkerInfoINTEL, VkPerformanceOverrideInfoINTEL, VkPerformanceConfigurationAcquireInfoINTEL, VkPerformanceConfigurationINTEL
- **Introduced Commands (9):** vkInitializePerformanceApiINTEL, vkUninitializePerformanceApiINTEL, vkCmdSetPerformanceMarkerINTEL, vkCmdSetPerformanceStreamMarkerINTEL, vkCmdSetPerformanceOverrideINTEL, vkAcquirePerformanceConfigurationINTEL, vkReleasePerformanceConfigurationINTEL, vkQueueSetPerformanceConfigurationINTEL, vkGetPerformanceParameterINTEL
- **Introduced Enums / Constants (11):** VK_INTEL_PERFORMANCE_QUERY_SPEC_VERSION, VK_INTEL_PERFORMANCE_QUERY_EXTENSION_NAME, VK_STRUCTURE_TYPE_QUERY_POOL_PERFORMANCE_QUERY_CREATE_INFO_INTEL, VK_STRUCTURE_TYPE_QUERY_POOL_CREATE_INFO_INTEL, VK_STRUCTURE_TYPE_INITIALIZE_PERFORMANCE_API_INFO_INTEL, VK_STRUCTURE_TYPE_PERFORMANCE_MARKER_INFO_INTEL, VK_STRUCTURE_TYPE_PERFORMANCE_STREAM_MARKER_INFO_INTEL, VK_STRUCTURE_TYPE_PERFORMANCE_OVERRIDE_INFO_INTEL, VK_STRUCTURE_TYPE_PERFORMANCE_CONFIGURATION_ACQUIRE_INFO_INTEL, VK_QUERY_TYPE_PERFORMANCE_QUERY_INTEL, VK_OBJECT_TYPE_PERFORMANCE_CONFIGURATION_INTEL

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-05-16
*IP Status*::
    No known IP claims.
*Contributors*::
  - Lionel Landwerlin, Intel
  - Piotr Maciejewski, Intel

### Description

This extension allows an application to capture performance data to be
interpreted by an external application or library.

Such a library is available at : https://github.com/intel/metrics-discovery

Performance analysis tools such as
link:++https://www.intel.com/content/www/us/en/developer/tools/graphics-performance-analyzers/overview.html++[Graphics
Performance Analyzers] make use of this extension and the metrics-discovery
library to present the data in a human readable way.

### Example Code

VkDevice device;

VkQueue queue;

VkInitializePerformanceApiInfoINTEL performanceApiInfoIntel = {
  VK_STRUCTURE_TYPE_INITIALIZE_PERFORMANCE_API_INFO_INTEL,
  NULL,
  NULL
};

vkInitializePerformanceApiINTEL(
  device,
  &performanceApiInfoIntel);

VkQueryPoolPerformanceQueryCreateInfoINTEL queryPoolIntel = {
  VK_STRUCTURE_TYPE_QUERY_POOL_CREATE_INFO_INTEL,
  NULL,
  VK_QUERY_POOL_SAMPLING_MODE_MANUAL_INTEL,
};

VkQueryPoolCreateInfo queryPoolCreateInfo = {
  VK_STRUCTURE_TYPE_QUERY_POOL_CREATE_INFO,
  &queryPoolIntel,
  0,
  VK_QUERY_TYPE_PERFORMANCE_QUERY_INTEL,
  1,
  0
};

VkQueryPool queryPool;

VkResult result = vkCreateQueryPool(
  device,
  &queryPoolCreateInfo,
  NULL,
  &queryPool);

assert(VK_SUCCESS == result);

VkCommandBuffer commandBuffer;

VkCommandBufferBeginInfo commandBufferBeginInfo = {
  VK_STRUCTURE_TYPE_COMMAND_BUFFER_BEGIN_INFO,
  NULL,
  VK_COMMAND_BUFFER_USAGE_ONE_TIME_SUBMIT_BIT,
  NULL
};

result = vkBeginCommandBuffer(commandBuffer, &commandBufferBeginInfo);

assert(VK_SUCCESS == result);

vkCmdResetQueryPool(
  commandBuffer,
  queryPool,
  0,
  1);

vkCmdBeginQuery(
  commandBuffer,
  queryPool,
  0,
  0);

vkCmdPipelineBarrier(commandBuffer,
  VK_PIPELINE_STAGE_BOTTOM_OF_PIPE_BIT,
  VK_PIPELINE_STAGE_BOTTOM_OF_PIPE_BIT,
  0,
  0,
  NULL,
  0,
  NULL,
  0,
  NULL);

vkCmdEndQuery(
  commandBuffer,
  queryPool,
  0);

result = vkEndCommandBuffer(commandBuffer);

assert(VK_SUCCESS == result);

VkPerformanceConfigurationAcquireInfoINTEL performanceConfigurationAcquireInfo = {
  VK_STRUCTURE_TYPE_PERFORMANCE_CONFIGURATION_ACQUIRE_INFO_INTEL,
  NULL,
  VK_PERFORMANCE_CONFIGURATION_TYPE_COMMAND_QUEUE_METRICS_DISCOVERY_ACTIVATED_INTEL
};

VkPerformanceConfigurationINTEL performanceConfigurationIntel;

result = vkAcquirePerformanceConfigurationINTEL(
  device,
  &performanceConfigurationAcquireInfo,
  &performanceConfigurationIntel);

vkQueueSetPerformanceConfigurationINTEL(queue, performanceConfigurationIntel);

assert(VK_SUCCESS == result);

result = vkReleasePerformanceConfigurationINTEL(
  device,
  performanceConfigurationIntel);

assert(VK_SUCCESS == result);

result = vkGetQueryPoolResults(
  device,
  queryPool,
  0, 1, QueryReportSize,
  data, QueryReportSize, 0);

assert(VK_SUCCESS == result);

### Version History

  * Revision 2, 2020-03-06 (Lionel Landwerlin)
  ** Rename VkQueryPoolCreateInfoINTEL in
     VkQueryPoolPerformanceQueryCreateInfoINTEL

  * Revision 1, 2018-05-16 (Lionel Landwerlin)
  ** Initial revision
