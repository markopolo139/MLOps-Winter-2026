# VK_KHR_shader_relaxed_extended_instruction

## Registry Metadata
- **Extension Name:** VK_KHR_shader_relaxed_extended_instruction
- **Extension Number:** 559
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Nathan Gauër @Keenuts
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceShaderRelaxedExtendedInstructionFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_SHADER_RELAXED_EXTENDED_INSTRUCTION_SPEC_VERSION, VK_KHR_SHADER_RELAXED_EXTENDED_INSTRUCTION_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_RELAXED_EXTENDED_INSTRUCTION_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-01-24
*IP Status*::
    No known IP claims.
*Contributors*::
  - Alan Baker, Google LLC
  - Nathan Gauër, Google LLC

### Description

This extension allows the use of the `SPV_KHR_relaxed_extended_instruction`
extension in SPIR-V shader modules.

It adds a new SPIR-V instruction, which allows some usage of forward
references in non-semantic instruction sets.
This extensions interacts with the `SPV_KHR_non_semantic_info` extension,
hence with `VK_KHR_shader_non_semantic_info`.

### Version History

  * Revision 1, 2024-01-24 (Nathan Gauër)
  ** Initial revision
