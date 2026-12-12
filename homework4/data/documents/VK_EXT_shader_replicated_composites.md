# VK_EXT_shader_replicated_composites

## Registry Metadata
- **Extension Name:** VK_EXT_shader_replicated_composites
- **Extension Number:** 565
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Kevin Petit @kpet
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderReplicatedCompositesFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_SHADER_REPLICATED_COMPOSITES_SPEC_VERSION, VK_EXT_SHADER_REPLICATED_COMPOSITES_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_REPLICATED_COMPOSITES_FEATURES_EXT

## Specification Notes

*Last Modified Date*::
    2024-02-08
*IP Status*::
    No known IP claims.
*Contributors*::
  - Kévin Petit, Arm Ltd.
  - Jeff Bolz, NVIDIA
  - Piers Daniell, NVIDIA

This extension adds support for creating composites from a single value in
SPIR-V modules, as defined by SPV_EXT_replicated_composites.

### New SPIR-V Capabilities

  * ReplicatedCompositesEXT

### Version History

  * Revision 1, 2024-02-08 (Kévin Petit)
  ** Initial revision
