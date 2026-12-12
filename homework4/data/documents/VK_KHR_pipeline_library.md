# VK_KHR_pipeline_library

## Registry Metadata
- **Extension Name:** VK_KHR_pipeline_library
- **Extension Number:** 291
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Christoph Kubisch @pixeljetstream
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPipelineLibraryCreateInfoKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_KHR_PIPELINE_LIBRARY_SPEC_VERSION, VK_KHR_PIPELINE_LIBRARY_EXTENSION_NAME, VK_PIPELINE_CREATE_LIBRARY_BIT_KHR, VK_STRUCTURE_TYPE_PIPELINE_LIBRARY_CREATE_INFO_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2020-01-08
*IP Status*::
    No known IP claims.
*Contributors*::
  - See contributors to ``VK_KHR_ray_tracing_pipeline``

### Description

A pipeline library is a special pipeline that cannot be bound, instead it
defines a set of shaders and shader groups which can be linked into other
pipelines.
This extension defines the infrastructure for pipeline libraries, but does
not specify the creation or usage of pipeline libraries.
This is left to additional dependent extensions.

### Version History

  * Revision 1, 2020-01-08 (Christoph Kubisch)
  ** Initial draft.
