# VK_EXT_external_semaphore_drm_syncobj

## Registry Metadata
- **Extension Name:** VK_EXT_external_semaphore_drm_syncobj
- **Extension Number:** 678
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Julian Orth @mahkoh
- **Platform:** cross-platform
- **Depends On:** (VK_VERSION_1_2,VK_KHR_timeline_semaphore)
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceExternalSemaphoreDrmSyncobjFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_EXTERNAL_SEMAPHORE_DRM_SYNCOBJ_SPEC_VERSION, VK_EXT_EXTERNAL_SEMAPHORE_DRM_SYNCOBJ_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTERNAL_SEMAPHORE_DRM_SYNCOBJ_FEATURES_EXT, VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_DRM_SYNCOBJ_BIT_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-03-02
*IP Status*::
    No known IP claims.
*Contributors*::
  - Julian Orth
  - James Jones, NVIDIA
  - Simon Ser
  - Lisa Wu, Arm Ltd.
  - Jon Leech, Khronos

### Description

This extension adds the ability to import and export timeline semaphores as
DRM synchronization objects (syncobj).

### Version History

  * Revision 1, 2026-03-02 (Julian Orth)
  ** Initial revision
