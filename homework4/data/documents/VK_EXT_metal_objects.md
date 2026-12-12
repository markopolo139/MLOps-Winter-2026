# VK_EXT_metal_objects

## Registry Metadata
- **Extension Name:** VK_EXT_metal_objects
- **Extension Number:** 312
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Bill Hollings @billhollings
- **Platform:** metal
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (20):** VkExportMetalObjectTypeFlagBitsEXT, VkExportMetalObjectTypeFlagsEXT, VkExportMetalObjectCreateInfoEXT, VkExportMetalObjectsInfoEXT, VkExportMetalDeviceInfoEXT, VkExportMetalCommandQueueInfoEXT, VkExportMetalBufferInfoEXT, VkImportMetalBufferInfoEXT, VkExportMetalTextureInfoEXT, VkImportMetalTextureInfoEXT, VkExportMetalIOSurfaceInfoEXT, VkImportMetalIOSurfaceInfoEXT, VkExportMetalSharedEventInfoEXT, VkImportMetalSharedEventInfoEXT, MTLDevice_id, MTLCommandQueue_id, MTLBuffer_id, MTLTexture_id, MTLSharedEvent_id, IOSurfaceRef
- **Introduced Commands (1):** vkExportMetalObjectsEXT
- **Introduced Enums / Constants (14):** VK_EXT_METAL_OBJECTS_SPEC_VERSION, VK_EXT_METAL_OBJECTS_EXTENSION_NAME, VK_STRUCTURE_TYPE_EXPORT_METAL_OBJECT_CREATE_INFO_EXT, VK_STRUCTURE_TYPE_EXPORT_METAL_OBJECTS_INFO_EXT, VK_STRUCTURE_TYPE_EXPORT_METAL_DEVICE_INFO_EXT, VK_STRUCTURE_TYPE_EXPORT_METAL_COMMAND_QUEUE_INFO_EXT, VK_STRUCTURE_TYPE_EXPORT_METAL_BUFFER_INFO_EXT, VK_STRUCTURE_TYPE_IMPORT_METAL_BUFFER_INFO_EXT, VK_STRUCTURE_TYPE_EXPORT_METAL_TEXTURE_INFO_EXT, VK_STRUCTURE_TYPE_IMPORT_METAL_TEXTURE_INFO_EXT, VK_STRUCTURE_TYPE_EXPORT_METAL_IO_SURFACE_INFO_EXT, VK_STRUCTURE_TYPE_IMPORT_METAL_IO_SURFACE_INFO_EXT, VK_STRUCTURE_TYPE_EXPORT_METAL_SHARED_EVENT_INFO_EXT, VK_STRUCTURE_TYPE_IMPORT_METAL_SHARED_EVENT_INFO_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2024-04-04
*IP Status*::
    No known IP claims.
*Contributors*::
  - Bill Hollings, The Brenwill Workshop Ltd.
  - Dzmitry Malyshau, Mozilla Corp.

### Description

In a Vulkan implementation that is layered on top of Metal on Apple device
platforms, this extension provides the ability to import and export the
underlying Metal objects associated with specific Vulkan objects.

As detailed in the
https://github.com/KhronosGroup/Vulkan-Docs/tree/main/proposals/VK_EXT_metal_objects.adoc[extension
proposal document], this extension adds one new Vulkan command,
`vkExportMetalObjectsEXT`, to export underlying Metal objects from
Vulkan objects, and supports importing the appropriate existing Metal
objects when creating Vulkan objects of types `VkDeviceMemory`,
`VkImage`, `VkSemaphore`, and `VkEvent`,

The intent is that this extension will be advertised and supported only on
implementations that are layered on top of Metal on Apple device platforms.

### Issues

None.

### Version History

  * Revision 1, 2022-05-28 (Bill Hollings)
  ** Initial draft.
  ** Incorporated feedback from review by the Vulkan Working Group.
     Renamed many structures, moved import/export of MTLBuffer to
     VkDeviceMemory, added export of MTLSharedEvent, added import of
     MTLSharedEvent for VkSemaphore and VkEvent, and changed used bit mask
     fields to individual bit fields to simplify Valid Usage rules.
  * Revision 2, 2024-04-04 (Bill Hollings)
  ** Add an `__unsafe_unretained` ownership qualifier to all Metal object
     declarations, to support Automatic Reference Counting (ARC) on Apple
     devices.
