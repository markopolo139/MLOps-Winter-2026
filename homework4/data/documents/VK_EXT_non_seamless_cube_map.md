# VK_EXT_non_seamless_cube_map

## Registry Metadata
- **Extension Name:** VK_EXT_non_seamless_cube_map
- **Extension Number:** 423
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Georg Lehmann @DadSchoorse
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceNonSeamlessCubeMapFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_NON_SEAMLESS_CUBE_MAP_SPEC_VERSION, VK_EXT_NON_SEAMLESS_CUBE_MAP_EXTENSION_NAME, VK_SAMPLER_CREATE_NON_SEAMLESS_CUBE_MAP_BIT_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_NON_SEAMLESS_CUBE_MAP_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-09-04
*IP Status*::
    No known IP claims.
*Contributors*::
  - Georg Lehmann

### Description

This extension provides functionality to disable <<textures-cubemapedge,
cube map edge handling>> on a per sampler level which matches the behavior
of other graphics APIs.

This extension may be useful for building translation layers for those APIs
or for porting applications that rely on this cube map behavior.

### Version History

  * Revision 1, 2021-09-04 (Georg Lehmann)
  ** First Version
