# VK_KHR_16bit_storage

## Registry Metadata
- **Extension Name:** VK_KHR_16bit_storage
- **Extension Number:** 84
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Jan-Harald Fredriksen @janharaldfredriksen-arm
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_get_physical_device_properties2+VK_KHR_storage_buffer_storage_class),VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_1
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDevice16BitStorageFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_KHR_16BIT_STORAGE_SPEC_VERSION, VK_KHR_16BIT_STORAGE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_16BIT_STORAGE_FEATURES_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-09-05
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/ext/GL_EXT_shader_16bit_storage.txt[`GL_EXT_shader_16bit_storage`]
*Contributors*::
  - Alexander Galazin, ARM
  - Jan-Harald Fredriksen, ARM
  - Joerg Wagner, ARM
  - Neil Henning, Codeplay
  - Jeff Bolz, Nvidia
  - Daniel Koch, Nvidia
  - David Neto, Google
  - John Kessenich, Google

### Description

The `VK_KHR_16bit_storage` extension allows use of 16-bit types in shader
input and output interfaces, and push constant blocks.
This extension introduces several new optional features which map to SPIR-V
capabilities and allow access to 16-bit data in `Block-decorated` objects
in the `Uniform` and the `StorageBuffer` storage classes, and objects
in the `PushConstant` storage class.
This extension allows 16-bit variables to be declared and used as
user-defined shader inputs and outputs but does not change location
assignment and component assignment rules.

### Promotion to Vulkan 1.1

All functionality in this extension is included in core Vulkan 1.1, with the
KHR suffix omitted.
However, if Vulkan 1.1 is supported and this extension is not, the
`storageBuffer16BitAccess` capability is optional.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Promotion to Vulkan 1.4

If Vulkan 1.4 is supported, support for the `storageBuffer16BitAccess`
capability is required.

### New SPIR-V Capabilities

  * <<spirvenv-capabilities-table-StorageBuffer16BitAccess,
    `StorageBuffer16BitAccess`>>
  * <<spirvenv-capabilities-table-UniformAndStorageBuffer16BitAccess,
    `UniformAndStorageBuffer16BitAccess`>>
  * <<spirvenv-capabilities-table-StoragePushConstant16,
    `StoragePushConstant16`>>
  * <<spirvenv-capabilities-table-StorageInputOutput16,
    `StorageInputOutput16`>>

### Version History

  * Revision 1, 2017-03-23 (Alexander Galazin)
  ** Initial draft
