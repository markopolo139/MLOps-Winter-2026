# VK_QCOM_queue_perf_hint

## Registry Metadata
- **Extension Name:** VK_QCOM_queue_perf_hint
- **Extension Number:** 303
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
- **Introduced Types / Structs (4):** VkPerfHintTypeQCOM, VkPerfHintInfoQCOM, VkPhysicalDeviceQueuePerfHintFeaturesQCOM, VkPhysicalDeviceQueuePerfHintPropertiesQCOM
- **Introduced Commands (1):** vkQueueSetPerfHintQCOM
- **Introduced Enums / Constants (5):** VK_QCOM_QUEUE_PERF_HINT_SPEC_VERSION, VK_QCOM_QUEUE_PERF_HINT_EXTENSION_NAME, VK_STRUCTURE_TYPE_PERF_HINT_INFO_QCOM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_QUEUE_PERF_HINT_FEATURES_QCOM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_QUEUE_PERF_HINT_PROPERTIES_QCOM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-02-26
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - Interacts with ``VK_KHR_internally_synchronized_queues``
*Contributors*::
  - Matthew Netsch, Qualcomm Technologies, Inc

### Description

This extension exposes power constraints to the application, allowing it to
provide hints for influencing the device's clock frequency.

These hints are `VkQueue` state and are persistent across the life of
the queue until the app updates or removes the constraint.
The kernel combines the constraints across the active queues from all
processes to determine the actual clock frequency levels.

### Issues

None.

### Version History

  * Revision 1, 2026-02-26 (Matthew Netsch)
