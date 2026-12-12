# VK_EXT_headless_surface

## Registry Metadata
- **Extension Name:** VK_EXT_headless_surface
- **Extension Number:** 257
- **Type:** instance
- **Author / Vendor:** EXT
- **Contact:** Lisa Wu @chengtianww
- **Platform:** cross-platform
- **Depends On:** VK_KHR_surface
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (2):** VkHeadlessSurfaceCreateFlagsEXT, VkHeadlessSurfaceCreateInfoEXT
- **Introduced Commands (1):** vkCreateHeadlessSurfaceEXT
- **Introduced Enums / Constants (3):** VK_EXT_HEADLESS_SURFACE_SPEC_VERSION, VK_EXT_HEADLESS_SURFACE_EXTENSION_NAME, VK_STRUCTURE_TYPE_HEADLESS_SURFACE_CREATE_INFO_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2019-03-21
*IP Status*::
    No known IP claims.
*Contributors*::
  - Ray Smith, Arm

### Description

The `VK_EXT_headless_surface` extension is an instance extension.
It provides a mechanism to create `VkSurfaceKHR` objects independently
of any window system or display device.
The presentation operation for a swapchain created from a headless surface
is by default a no-op, resulting in no externally-visible result.

Because there is no real presentation target, future extensions can layer on
top of the headless surface to introduce arbitrary or customizable sets of
restrictions or features.
These could include features like saving to a file or restrictions to
emulate a particular presentation target.

This functionality is expected to be useful for application and driver
development because it allows any platform to expose an arbitrary or
customizable set of restrictions and features of a presentation engine.
This makes it a useful portable test target for applications targeting a
wide range of presentation engines where the actual target presentation
engines might be scarce, unavailable, or otherwise undesirable or
inconvenient to use for general Vulkan application development.

### Version History

  * Revision 1, 2019-03-21 (Ray Smith)
  ** Initial draft
