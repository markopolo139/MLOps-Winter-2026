# VK_ARM_cooperative_matrix_layouts

## Registry Metadata
- **Extension Name:** VK_ARM_cooperative_matrix_layouts
- **Extension Number:** 671
- **Type:** device
- **Author / Vendor:** ARM
- **Contact:** Kevin Petit @kevinpetit
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDeviceCooperativeMatrixLayoutsFeaturesARM
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_ARM_COOPERATIVE_MATRIX_LAYOUTS_SPEC_VERSION, VK_ARM_COOPERATIVE_MATRIX_LAYOUTS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COOPERATIVE_MATRIX_LAYOUTS_FEATURES_ARM

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-07-29
*Interactions and External Dependencies*::
  - This extension requires
    {spirv}/ARM/SPV_ARM_cooperative_matrix_layouts.html[`SPV_ARM_cooperative_matrix_layouts`]
  - This extension provides API support for
    {GLSLregistry}/ext/GL_ARM_cooperative_matrix_layouts.txt[`GL_ARM_cooperative_matrix_layouts`]
*IP Status*::
    No known IP claims.
*Contributors*::
  - Kévin Petit, Arm Ltd.
  - Jan-Harald Fredriksen, Arm Ltd.

### Description

This extension allows the use of Arm-specific cooperative matrix memory
layouts introduced by `SPV_ARM_cooperative_matrix_layouts`.

### New SPIR-V Capabilities

  * <<spirvenv-capabilities-table-CooperativeMatrixLayoutsARM,
    `CooperativeMatrixLayoutsARM`>>

### Issues

None.

### Version History

  * Revision 1, 2026-07-29 (Kévin Petit)
  ** Initial revision
