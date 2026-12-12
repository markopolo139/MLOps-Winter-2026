# VK_NV_glsl_shader

## Registry Metadata
- **Extension Name:** VK_NV_glsl_shader
- **Extension Number:** 13
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Piers Daniell @pdaniell-nv
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (0):** None
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_NV_GLSL_SHADER_SPEC_VERSION, VK_NV_GLSL_SHADER_EXTENSION_NAME, VK_ERROR_INVALID_SHADER_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2016-02-14
*IP Status*::
    No known IP claims.
*Contributors*::
  - Piers Daniell, NVIDIA

### Description

This extension allows GLSL shaders written to the `GL_KHR_vulkan_glsl`
extension specification to be used instead of SPIR-V.
The implementation will automatically detect whether the shader is SPIR-V or
GLSL, and compile it appropriately.

### Deprecation

Functionality in this extension is outside of the scope of Vulkan and is
better served by a compiler library such as
https://github.com/KhronosGroup/glslang[glslang].
No new implementations will support this extension, so applications should
not use it.

### Examples

*Example 1*

Passing in GLSL code

    char const vss[] =
        "#version 450 core\n"
        "layout(location = 0) in vec2 aVertex;\n"
        "layout(location = 1) in vec4 aColor;\n"
        "out vec4 vColor;\n"
        "void main()\n"
        "{\n"
        "    vColor = aColor;\n"
        "    gl_Position = vec4(aVertex, 0, 1);\n"
        "}\n"
    ;
    VkShaderModuleCreateInfo vertexShaderInfo = { VK_STRUCTURE_TYPE_SHADER_MODULE_CREATE_INFO };
    vertexShaderInfo.codeSize = sizeof vss;
    vertexShaderInfo.pCode = vss;
    VkShaderModule vertexShader;
    vkCreateShaderModule(device, &vertexShaderInfo, 0, &vertexShader);

### Version History

  * Revision 1, 2016-02-14 (Piers Daniell)
  ** Initial draft
