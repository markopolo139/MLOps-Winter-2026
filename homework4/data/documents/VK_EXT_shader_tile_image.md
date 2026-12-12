# VK_EXT_shader_tile_image

## Registry Metadata
- **Extension Name:** VK_EXT_shader_tile_image
- **Extension Number:** 396
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Jan-Harald Fredriksen @janharaldfredriksen-arm
- **Platform:** cross-platform
- **Depends On:** VK_VERSION_1_3
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (2):** VkPhysicalDeviceShaderTileImageFeaturesEXT, VkPhysicalDeviceShaderTileImagePropertiesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_EXT_SHADER_TILE_IMAGE_SPEC_VERSION, VK_EXT_SHADER_TILE_IMAGE_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_TILE_IMAGE_FEATURES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_TILE_IMAGE_PROPERTIES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-03-23
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - This extension provides API support for
    https://raw.githubusercontent.com/KhronosGroup/GLSL/main/extensions/ext/GLSL_EXT_shader_tile_image.txt[`GL_EXT_shader_tile_image`]
*Contributors*::
  - Sandeep Kakarlapudi, Arm
  - Jan-Harald Fredriksen, Arm
  - James Fitzpatrick, Imagination
  - Andrew Garrard, Imagination
  - Jeff Leger, Qualcomm
  - Huilong Wang, Huawei
  - Graeme Leese, Broadcom
  - Hans-Kristian Arntzen, Valve
  - Tobias Hector, AMD
  - Jeff Bolz, NVIDIA
  - Shahbaz Youssefi, Google

### Description

This extension allows fragment shader invocations to read color, depth, and
stencil values at their pixel location in rasterization order.
The functionality is only available when using dynamic render passes
introduced by VK_KHR_dynamic_rendering.
Example use cases are programmable blending and deferred shading.

See  fragment shader tile image reads for
more information.

### Issues

None.

### Examples

Color read example.
layout( location = 0 /* aliased to color attachment 0 */ ) tileImageEXT highp attachmentEXT color0;
layout( location = 1 /* aliased to color attachment 1 */ ) tileImageEXT highp attachmentEXT color1;

layout( location = 0 ) out vec4 fragColor;

void main()
{
    vec4 value = colorAttachmentReadEXT(color0) + colorAttachmentReadEXT(color1);
    fragColor = value;
}

Depth & Stencil read example.
void main()
{
    highp float last_depth = depthAttachmentReadEXT();
    lowp uint last_stencil = stencilAttachmentReadEXT();

}

### Version History

  * Revision 1, 2023-03-23 (Sandeep Kakarlapudi)
  ** Initial version
