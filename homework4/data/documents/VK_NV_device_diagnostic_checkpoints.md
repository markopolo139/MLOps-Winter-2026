# VK_NV_device_diagnostic_checkpoints

## Registry Metadata
- **Extension Name:** VK_NV_device_diagnostic_checkpoints
- **Extension Number:** 207
- **Type:** device
- **Author / Vendor:** NVIDIA
- **Contact:** Nuno Subtil @nsubtil
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (4):** VkQueueFamilyCheckpointPropertiesNV, VkCheckpointDataNV, VkQueueFamilyCheckpointProperties2NV, VkCheckpointData2NV
- **Introduced Commands (3):** vkCmdSetCheckpointNV, vkGetQueueCheckpointDataNV, vkGetQueueCheckpointData2NV
- **Introduced Enums / Constants (6):** VK_NV_DEVICE_DIAGNOSTIC_CHECKPOINTS_SPEC_VERSION, VK_NV_DEVICE_DIAGNOSTIC_CHECKPOINTS_EXTENSION_NAME, VK_STRUCTURE_TYPE_CHECKPOINT_DATA_NV, VK_STRUCTURE_TYPE_QUEUE_FAMILY_CHECKPOINT_PROPERTIES_NV, VK_STRUCTURE_TYPE_QUEUE_FAMILY_CHECKPOINT_PROPERTIES_2_NV, VK_STRUCTURE_TYPE_CHECKPOINT_DATA_2_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2018-07-16
*Contributors*::
  - Oleg Kuznetsov, NVIDIA
  - Alex Dunn, NVIDIA
  - Jeff Bolz, NVIDIA
  - Eric Werness, NVIDIA
  - Daniel Koch, NVIDIA

### Description

This extension allows applications to insert markers in the command stream
and associate them with custom data.

If a device lost error occurs, the application may then query the
implementation for the last markers to cross specific implementation-defined
pipeline stages, in order to narrow down which commands were executing at
the time and might have caused the failure.

### Version History

  * Revision 1, 2018-07-16 (Nuno Subtil)
  ** Internal revisions
  * Revision 2, 2018-07-16 (Nuno Subtil)
  ** ???
