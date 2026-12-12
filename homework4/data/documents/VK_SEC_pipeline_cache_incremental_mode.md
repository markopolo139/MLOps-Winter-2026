# VK_SEC_pipeline_cache_incremental_mode

## Registry Metadata
- **Extension Name:** VK_SEC_pipeline_cache_incremental_mode
- **Extension Number:** 638
- **Type:** device
- **Author / Vendor:** SEC
- **Contact:** Chris Hambacher @chambacher
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkPhysicalDevicePipelineCacheIncrementalModeFeaturesSEC
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_SEC_PIPELINE_CACHE_INCREMENTAL_MODE_SPEC_VERSION, VK_SEC_PIPELINE_CACHE_INCREMENTAL_MODE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PIPELINE_CACHE_INCREMENTAL_MODE_FEATURES_SEC

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-06-24
*IP Status*::
    No known IP claims.
*Contributors*::
  - Chris Hambacher, Samsung
  - Mohan Maiya, Samsung
  - Brandon Schade, Samsung

### Description
This extension allows layered implementations such as ANGLE to modify the
default behavior of VkPipelineCache to return only the incremental data from
the previous call to vkGetPipelineCacheData.
Application developers should avoid using this extension.

There is currently no specification language written for this extension.
The links to APIs defined by the extension are to stubs that only include
generated content such as API declarations and implicit valid usage
statements.

This extension is only intended for use in specific embedded environments
with known implementation details, and is therefore undocumented.

### Stub API References

There is currently no specification language written for this type.
This section acts only as placeholder and to avoid dead links in the
Specification and reference pages.

### Version History

  * Revision 1, 2025-06-24 (Chris Hambacher)
  ** Initial specification
