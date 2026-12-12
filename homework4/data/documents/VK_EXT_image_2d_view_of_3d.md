# VK_EXT_image_2d_view_of_3d

## Registry Metadata
- **Extension Name:** VK_EXT_image_2d_view_of_3d
- **Extension Number:** 394
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Mike Blumenkrantz @zmike
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_maintenance1+VK_KHR_get_physical_device_properties2),VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDeviceImage2DViewOf3DFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_IMAGE_2D_VIEW_OF_3D_SPEC_VERSION, VK_EXT_IMAGE_2D_VIEW_OF_3D_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_IMAGE_2D_VIEW_OF_3D_FEATURES_EXT, VK_IMAGE_CREATE_2D_VIEW_COMPATIBLE_BIT_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-02-22
*IP Status*::
    No known IP claims.
*Contributors*::
  - Mike Blumenkrantz, Valve
  - Piers Daniell, NVIDIA
  - Spencer Fricke, Samsung
  - Ricardo Garcia, Igalia
  - Graeme Leese, Broadcom
  - Ralph Potter, Samsung
  - Stu Smith, AMD
  - Shahbaz Youssefi, Google
  - Alex Walters, Imagination

### Description

This extension allows a single slice of a 3D image to be used as a 2D view
in image descriptors, matching both the functionality of glBindImageTexture
in OpenGL with the `layer` parameter set to true and 2D view binding
provided by the extension EGL_KHR_gl_texture_3D_image.
It is primarily intended to support GL emulation.

### Version History

  * Revision 1, 2022-03-25 (Mike Blumenkrantz)
  ** Internal revisions
