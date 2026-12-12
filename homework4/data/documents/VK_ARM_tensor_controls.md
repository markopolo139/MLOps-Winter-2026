# VK_ARM_tensor_controls

## Registry Metadata
- **Extension Name:** VK_ARM_tensor_controls
- **Extension Number:** 566
- **Type:** device
- **Author / Vendor:** Arm
- **Contact:** Kevin Petit @kevinpetit
- **Platform:** cross-platform
- **Depends On:** VK_ARM_tensors
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkTensorRollingBackingCreateInfoARM, VkTensorExplicitTilingFormatPropertiesARM
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (10):** VK_ARM_TENSOR_CONTROLS_SPEC_VERSION, VK_ARM_TENSOR_CONTROLS_EXTENSION_NAME, VK_STRUCTURE_TYPE_TENSOR_EXPLICIT_TILING_FORMAT_PROPERTIES_ARM, VK_STRUCTURE_TYPE_TENSOR_ROLLING_BACKING_CREATE_INFO_ARM, VK_TENSOR_TILING_BRICK_16_WIDE_ARM, VK_TENSOR_TILING_BRICK_8_WIDE_ARM, VK_TENSOR_TILING_BRICK_4_WIDE_ARM, VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_ARM, VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_64K_ARM, VK_MAX_TENSOR_CREATE_INFO_ROLLING_BACKING_WRAP_COUNT_ARM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-06-17
*Interactions and External Dependencies*::
    None
*IP Status*::
    No known IP claims.
*Contributors*::
  - Kévin Petit, Arm Ltd.
  - Emma Lynn Mulier (Ben Yossef), Arm Ltd.
  - Oualid Khelifi, Arm Ltd.
  - Matteo Martincigh, Arm Ltd.
  - Matt Wash, Arm Ltd.
  - Einar Hov, Arm Ltd.

### Description

This extension adds support for a few tensor features supported on Arm
hardware.

### New SPIR-V Capabilities

None.

### Issues

None.

### Version History

  * Revision 1, 2026-06-17 (Kévin Petit)
  ** Initial revision
