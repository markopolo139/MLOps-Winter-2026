# VK_ARM_data_graph_instruction_set_tosa

## Registry Metadata
- **Extension Name:** VK_ARM_data_graph_instruction_set_tosa
- **Extension Number:** 509
- **Type:** device
- **Author / Vendor:** ARM
- **Contact:** Kevin Petit @kpet
- **Platform:** cross-platform
- **Depends On:** VK_ARM_data_graph
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (5):** VkDataGraphTOSAQualityFlagBitsARM, VkDataGraphTOSAQualityFlagsARM, VkDataGraphTOSALevelARM, VkDataGraphTOSANameQualityARM, VkQueueFamilyDataGraphTOSAPropertiesARM
- **Introduced Commands (1):** vkGetPhysicalDeviceQueueFamilyDataGraphEngineOperationPropertiesARM
- **Introduced Enums / Constants (4):** VK_ARM_DATA_GRAPH_INSTRUCTION_SET_TOSA_SPEC_VERSION, VK_ARM_DATA_GRAPH_INSTRUCTION_SET_TOSA_EXTENSION_NAME, VK_STRUCTURE_TYPE_QUEUE_FAMILY_DATA_GRAPH_TOSA_PROPERTIES_ARM, VK_MAX_DATA_GRAPH_TOSA_NAME_SIZE_ARM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-03-30
*Interactions and External Dependencies*::
  - This extension requires {spirvregistry}/extended/TOSA.001000.1.html[the
    TOSA SPIR-V 001000.1 extended instruction set]
*IP Status*::
    No known IP claims.
*Contributors*::
  - Kévin Petit, Arm Ltd.

### Description

This extensions adds support for the `TOSA.001000.1` extended instruction
set for use in data graphs as defined by `VK_ARM_data_graph.`
It also adds detailed queries to report the TOSA profiles, levels, and
extensions that are supported along with the quality of the implementation
(e.g. accelerated, experimental, deprecated, etc).

### New SPIR-V Capabilities

None.

### Issues

None.

### Version History

  * Revision 1, 2026-03-30 (Kévin Petit)
  ** Initial revision
