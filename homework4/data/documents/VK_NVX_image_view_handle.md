# VK_NVX_image_view_handle

## Registry Metadata
- **Extension Name:** VK_NVX_image_view_handle
- **Extension Number:** 31
- **Type:** device
- **Author / Vendor:** NVX
- **Contact:** Eric Werness @ewerness-nv
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (2):** VkImageViewHandleInfoNVX, VkImageViewAddressPropertiesNVX
- **Introduced Commands (4):** vkGetImageViewHandleNVX, vkGetImageViewHandle64NVX, vkGetImageViewAddressNVX, vkGetDeviceCombinedImageSamplerIndexNVX
- **Introduced Enums / Constants (4):** VK_NVX_IMAGE_VIEW_HANDLE_SPEC_VERSION, VK_NVX_IMAGE_VIEW_HANDLE_EXTENSION_NAME, VK_STRUCTURE_TYPE_IMAGE_VIEW_HANDLE_INFO_NVX, VK_STRUCTURE_TYPE_IMAGE_VIEW_ADDRESS_PROPERTIES_NVX

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-12-03
*Contributors*::
  - Eric Werness, NVIDIA
  - Jeff Bolz, NVIDIA
  - Daniel Koch, NVIDIA
  - Liam Middlebrook, NVIDIA
  - Rodrigo Locatti, NVIDIA

### Description

This extension allows applications to query an opaque handle from an image
view for use as a sampled image or storage image.
This provides no direct functionality itself.

### Version History

  * Revision 4, 2025-12-03 (Rodrigo Locatti)
  ** Add `vkGetDeviceCombinedImageSamplerIndexNVX`

  * Revision 3, 2024-11-04 (Liam Middlebrook)
  ** Add `vkGetImageViewHandle64NVX`

  * Revision 2, 2020-04-03 (Piers Daniell)
  ** Add `vkGetImageViewAddressNVX`

  * Revision 1, 2018-12-07 (Eric Werness)
  ** Internal revisions
