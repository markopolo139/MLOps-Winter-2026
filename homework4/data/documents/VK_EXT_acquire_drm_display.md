# VK_EXT_acquire_drm_display

## Registry Metadata
- **Extension Name:** VK_EXT_acquire_drm_display
- **Extension Number:** 286
- **Type:** instance
- **Author / Vendor:** EXT
- **Contact:** Drew DeVault sir@cmpwn.com
- **Platform:** cross-platform
- **Depends On:** VK_EXT_direct_mode_display
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (0):** None
- **Introduced Commands (2):** vkAcquireDrmDisplayEXT, vkGetDrmDisplayEXT
- **Introduced Enums / Constants (2):** VK_EXT_ACQUIRE_DRM_DISPLAY_SPEC_VERSION, VK_EXT_ACQUIRE_DRM_DISPLAY_EXTENSION_NAME

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2021-06-09
*IP Status*::
    No known IP claims.
*Contributors*::
  - Simon Zeni, Status Holdings, Ltd.

### Description

This extension allows an application to take exclusive control of a display
using the Direct Rendering Manager (DRM) interface.
When acquired, the display will be under full control of the application
until the display is either released or the connector is unplugged.

### Issues

None.

### Version History

  * Revision 1, 2021-05-11 (Simon Zeni)
  ** Initial draft
