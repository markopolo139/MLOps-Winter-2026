# VK_ARM_scheduling_controls

## Registry Metadata
- **Extension Name:** VK_ARM_scheduling_controls
- **Extension Number:** 418
- **Type:** device
- **Author / Vendor:** ARM
- **Contact:** Kevin Petit @kpet
- **Platform:** cross-platform
- **Depends On:** VK_ARM_shader_core_builtins
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (7):** VkDeviceQueueShaderCoreControlCreateInfoARM, VkPhysicalDeviceSchedulingControlsFeaturesARM, VkPhysicalDeviceSchedulingControlsPropertiesARM, VkPhysicalDeviceSchedulingControlsFlagsARM, VkPhysicalDeviceSchedulingControlsFlagBitsARM, VkDispatchParametersARM, VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM
- **Introduced Commands (1):** vkCmdSetDispatchParametersARM
- **Introduced Enums / Constants (7):** VK_ARM_SCHEDULING_CONTROLS_SPEC_VERSION, VK_ARM_SCHEDULING_CONTROLS_EXTENSION_NAME, VK_STRUCTURE_TYPE_DEVICE_QUEUE_SHADER_CORE_CONTROL_CREATE_INFO_ARM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SCHEDULING_CONTROLS_FEATURES_ARM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SCHEDULING_CONTROLS_PROPERTIES_ARM, VK_STRUCTURE_TYPE_DISPATCH_PARAMETERS_ARM, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SCHEDULING_CONTROLS_DISPATCH_PARAMETERS_PROPERTIES_ARM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-09-05
*Interactions and External Dependencies*::
    None
*IP Status*::
    No known IP claims.
*Contributors*::
  - Kévin Petit, Arm Ltd.
  - Jan-Harald Fredriksen, Arm Ltd.
  - Mikel Garai, Arm Ltd.

### Description

This extension exposes a collection of controls to modify the scheduling
behavior of Arm Mali devices.

### New SPIR-V Capabilities

None.

### Issues

None.

### Version History

  * Revision 2, 2025-09-05 (Kévin Petit)
  ** Add dispatch parameters controls
  *** `VK_PHYSICAL_DEVICE_SCHEDULING_CONTROLS_DISPATCH_PARAMETERS_ARM`
  *** `vkCmdSetDispatchParametersARM`
  *** `VkDispatchParametersARM`
  *** `VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM`

  * Revision 1, 2023-08-23 (Kévin Petit)
  ** Initial revision
