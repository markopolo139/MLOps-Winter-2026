# VK_AMD_pipeline_compiler_control

## Registry Metadata
- **Extension Name:** VK_AMD_pipeline_compiler_control
- **Extension Number:** 184
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Matthaeus G. Chajdas @anteru
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkPipelineCompilerControlFlagBitsAMD, VkPipelineCompilerControlFlagsAMD, VkPipelineCompilerControlCreateInfoAMD
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_AMD_PIPELINE_COMPILER_CONTROL_SPEC_VERSION, VK_AMD_PIPELINE_COMPILER_CONTROL_EXTENSION_NAME, VK_STRUCTURE_TYPE_PIPELINE_COMPILER_CONTROL_CREATE_INFO_AMD

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-07-26
*IP Status*::
    No known IP claims.
*Contributors*::
  - Matthaeus G. Chajdas, AMD
  - Daniel Rakos, AMD
  - Maciej Jesionowski, AMD
  - Tobias Hector, AMD

### Description

This extension introduces `VkPipelineCompilerControlCreateInfoAMD`
structure that can be chained to a pipeline's creation information to
specify additional flags that affect pipeline compilation.

### Issues

None.

### Examples

None.

### Version History

  * Revision 1, 2019-07-26 (Tobias Hector)
  ** Initial revision.
