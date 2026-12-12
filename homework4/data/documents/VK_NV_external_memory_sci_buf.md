# VK_NV_external_memory_sci_buf

## Registry Metadata
- **Extension Name:** VK_NV_external_memory_sci_buf
- **Extension Number:** 375
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Kai Zhang @kazhang
- **Platform:** sci
- **Depends On:** VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (6):** VkExportMemorySciBufInfoNV, VkImportMemorySciBufInfoNV, VkMemoryGetSciBufInfoNV, VkMemorySciBufPropertiesNV, VkPhysicalDeviceExternalMemorySciBufFeaturesNV, VkPhysicalDeviceExternalSciBufFeaturesNV
- **Introduced Commands (3):** vkGetMemorySciBufNV, vkGetPhysicalDeviceExternalMemorySciBufPropertiesNV, vkGetPhysicalDeviceSciBufAttributesNV
- **Introduced Enums / Constants (9):** VK_NV_EXTERNAL_MEMORY_SCI_BUF_SPEC_VERSION, VK_NV_EXTERNAL_MEMORY_SCI_BUF_EXTENSION_NAME, VK_STRUCTURE_TYPE_IMPORT_MEMORY_SCI_BUF_INFO_NV, VK_STRUCTURE_TYPE_EXPORT_MEMORY_SCI_BUF_INFO_NV, VK_STRUCTURE_TYPE_MEMORY_GET_SCI_BUF_INFO_NV, VK_STRUCTURE_TYPE_MEMORY_SCI_BUF_PROPERTIES_NV, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTERNAL_MEMORY_SCI_BUF_FEATURES_NV, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTERNAL_SCI_BUF_FEATURES_NV, VK_EXTERNAL_MEMORY_HANDLE_TYPE_SCI_BUF_BIT_NV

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

This extension enables an application to access external memory via
stext:NvSciBufObj.
To import a stext:NvSciBufObj to `VkDeviceMemory`, applications need to:

  * Create an unreconciled stext:NvSciBufAttrList via
    stext:NvSciBufAttrListCreate()
  * Fill in the private attribute list via
    `vkGetPhysicalDeviceSciBufAttributesNV`()
  * Fill in the public attribute list via stext:NvSciBufAttrListSetAttrs()
  * Reconcile the stext:NvSciBufAttrList via
    stext:NvSciBufAttrListReconcile()
  * Create a stext:NvSciBufObj via stext:NvSciBufObjAlloc()
  * Import the stext:NvSciBufObj to a `VkDeviceMemory` by chaining
    `VkImportMemorySciBufInfoNV` structure to the command
    `vkAllocateMemory.`

For details of the stext:NvSciBuf APIs and data structures, see the
https://developer.nvidia.com/docs/drive/drive-os/latest/linux/sdk/api%5Freference/group%5F%5Fnvsci%5F%5Ftop.html[`NvStreams
Documentation`].

### Issues

1) What should we call this extension?

RESOLVED.
The external API is stext:NvSciBuf, but the Vulkan convention is to append
the vendor suffix at the end of an identifier.
Using stext:NvSciBufNV seems awkward, so we have chosen to use just the
stext:SciBuf portion of the name in Vulkan commands and tokens.
Since this is for interacting with memory objects allocated from outside
Vulkan, we use "`external_memory`" in the name, similar to
`VK_KHR_external_memory_fd.`
To avoid an explosion of extensions, we include the capability to import and
export memory in one extension but include separate features in case
implementations only implement (or safety certify) a subset.

2) What changed in revision 2?

RESOLVED.
The `VkPhysicalDeviceExternalSciBufFeaturesNV` structure was renamed to
`VkPhysicalDeviceExternalMemorySciBufFeaturesNV` to follow naming
conventions (previous names retained as aliases), and drop const on
`pNext` pointer.

### Version History

  * Revision 1, 2022-04-12 (Kai Zhang, Daniel Koch)
  ** Internal revisions
  * Revision 2, 2023-01-03 (Daniel Koch)
  ** fix the feature structure to address naming convention and cts
     autogeneration issues
