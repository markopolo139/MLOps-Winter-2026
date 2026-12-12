# VK_NV_per_stage_descriptor_set

## Registry Metadata
- **Extension Name:** VK_NV_per_stage_descriptor_set
- **Extension Number:** 517
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Piers Daniell @pdaniell-nv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_maintenance6,VK_VERSION_1_4
- **Promoted To:** None
- **Deprecated By:** VK_EXT_descriptor_heap
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDevicePerStageDescriptorSetFeaturesNV
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_NV_PER_STAGE_DESCRIPTOR_SET_SPEC_VERSION, VK_NV_PER_STAGE_DESCRIPTOR_SET_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PER_STAGE_DESCRIPTOR_SET_FEATURES_NV, VK_DESCRIPTOR_SET_LAYOUT_CREATE_PER_STAGE_BIT_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-10-16
*IP Status*::
    No known IP claims.
*Contributors*::
  - Daniel Story, Nintendo

### Description

This extension introduces a new descriptor set layout creation flag that
allows bindings in a descriptor set to be scoped to each shader stage.
This means that shaders bound at the same time may use completely different
descriptor set layouts without any restrictions on compatibility, and that
the descriptor limits that would otherwise apply to the union of all stages
together instead apply to each stage individually.
It also means that descriptors shared by multiple stages must be bound to
each stage or set of stages that use a unique descriptor set layout using
their specific per stage descriptor set layout(s).

This extension also allows each of the new descriptor binding functions from
VK_KHR_maintenance6 to have their `VkPipelineLayout` member be
optionally set to dlink:VK_NULL_HANDLE, in which case the pipeline layout
information is taken from a `VkPipelineLayoutCreateInfo` structure in
the `pNext` chain.
This enables descriptors to be directly bound using descriptor set layouts
without applications needing to create and manage `VkPipelineLayout`
objects at command recording time.

### Issues

None

### Version History

  * Revision 1, 2023-10-16 (Piers Daniell)
  ** Initial draft
