# VK_NV_application_driver_state

## Registry Metadata
- **Extension Name:** VK_NV_application_driver_state
- **Extension Number:** 433
- **Type:** instance
- **Author / Vendor:** NV
- **Contact:** Sourav Parmar @souravpNV
- **Platform:** cross-platform
- **Depends On:** VK_VERSION_1_2+(VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkPhysicalDeviceApplicationDriverStateFeaturesNV, VkPhysicalDeviceApplicationDriverStatePropertiesNV, VkApplicationDriverStateRestoreInfoNV
- **Introduced Commands (2):** vkGetApplicationDriverStateDataNV, vkRestoreApplicationDriverStateNV
- **Introduced Enums / Constants (6):** VK_NV_APPLICATION_DRIVER_STATE_SPEC_VERSION, VK_NV_APPLICATION_DRIVER_STATE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_APPLICATION_DRIVER_STATE_FEATURES_NV, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_APPLICATION_DRIVER_STATE_PROPERTIES_NV, VK_STRUCTURE_TYPE_APPLICATION_DRIVER_STATE_RESTORE_INFO_NV, VK_ERROR_INCOMPATIBLE_APPLICATION_DRIVER_STATE_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-04-17
*IP Status*::
    No known IP claims.
*Contributors*::
  - Aurelio Reis, NVIDIA
  - Lionel Duc, NVIDIA
  - Piers Daniell, NVIDIA
  - Sourav Parmar, NVIDIA

### Description

Modern graphics drivers employ adaptive compilation heuristics, tuning
databases (e.g. "profiles"), and runtime caches that evolve over time or
differ across systems.
While these mechanisms improve performance, they complicate capture/replay
workflows: a replayed frame may produce different shaders or performance
profiles than the original run, even when API calls are identical.

This extension introduces the ability for a Vulkan implementation to capture
and restore an application-specific driver state blob.
The blob is opaque and driver-internal, representing state that influences
pipeline compilation, shader optimization, caching, and runtime heuristics.

State is captured per-physical-device via
`vkGetApplicationDriverStateDataNV`, and restored per-physical-device
via `vkRestoreApplicationDriverStateNV` before device creation.
Compatibility is determined by comparing the `driverStateCompatUUID`
from `VkPhysicalDeviceApplicationDriverStatePropertiesNV.`

The intent is to let capture/replay tools reproduce the same driver-side
behavior observed during a recorded run, increasing replay determinism and
performance consistency.

### Version History

  * Revision 1, 2026-04-06 (Sourav Parmar)
  ** Initial revision
