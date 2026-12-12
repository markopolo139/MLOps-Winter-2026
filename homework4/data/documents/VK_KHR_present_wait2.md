# VK_KHR_present_wait2

## Registry Metadata
- **Extension Name:** VK_KHR_present_wait2
- **Extension Number:** 481
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Daniel Stone
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_surface_capabilities2+VK_KHR_surface+VK_KHR_swapchain+VK_KHR_present_id2
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (3):** VkSurfaceCapabilitiesPresentWait2KHR, VkPhysicalDevicePresentWait2FeaturesKHR, VkPresentWait2InfoKHR
- **Introduced Commands (1):** vkWaitForPresent2KHR
- **Introduced Enums / Constants (6):** VK_KHR_PRESENT_WAIT_2_SPEC_VERSION, VK_KHR_PRESENT_WAIT_2_EXTENSION_NAME, VK_SWAPCHAIN_CREATE_PRESENT_WAIT_2_BIT_KHR, VK_STRUCTURE_TYPE_SURFACE_CAPABILITIES_PRESENT_WAIT_2_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PRESENT_WAIT_2_FEATURES_KHR, VK_STRUCTURE_TYPE_PRESENT_WAIT_2_INFO_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-05-30
*IP Status*::
    No known IP claims.
*Contributors*::
  - Hans-Kristian Arntzen, Valve
  - James Jones, NVIDIA
  - Daniel Stone, Collabora
  - Derek Foreman, Collabora
  - _contributors to ``VK_KHR_present_wait``_

### Description

This device extension allows an application that uses the
``VK_KHR_swapchain`` extension to wait for present operations to
complete.
An application can use this to monitor and control the pacing of the
application by managing the number of outstanding images yet to be
presented.

### Issues

1) When does the wait finish?

*RESOLVED*.
The wait request will complete when the timeout expires, or after the
corresponding presentation request has either taken effect within the
presentation engine or has been replaced without presentation.
Additionally, a wait may complete immediately if the swapchain becomes out
of date.

In circumstances outside the application's control, this wait may be
particularly long.
For example, a user session may have the display locked and switched off for
multiple days.
During this time, the latest image presented through the WSI will never be
presented to the user (because nothing is being presented), or replaced
(because nothing newer has been queued by the application).
Each operating system may have a separate mechanism to inform the
application of states such as these, however it is out of scope of the
Vulkan WSI.

There is no requirement for any precise timing relationship between the
presentation of the image to the user and the end of the wait.

This extension is not intended for time-to-light estimation, which is better
solved by a separate extension dedicated to present-timing feedback for
audio/visual/input synchronization.

2) Should this use fences or other existing synchronization mechanism?

*RESOLVED*.
VkFence is a legacy primitive.
Building a new API around a legacy primitive is undesirable.

Other existing synchronization mechanisms may lack a platform-provided
framework for sharing synchronization objects between display and render
drivers.

For these reasons, this extension will provide a separate synchronization
API.

3) Should this extension share present identification with other extensions?

*RESOLVED*.
Yes.
A new extension, ``VK_KHR_present_id2``, should be created to provide a
shared structure for presentation identifiers.

4) What happens when presentations complete out of order with respect to
calls to vkQueuePresent? This could happen if the semaphores for the
presentations were ready out of order.

*OPTION A*: Require that when a PresentId is set that the driver ensure that
images are always presented in the order of calls to vkQueuePresent.

*OPTION B*: Finish both waits when the earliest present completes.
This will complete the later present wait earlier than the actual
presentation.
This should be the easiest to implement as the driver need only track the
largest present ID completed.
This is also the 'natural' consequence of interpreting the existing
vkWaitForPresentKHR specification.

*OPTION C*: Finish both waits when both have completed.
This will complete the earlier presentation later than the actual
presentation time.
This is allowed by the current specification as there is no precise timing
requirement for when the presentId value is updated.
This requires slightly more complexity in the driver as it will need to
track all outstanding presentId values.

*OPTION D*: The order of completion between outstanding
`vkWaitForPresent2KHR` calls is always undefined.
However, a `VK_SUCCESS` return value in
`VkPresentWait2InfoKHR`::`presentId` implies that future calls to
`vkWaitForPresent2KHR` where
`VkPresentWait2InfoKHR`::`presentId` is less than or equal to N will
complete immediately.

*RESOLVED*.
*OPTION D*: This option ensures implementations do not need to create
complex internal queues to generate signals in the right order.

5) Should this extension deviate from ``VK_KHR_present_wait`` and
require the presentation engine to provide the presentId values?

*RESOLVED*.
No.
This extension is intended to be a bugfix of ``VK_KHR_present_wait``,
and existing low-latency apis require an application provided id.
At least on some platforms, a mapping mechanism would be required to
translate between presentation engine and application ids.
This exceeds the intended scope of this extension.

When needed in the future, we can introduce an independent presentation
engine driven id and a mechanism for mapping presentation engine ids to
application provided ids.

### Examples

### Version History

  * Revision 1, 2022-10-05 (Daniel Stone)
  ** Repurposed from VK_KHR_present_wait to be based on surface capabilities
  ** Reworded wait finish section to avoid time-to-light
