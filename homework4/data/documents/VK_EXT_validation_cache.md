# VK_EXT_validation_cache

## Registry Metadata
- **Extension Name:** VK_EXT_validation_cache
- **Extension Number:** 161
- **Type:** device
- **Author / Vendor:** GOOGLE
- **Contact:** Cort Stratton @cdwfs
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (5):** VkValidationCacheEXT, VkValidationCacheCreateInfoEXT, VkShaderModuleValidationCacheCreateInfoEXT, VkValidationCacheHeaderVersionEXT, VkValidationCacheCreateFlagsEXT
- **Introduced Commands (4):** vkCreateValidationCacheEXT, vkDestroyValidationCacheEXT, vkMergeValidationCachesEXT, vkGetValidationCacheDataEXT
- **Introduced Enums / Constants (5):** VK_EXT_VALIDATION_CACHE_SPEC_VERSION, VK_EXT_VALIDATION_CACHE_EXTENSION_NAME, VK_STRUCTURE_TYPE_VALIDATION_CACHE_CREATE_INFO_EXT, VK_STRUCTURE_TYPE_SHADER_MODULE_VALIDATION_CACHE_CREATE_INFO_EXT, VK_OBJECT_TYPE_VALIDATION_CACHE_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-08-29
*IP Status*::
    No known IP claims.
*Contributors*::
  - Cort Stratton, Google
  - Chris Forbes, Google

### Description

This extension provides a mechanism for caching the results of potentially
expensive internal validation operations across multiple runs of a Vulkan
application.
At the core is the `VkValidationCacheEXT` object type, which is managed
similarly to the existing `VkPipelineCache.`

The new structure `VkShaderModuleValidationCacheCreateInfoEXT` can be
included in the `pNext` chain at `vkCreateShaderModule` time.
It contains a `VkValidationCacheEXT` to use when validating the
`VkShaderModule.`

### Version History

  * Revision 1, 2017-08-29 (Cort Stratton)
  ** Initial draft
