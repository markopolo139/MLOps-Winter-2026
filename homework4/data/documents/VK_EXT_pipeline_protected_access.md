# VK_EXT_pipeline_protected_access

## Registry Metadata
- **Extension Name:** VK_EXT_pipeline_protected_access
- **Extension Number:** 467
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Shahbaz Youssefi @syoussefi
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_4
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDevicePipelineProtectedAccessFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_EXT_PIPELINE_PROTECTED_ACCESS_SPEC_VERSION, VK_EXT_PIPELINE_PROTECTED_ACCESS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PIPELINE_PROTECTED_ACCESS_FEATURES_EXT, VK_PIPELINE_CREATE_NO_PROTECTED_ACCESS_BIT_EXT, VK_PIPELINE_CREATE_PROTECTED_ACCESS_ONLY_BIT_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-07-28
*Contributors*::
  - Shahbaz Youssefi, Google
  - Jörg Wagner, Arm
  - Ralph Potter, Samsung
  - Daniel Koch, NVIDIA

### Description

This extension allows protected memory access to be specified per pipeline
as opposed to per device.
Through the usage of this extension, any performance penalty paid due to
access to protected memory will be limited to the specific pipelines that
make such accesses.

### Promotion to Vulkan 1.4

Functionality in this extension is included in core Vulkan 1.4 with the EXT
suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### Version History

  * Revision 1, 2022-07-28 (Shahbaz Youssefi)
  ** Internal revisions
