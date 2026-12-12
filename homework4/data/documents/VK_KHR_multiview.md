# VK_KHR_multiview

## Registry Metadata
- **Extension Name:** VK_KHR_multiview
- **Extension Number:** 54
- **Type:** device
- **Author / Vendor:** KHR
- **Contact:** Jeff Bolz @jeffbolznv
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_1
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (3):** VkRenderPassMultiviewCreateInfoKHR, VkPhysicalDeviceMultiviewFeaturesKHR, VkPhysicalDeviceMultiviewPropertiesKHR
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (6):** VK_KHR_MULTIVIEW_SPEC_VERSION, VK_KHR_MULTIVIEW_EXTENSION_NAME, VK_STRUCTURE_TYPE_RENDER_PASS_MULTIVIEW_CREATE_INFO_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MULTIVIEW_FEATURES_KHR, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MULTIVIEW_PROPERTIES_KHR, VK_DEPENDENCY_VIEW_LOCAL_BIT_KHR

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2016-10-28
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/ext/GL_EXT_multiview.txt[`GL_EXT_multiview`]
*Contributors*::
  - Jeff Bolz, NVIDIA

### Description

This extension has the same goal as the OpenGL ES `GL_OVR_multiview`
extension.
Multiview is a rendering technique originally designed for VR where it is
more efficient to record a single set of commands to be executed with
slightly different behavior for each "`view`".

It includes a concise way to declare a render pass with multiple views, and
gives implementations freedom to render the views in the most efficient way
possible.
This is done with a multiview configuration specified during <<renderpass,
render pass>> creation with the `VkRenderPassMultiviewCreateInfo` passed
into `VkRenderPassCreateInfo`::`pNext.`

This extension enables the use of the
{spirv}/KHR/SPV_KHR_multiview.html[`SPV_KHR_multiview`] shader extension,
which adds a new `ViewIndex` built-in type that allows shaders to control
what to do for each view.
If using GLSL there is also the
{GLSLregistry}/ext/GL_EXT_multiview.txt[`GL_EXT_multiview`] extension that
introduces a `highp int gl_ViewIndex;` built-in variable for vertex,
tessellation, geometry, and fragment shaders.

### Promotion to Vulkan 1.1

All functionality in this extension is included in core Vulkan 1.1, with the
KHR suffix omitted.
The original type, enum, and command names are still available as aliases of
the core functionality.

### New Built-In Variables

  * `ViewIndex`

### New SPIR-V Capabilities

  *  `MultiView`

### Additional Resources

  * https://devblogs.nvidia.com/turing-multi-view-rendering-vrworks['NVIDIA
    blog post']
  * https://developer.arm.com/community/arm-community-blogs/b/mobile-graphics-and-gaming-blog/posts/optimizing-virtual-reality-understanding-multiview['ARM
    blog post']

### Version History

  * Revision 1, 2016-10-28 (Jeff Bolz)
  ** Internal revisions
