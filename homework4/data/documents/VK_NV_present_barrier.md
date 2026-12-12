# VK_NV_present_barrier

## Registry Metadata
- **Extension Name:** VK_NV_present_barrier
- **Extension Number:** 293
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Liya Li @liyli
- **Platform:** cross-platform
- **Depends On:** (VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_KHR_surface+VK_KHR_get_surface_capabilities2+VK_KHR_swapchain
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkPhysicalDevicePresentBarrierFeaturesNV, VkSurfaceCapabilitiesPresentBarrierNV, VkSwapchainPresentBarrierCreateInfoNV
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_NV_PRESENT_BARRIER_SPEC_VERSION, VK_NV_PRESENT_BARRIER_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PRESENT_BARRIER_FEATURES_NV, VK_STRUCTURE_TYPE_SURFACE_CAPABILITIES_PRESENT_BARRIER_NV, VK_STRUCTURE_TYPE_SWAPCHAIN_PRESENT_BARRIER_CREATE_INFO_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-05-16
*Contributors*::
  - Liya Li, Nvidia
  - Martin Schwarzer, Nvidia
  - Andy Wolf, Nvidia
  - Ian Williams, Nvidia
  - Ben Morris, Nvidia
  - James Jones, Nvidia
  - Jeff Juliano, Nvidia

### Description

This extension adds support for synchronizing corresponding presentation
requests across multiple swapchains using the _present barrier_.

### Issues
1) Is there a query interface to check if a swapchain is using the present
barrier?

*RESOLVED*.
There is no such query interface.
When creating a swapchain, an application can specify to use the _present
barrier_, and if the swapchain is created successfully, this swapchain will
be using the present barrier.

2) Do we need an extra interface to set up the present barrier across
distributed systems?

*RESOLVED*.
If the required hardware is presented in the system, and all settings for
the physical synchronization with other systems are set up, an
implementation manages the configuration automatically when creating a
swapchain, without any extra calls from the application.

### Version History

  * Revision 1, 2022-07-20
  ** Initial version
