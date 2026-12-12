# VK_KHR_present_mode_fifo_latest_ready

## Registry Metadata
- **Extension Name:** VK_KHR_present_mode_fifo_latest_ready
- **Extension Number:** 622
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Lionel Duc @nvlduc
- **Platform:** cross-platform
- **Depends On:** VK_KHR_swapchain
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (1):** VkPhysicalDevicePresentModeFifoLatestReadyFeaturesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_KHR_PRESENT_MODE_FIFO_LATEST_READY_SPEC_VERSION, VK_KHR_PRESENT_MODE_FIFO_LATEST_READY_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PRESENT_MODE_FIFO_LATEST_READY_FEATURES_KHR, VK_PRESENT_MODE_FIFO_LATEST_READY_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-03-18
*IP Status*::
    No known IP claims.
*Contributors*::
  - James Jones, NVIDIA
  - Lionel Duc, NVIDIA
  - Lina Versace, Google

### Description

This extension is based on ``VK_EXT_present_mode_fifo_latest_ready``
and provides equivalent functionality.

This extension adds a new present mode,
`VK_PRESENT_MODE_FIFO_LATEST_READY_KHR.`

This tear-free present mode behaves much like
`VK_PRESENT_MODE_FIFO_KHR`, except that each vertical blanking period
dequeues consecutive present requests until the latest ready is found to
update the current image.

While this seems similar in concept to `VK_PRESENT_MODE_MAILBOX_KHR`,
the fundamental difference is that the processing of the present requests is
done during vblank.
From the application perspective, this means for example, that in a
flip-based model, a single vblank may cause multiple swapchain images to be
released at once, while `VK_PRESENT_MODE_MAILBOX_KHR` may continuously
be releasing images as new requests become ready.

This additional present mode is useful when using a time-based present API.

### Version History

  * Revision 1, 2025-03-18 (Lina Versace)
  ** Internal revisions
