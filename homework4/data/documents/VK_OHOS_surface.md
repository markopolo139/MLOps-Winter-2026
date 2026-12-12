# VK_OHOS_surface

## Registry Metadata
- **Extension Name:** VK_OHOS_surface
- **Extension Number:** 588
- **Type:** instance
- **Author / Vendor:** HUAWEI
- **Contact:** Weilan Chen @wchen-h
- **Platform:** ohos
- **Depends On:** VK_KHR_surface
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkSurfaceCreateFlagsOHOS, VkSurfaceCreateInfoOHOS, OHNativeWindow
- **Introduced Commands (1):** vkCreateSurfaceOHOS
- **Introduced Enums / Constants (3):** VK_OHOS_SURFACE_SPEC_VERSION, VK_OHOS_SURFACE_EXTENSION_NAME, VK_STRUCTURE_TYPE_SURFACE_CREATE_INFO_OHOS

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-05-16
*IP Status*::
    No known IP claims.
*Contributors*::
  - Weilan Chen, Huawei
  - Zehui Lin, Huawei
  - Pan Gao, Huawei
  - Zhao Zhang, Huawei
  - Yang Shi, Huawei

### Description

The `VK_OHOS_surface` extension is an instance extension.
It provides a mechanism to create a `VkSurfaceKHR` object (defined by
the ``VK_KHR_surface`` extension) that refers to an
`OHNativeWindow`, the native surface type of Open Harmony OS.
Common consumer endpoints for `OHNativeWindows` are the system window
compositor, video encoders, and application-specific compositors.

### Version History

  * Revision 1, 2025-05-19 (Weilan Chen)
  ** Internal revisions
