# VK_NV_external_sci_sync

## Registry Metadata
- **Extension Name:** VK_NV_external_sci_sync
- **Extension Number:** 374
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Kai Zhang @kazhang
- **Platform:** sci
- **Depends On:** VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** VK_NV_external_sci_sync2
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (10):** VkSciSyncClientTypeNV, VkSciSyncPrimitiveTypeNV, VkExportFenceSciSyncInfoNV, VkImportFenceSciSyncInfoNV, VkFenceGetSciSyncInfoNV, VkSciSyncAttributesInfoNV, VkExportSemaphoreSciSyncInfoNV, VkImportSemaphoreSciSyncInfoNV, VkSemaphoreGetSciSyncInfoNV, VkPhysicalDeviceExternalSciSyncFeaturesNV
- **Introduced Commands (7):** vkGetFenceSciSyncFenceNV, vkGetFenceSciSyncObjNV, vkImportFenceSciSyncFenceNV, vkImportFenceSciSyncObjNV, vkGetPhysicalDeviceSciSyncAttributesNV, vkGetSemaphoreSciSyncObjNV, vkImportSemaphoreSciSyncObjNV
- **Introduced Enums / Constants (13):** VK_NV_EXTERNAL_SCI_SYNC_SPEC_VERSION, VK_NV_EXTERNAL_SCI_SYNC_EXTENSION_NAME, VK_STRUCTURE_TYPE_IMPORT_FENCE_SCI_SYNC_INFO_NV, VK_STRUCTURE_TYPE_EXPORT_FENCE_SCI_SYNC_INFO_NV, VK_STRUCTURE_TYPE_FENCE_GET_SCI_SYNC_INFO_NV, VK_STRUCTURE_TYPE_SCI_SYNC_ATTRIBUTES_INFO_NV, VK_STRUCTURE_TYPE_IMPORT_SEMAPHORE_SCI_SYNC_INFO_NV, VK_STRUCTURE_TYPE_EXPORT_SEMAPHORE_SCI_SYNC_INFO_NV, VK_STRUCTURE_TYPE_SEMAPHORE_GET_SCI_SYNC_INFO_NV, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTERNAL_SCI_SYNC_FEATURES_NV, VK_EXTERNAL_FENCE_HANDLE_TYPE_SCI_SYNC_OBJ_BIT_NV, VK_EXTERNAL_FENCE_HANDLE_TYPE_SCI_SYNC_FENCE_BIT_NV, VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_SCI_SYNC_OBJ_BIT_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-04-12
*Contributors*::
  - Kai Zhang, NVIDIA
  - Jeff Bolz, NVIDIA
  - Jonathan McCaffrey, NVIDIA
  - Daniel Koch, NVIDIA

### Description
An application using external memory may wish to synchronize access to that
memory using semaphores and fences.
This extension enables an application to import and export semaphore and
fence payloads to and from stext:NvSciSync objects.
To import a stext:NvSciSyncObj to a `VkSemaphore` or `VkFence`,
applications need to:

  * Create an unreconciled stext:NvSciSyncAttrList via
    stext:NvSciSyncAttrListCreate()
  * Fill the private attribute list via
    `vkGetPhysicalDeviceSciSyncAttributesNV`()
  * Fill the public attribute list via stext:NvSciSyncAttrListSetAttrs()
  * Reconcile the stext:NvSciSyncAttrList via
    stext:NvSciSyncAttrListReconcile()
  * Create a stext:NvSciSyncObj via stext:NvSciSyncObjAlloc()
  * Import the stext:NvSciSyncObj to a `VkSemaphore` by passing the
    `VkImportSemaphoreSciSyncInfoNV` structure to the
    `vkImportSemaphoreSciSyncObjNV` command, or to a `VkFence` by
    passing the `VkImportFenceSciSyncInfoNV` structure to the
    `vkImportFenceSciSyncObjNV` command.

To import/export a stext:NvSciSyncFence to a `VkFence` object, that
`VkFence` object must already have a stext:NvSciSyncObj previously
imported.

For details of the stext:NvSciSync APIs and data structures, see the
https://developer.nvidia.com/docs/drive/drive-os/latest/linux/sdk/api%5Freference/group%5F%5Fnvsci%5F%5Ftop.html[`NvStreams
Documentation`].

### Issues

1) What should we call this extension?

RESOLVED.
The external API is stext:NvSciSync, but the Vulkan convention is to append
the vendor suffix at the end of an identifier.
Using stext:NvSciSyncNV seems awkward, so we have chosen to use just the
stext:SciSync portion of the name in Vulkan commands and tokens.
Since this is for interacting with objects from outside Vulkan, we use
"external" in the name, similar to `VK_KHR_external_fence_fd.`
To avoid an explosion of extensions, we include the capability to import and
export both semaphores and fences in one extension but include separate
features in case implementations only implement (or safety certify) a
subset.

2) How do we resolve the NvStreams terminology of NvSciSyncFence which
conflicts with the Vulkan SC terminology of VkFence.

RESOLVED: "`fence`" refers to VkFence.
"`NvSciSyncFence`" refers to the NvStreams type and "`VkFence`" refers to
the Vulkan SC type.

### Version History

  * Revision 2, 2022-03-29 (Daniel Koch)
  ** use separate commands for stext:NvSciSyncFence and stext:NvSciSyncObj
     handles
  * Revision 1, 2020-11-25 (Kai Zhang, Daniel Koch)
  ** Initial revision
