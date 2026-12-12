# VK_OHOS_external_memory

## Registry Metadata
- **Extension Name:** VK_OHOS_external_memory
- **Extension Number:** 453
- **Type:** device
- **Author / Vendor:** HUAWEI
- **Contact:** Weilan Chen @wchen-h
- **Platform:** ohos
- **Depends On:** ((VK_KHR_sampler_ycbcr_conversion+VK_KHR_external_memory+VK_KHR_dedicated_allocation),VK_VERSION_1_1)+VK_EXT_queue_family_foreign
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (7):** VkNativeBufferUsageOHOS, VkNativeBufferPropertiesOHOS, VkNativeBufferFormatPropertiesOHOS, VkImportNativeBufferInfoOHOS, VkMemoryGetNativeBufferInfoOHOS, VkExternalFormatOHOS, OH_NativeBuffer
- **Introduced Commands (2):** vkGetNativeBufferPropertiesOHOS, vkGetMemoryNativeBufferOHOS
- **Introduced Enums / Constants (9):** VK_OHOS_EXTERNAL_MEMORY_SPEC_VERSION, VK_OHOS_EXTERNAL_MEMORY_EXTENSION_NAME, VK_STRUCTURE_TYPE_NATIVE_BUFFER_USAGE_OHOS, VK_STRUCTURE_TYPE_NATIVE_BUFFER_PROPERTIES_OHOS, VK_STRUCTURE_TYPE_NATIVE_BUFFER_FORMAT_PROPERTIES_OHOS, VK_STRUCTURE_TYPE_IMPORT_NATIVE_BUFFER_INFO_OHOS, VK_STRUCTURE_TYPE_MEMORY_GET_NATIVE_BUFFER_INFO_OHOS, VK_STRUCTURE_TYPE_EXTERNAL_FORMAT_OHOS, VK_EXTERNAL_MEMORY_HANDLE_TYPE_OH_NATIVE_BUFFER_BIT_OHOS

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-11-4
*IP Status*::
    No known IP claims.
*Contributors*::
  - Weilan Chen, Huawei
  - Zeihui Lin, Huawei
  - Bill Hollings, Huawei
  - Pan Gao, Huawei
  - Yang Shi, Huawei

### Description

This extension enables an application to: import Open Harmony OS
`OH_NativeBuffer` objects created outside of Vulkan device into
Vulkan memory objects, where they can be bound to images and buffers.
It also allows an application to obtain the properties of
`OH_NativeBuffer` object.

### Version History

  * Revision 1, 2025-11-4 (Weilan Chen)
  ** Change Extension number to 453, which is donated by ARM.
