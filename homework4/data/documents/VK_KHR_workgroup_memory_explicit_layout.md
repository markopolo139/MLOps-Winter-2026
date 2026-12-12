# VK_KHR_workgroup_memory_explicit_layout

## Registry Metadata
- **Extension Name:** VK_KHR_workgroup_memory_explicit_layout
- **Extension Number:** 337
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Caio Marcelo de Oliveira Filho @cmarcelo
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceWorkgroupMemoryExplicitLayoutFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_WORKGROUP_MEMORY_EXPLICIT_LAYOUT_SPEC_VERSION, VK_KHR_WORKGROUP_MEMORY_EXPLICIT_LAYOUT_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_WORKGROUP_MEMORY_EXPLICIT_LAYOUT_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2020-06-01
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/ext/GL_EXT_shared_memory_block.txt[`GL_EXT_shared_memory_block`]
*Contributors*::
  - Caio Marcelo de Oliveira Filho, Intel
  - Jeff Bolz, NVIDIA
  - Graeme Leese, Broadcom
  - Faith Ekstrand, Intel
  - Daniel Koch, NVIDIA

### Description

This extension adds Vulkan support for the
{spirv}/KHR/SPV_KHR_workgroup_memory_explicit_layout.html[`SPV_KHR_workgroup_memory_explicit_layout`]
SPIR-V extension, which allows shaders to explicitly define the layout of
`Workgroup` storage class memory and create aliases between variables
from that storage class in a compute shader.

The aliasing feature allows different "`views`" on the same data, so the
shader can bulk copy data from another storage class using one type (e.g. an
array of large vectors), and then use the data with a more specific type.
It also enables reducing the amount of workgroup memory consumed by allowing
the shader to alias data whose lifetimes do not overlap.

The explicit layout support and some form of aliasing is also required for
layering OpenCL on top of Vulkan.

### New SPIR-V Capabilities

  * <<spirvenv-capabilities-table-WorkgroupMemoryExplicitLayoutKHR,
    `WorkgroupMemoryExplicitLayoutKHR`>>
  * <<spirvenv-capabilities-table-WorkgroupMemoryExplicitLayout8BitAccessKHR,
    `WorkgroupMemoryExplicitLayout8BitAccessKHR`>>
  * <<spirvenv-capabilities-table-WorkgroupMemoryExplicitLayout16BitAccessKHR,
    `WorkgroupMemoryExplicitLayout16BitAccessKHR`>>

### Version History

  * Revision 1, 2020-06-01 (Caio Marcelo de Oliveira Filho)
  ** Initial version
