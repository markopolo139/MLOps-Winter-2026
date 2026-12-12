# VK_KHR_maintenance12

## Registry Metadata
- **Extension Name:** VK_KHR_maintenance12
- **Extension Number:** 681
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Mike Blumenkrantz @zmike
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (2):** VkPhysicalDeviceMaintenance12FeaturesKHR, VkPhysicalDeviceMaintenance12PropertiesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_KHR_MAINTENANCE_12_SPEC_VERSION, VK_KHR_MAINTENANCE_12_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MAINTENANCE_12_FEATURES_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MAINTENANCE_12_PROPERTIES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-03-25
*Interactions and External Dependencies*::

*Contributors*::
  - Mike Blumenkrantz, Valve
  - Jeff Bolz, NVIDIA
  - Daniel Story, Nintendo
  - Spencer Fricke, LunarG
  - Tobias Hector, AMD

### Description

`VK_KHR_maintenance12` adds a collection of minor features, none of
which would warrant an entire extension of their own.

The new features are as follows:

  * Non-uniform indexing of values within a variable with a
    `PushConstant` storage class.
  * Single-aspected depth/stencil blits and resolves
  * A dedicated limit for input attachment indices
  * `VkDeviceQueueCreateInfo`::`pQueuePriorities` can be `NULL`

### Issues

None.

### Version History

  * Revision 1, 2026-03-25 (Mike Blumenkrantz)
  ** Initial revision
