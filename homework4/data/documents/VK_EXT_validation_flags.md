# VK_EXT_validation_flags

## Registry Metadata
- **Extension Name:** VK_EXT_validation_flags
- **Extension Number:** 62
- **Type:** instance
- **Author / Vendor:** GOOGLE
- **Contact:** Tobin Ehlis @tobine
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** VK_EXT_layer_settings
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkValidationFlagsEXT, VkValidationCheckEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_VALIDATION_FLAGS_SPEC_VERSION, VK_EXT_VALIDATION_FLAGS_EXTENSION_NAME, VK_STRUCTURE_TYPE_VALIDATION_FLAGS_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-08-19
*IP Status*::
    No known IP claims.
*Contributors*::
  - Tobin Ehlis, Google
  - Courtney Goeltzenleuchter, Google

### Description

This extension provides the `VkValidationFlagsEXT` structure that can be
included in the `pNext` chain of the `VkInstanceCreateInfo`
structure passed as the `pCreateInfo` parameter of
`vkCreateInstance.`
The structure contains an array of `VkValidationCheckEXT` values that
will be disabled by the validation layers.

### Deprecation by `VK_EXT_layer_settings`

Functionality in this extension is subsumed into the
``VK_EXT_layer_settings`` extension.

### Version History

  * Revision 3, 2023-09-25 (Christophe Riccio)
  ** Marked as deprecated by VK_EXT_layer_settings
  * Revision 2, 2019-08-19 (Mark Lobodzinski)
  ** Marked as deprecated by VK_EXT_validation_features
  * Revision 1, 2016-08-26 (Courtney Goeltzenleuchter)
  ** Initial draft
