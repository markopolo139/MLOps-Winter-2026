# VK_KHR_vulkan_memory_model

## Registry Metadata
- **Extension Name:** VK_KHR_vulkan_memory_model
- **Extension Number:** 212
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_2
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceVulkanMemoryModelFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_VULKAN_MEMORY_MODEL_SPEC_VERSION, VK_KHR_VULKAN_MEMORY_MODEL_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VULKAN_MEMORY_MODEL_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-12-10
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jeff Bolz, NVIDIA
  - Alan Baker, Google
  - Tobias Hector, AMD
  - David Neto, Google
  - Robert Simpson, Qualcomm Technologies, Inc.
  - Brian Sumner, AMD

### Description

The `VK_KHR_vulkan_memory_model` extension allows use of the features
guarded by the `VulkanMemoryModel`, `VulkanMemoryModelDeviceScope`,
and `VulkanMemoryModelAvailabilityVisibilityChains` capabilities in
shader modules.
The Vulkan Memory Model formally defines how to synchronize
memory accesses to the same memory locations performed by multiple shader
invocations.

Version 3 of the spec added a member
(`vulkanMemoryModelAvailabilityVisibilityChains`) to
`VkPhysicalDeviceVulkanMemoryModelFeaturesKHR`, which is an incompatible
change from version 2.

### Promotion to Vulkan 1.2

All functionality in this extension is included in core Vulkan 1.2, with the
KHR suffix omitted.
However, if Vulkan 1.2 is supported and this extension is not, the
`vulkanMemoryModel` capability is optional.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Promotion to Vulkan 1.3

If Vulkan 1.3 is supported, support for the `vulkanMemoryModel` and
`vulkanMemoryModelDeviceScope` capabilities is required.

### New SPIR-V Capabilities

  * <<spirvenv-capabilities-table-VulkanMemoryModel,
    `VulkanMemoryModelKHR`>>

### Version History

  * Revision 1, 2018-06-24 (Jeff Bolz)
  ** Initial draft
  * Revision 3, 2018-12-10 (Jeff Bolz)
  ** Add vulkanMemoryModelAvailabilityVisibilityChains member to the
     VkPhysicalDeviceVulkanMemoryModelFeaturesKHR structure.
