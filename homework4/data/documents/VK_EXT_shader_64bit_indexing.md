# VK_EXT_shader_64bit_indexing

## Registry Metadata
- **Extension Name:** VK_EXT_shader_64bit_indexing
- **Extension Number:** 628
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceShader64BitIndexingFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_EXT_SHADER_64BIT_INDEXING_SPEC_VERSION, VK_EXT_SHADER_64BIT_INDEXING_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_64_BIT_INDEXING_FEATURES_EXT, VK_PIPELINE_CREATE_2_64_BIT_INDEXING_BIT_EXT, VK_SHADER_CREATE_64_BIT_INDEXING_BIT_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-05-02
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/ext/GL_EXT_shader_64bit_indexing.txt[`GL_EXT_shader_64bit_indexing`]
*Contributors*::
  - Jeff Bolz, NVIDIA

### Description

This extension relaxes the maxStorageBufferRange limit, allowing more than
4GB to be accessed through a buffer binding (or through a buffer device
address).
It adds pipeline and shader creation flags that request 64-bit addressing
support, and defines which addressing calculations
use 64 bits of range.

### Issues

### Version History

  * Revision 1, 2025-05-02 (Jeff Bolz)
  ** Initial revisions
