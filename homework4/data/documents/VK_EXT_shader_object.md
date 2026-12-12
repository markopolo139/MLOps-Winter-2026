# VK_EXT_shader_object

## Registry Metadata
- **Extension Name:** VK_EXT_shader_object
- **Extension Number:** 483
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Daniel Story @daniel-story
- **Platform:** cross-platform
- **Depends On:** ((VK_KHR_get_physical_device_properties2,VK_VERSION_1_1)+VK_KHR_dynamic_rendering),VK_VERSION_1_3
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (12):** VkShaderEXT, VkShaderCreateFlagBitsEXT, VkShaderCreateFlagsEXT, VkShaderCodeTypeEXT, VkPhysicalDeviceShaderObjectFeaturesEXT, VkPhysicalDeviceShaderObjectPropertiesEXT, VkShaderCreateInfoEXT, VkShaderRequiredSubgroupSizeCreateInfoEXT, VkVertexInputBindingDescription2EXT, VkVertexInputAttributeDescription2EXT, VkColorBlendEquationEXT, VkColorBlendAdvancedEXT
- **Introduced Commands (54):** vkCreateShadersEXT, vkDestroyShaderEXT, vkGetShaderBinaryDataEXT, vkCmdBindShadersEXT, vkCmdSetCullModeEXT, vkCmdSetFrontFaceEXT, vkCmdSetPrimitiveTopologyEXT, vkCmdSetViewportWithCountEXT, vkCmdSetScissorWithCountEXT, vkCmdBindVertexBuffers2EXT, vkCmdSetDepthTestEnableEXT, vkCmdSetDepthWriteEnableEXT, vkCmdSetDepthCompareOpEXT, vkCmdSetDepthBoundsTestEnableEXT, vkCmdSetStencilTestEnableEXT, vkCmdSetStencilOpEXT, vkCmdSetVertexInputEXT, vkCmdSetPatchControlPointsEXT, vkCmdSetRasterizerDiscardEnableEXT, vkCmdSetDepthBiasEnableEXT, vkCmdSetLogicOpEXT, vkCmdSetPrimitiveRestartEnableEXT, vkCmdSetTessellationDomainOriginEXT, vkCmdSetDepthClampEnableEXT, vkCmdSetPolygonModeEXT, vkCmdSetRasterizationSamplesEXT, vkCmdSetSampleMaskEXT, vkCmdSetAlphaToCoverageEnableEXT, vkCmdSetAlphaToOneEnableEXT, vkCmdSetLogicOpEnableEXT, vkCmdSetColorBlendEnableEXT, vkCmdSetColorBlendEquationEXT, vkCmdSetColorWriteMaskEXT, vkCmdSetRasterizationStreamEXT, vkCmdSetConservativeRasterizationModeEXT, vkCmdSetExtraPrimitiveOverestimationSizeEXT, vkCmdSetDepthClipEnableEXT, vkCmdSetSampleLocationsEnableEXT, vkCmdSetColorBlendAdvancedEXT, vkCmdSetProvokingVertexModeEXT, vkCmdSetLineRasterizationModeEXT, vkCmdSetLineStippleEnableEXT, vkCmdSetDepthClipNegativeOneToOneEXT, vkCmdSetViewportWScalingEnableNV, vkCmdSetViewportSwizzleNV, vkCmdSetCoverageToColorEnableNV, vkCmdSetCoverageToColorLocationNV, vkCmdSetCoverageModulationModeNV, vkCmdSetCoverageModulationTableEnableNV, vkCmdSetCoverageModulationTableNV, vkCmdSetShadingRateImageEnableNV, vkCmdSetRepresentativeFragmentTestEnableNV, vkCmdSetCoverageReductionModeNV, vkCmdSetDepthClampRangeEXT
- **Introduced Enums / Constants (17):** VK_EXT_SHADER_OBJECT_SPEC_VERSION, VK_EXT_SHADER_OBJECT_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_OBJECT_FEATURES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_OBJECT_PROPERTIES_EXT, VK_STRUCTURE_TYPE_SHADER_CREATE_INFO_EXT, VK_STRUCTURE_TYPE_VERTEX_INPUT_BINDING_DESCRIPTION_2_EXT, VK_STRUCTURE_TYPE_VERTEX_INPUT_ATTRIBUTE_DESCRIPTION_2_EXT, VK_STRUCTURE_TYPE_SHADER_REQUIRED_SUBGROUP_SIZE_CREATE_INFO_EXT, VK_OBJECT_TYPE_SHADER_EXT, VK_INCOMPATIBLE_SHADER_BINARY_EXT, VK_ERROR_INCOMPATIBLE_SHADER_BINARY_EXT, VK_SHADER_CREATE_ALLOW_VARYING_SUBGROUP_SIZE_BIT_EXT, VK_SHADER_CREATE_REQUIRE_FULL_SUBGROUPS_BIT_EXT, VK_SHADER_CREATE_NO_TASK_SHADER_BIT_EXT, VK_SHADER_CREATE_DISPATCH_BASE_BIT_EXT, VK_SHADER_CREATE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_EXT, VK_SHADER_CREATE_FRAGMENT_DENSITY_MAP_ATTACHMENT_BIT_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2023-03-30
*Interactions and External Dependencies*::
  - Interacts with ``VK_EXT_extended_dynamic_state``
  - Interacts with ``VK_EXT_extended_dynamic_state2``
  - Interacts with ``VK_EXT_extended_dynamic_state3``
  - Interacts with ``VK_EXT_vertex_input_dynamic_state``
*IP Status*::
    No known IP claims.
*Contributors*::
  - Piers Daniell, NVIDIA
  - Sandy Jamieson, Nintendo
  - Žiga Markuš, LunarG
  - Tobias Hector, AMD
  - Alex Walters, Imagination
  - Shahbaz Youssefi, Google
  - Ralph Potter, Samsung
  - Jan-Harald Fredriksen, ARM
  - Connor Abott, Valve
  - Arseny Kapoulkine, Roblox
  - Patrick Doane, Activision
  - Jeff Leger, Qualcomm
  - Stu Smith, AMD
  - Chris Glover, Google
  - Ricardo Garcia, Igalia
  - Faith Ekstrand, Collabora
  - Timur Kristóf, Valve
  - Caterina Shablia, Collabora
  - Daniel Koch, NVIDIA
  - Alyssa Rosenzweig, Collabora
  - Mike Blumenkrantz, Valve
  - Samuel Pitoiset, Valve
  - Qun Lin, AMD
  - Spencer Fricke, LunarG
  - Soroush Faghihi Kashani, Imagination

### Description

This extension introduces a new `VkShaderEXT` object type which
represents a single compiled shader stage.
Shader objects provide a more flexible alternative to `VkPipeline`
objects, which may be helpful in certain use cases.

### Examples

*Example 1*

Create linked pair of vertex and fragment shaders.

VkDevice device;

void* pVertexSpirv;
size_t vertexSpirvSize;

void* pFragmentSpirv;
size_t fragmentSpirvSize;

VkDescriptorSetLayout descriptorSetLayout;

VkShaderCreateInfoEXT shaderCreateInfos[2] =
{
    {
        .sType = VK_STRUCTURE_TYPE_SHADER_CREATE_INFO_EXT,
        .pNext = NULL,
        .flags = VK_SHADER_CREATE_LINK_STAGE_BIT_EXT,
        .stage = VK_SHADER_STAGE_VERTEX_BIT,
        .nextStage = VK_SHADER_STAGE_FRAGMENT_BIT,
        .codeType = VK_SHADER_CODE_TYPE_SPIRV_EXT,
        .codeSize = vertexSpirvSize,
        .pCode = pVertexSpirv,
        .pName = "main",
        .setLayoutCount = 1,
        .pSetLayouts = &descriptorSetLayout;
        .pushConstantRangeCount = 0,
        .pPushConstantRanges = NULL,
        .pSpecializationInfo = NULL
    },
    {
        .sType = VK_STRUCTURE_TYPE_SHADER_CREATE_INFO_EXT,
        .pNext = NULL,
        .flags = VK_SHADER_CREATE_LINK_STAGE_BIT_EXT,
        .stage = VK_SHADER_STAGE_FRAGMENT_BIT,
        .nextStage = 0,
        .codeType = VK_SHADER_CODE_TYPE_SPIRV_EXT,
        .codeSize = fragmentSpirvSize,
        .pCode = pFragmentSpirv,
        .pName = "main",
        .setLayoutCount = 1,
        .pSetLayouts = &descriptorSetLayout;
        .pushConstantRangeCount = 0,
        .pPushConstantRanges = NULL,
        .pSpecializationInfo = NULL
    }
};

VkResult result;
VkShaderEXT shaders[2];

result = vkCreateShadersEXT(device, 2, &shaderCreateInfos, NULL, shaders);
if (result != VK_SUCCESS)
{
}

Later, during command buffer recording, bind the linked shaders and draw.

VkCommandBuffer commandBuffer;

VkShaderEXT shaders[2];

const VkShaderStageFlagBits stages[2] =
{
    VK_SHADER_STAGE_VERTEX_BIT,
    VK_SHADER_STAGE_FRAGMENT_BIT
};

vkCmdBindShadersEXT(commandBuffer, 2, stages, shaders);

const VkShaderStageFlagBits unusedStages[3] =
{
    VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT,
    VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT,
    VK_SHADER_STAGE_GEOMETRY_BIT
};

vkCmdBindShadersEXT(commandBuffer, 3, unusedStages, NULL);

vkCmdDraw(commandBuffer, 3, 1, 0, 0);

*Example 2*

Create unlinked vertex, geometry, and fragment shaders.

VkDevice device;

void* pVertexSpirv[2];
size_t vertexSpirvSize[2];

void pGeometrySpirv;
size_t geometrySpirvSize;

void* pFragmentSpirv[2];
size_t fragmentSpirvSize[2];

VkDescriptorSetLayout descriptorSetLayout;

VkShaderCreateInfoEXT shaderCreateInfos[5] =
{
    {
        .sType = VK_STRUCTURE_TYPE_SHADER_CREATE_INFO_EXT,
        .pNext = NULL,
        .flags = 0,
        .stage = VK_SHADER_STAGE_GEOMETRY_BIT,
        .nextStage = VK_SHADER_STAGE_FRAGMENT_BIT,
        .codeType = VK_SHADER_CODE_TYPE_SPIRV_EXT,
        .codeSize = pGeometrySpirv,
        .pCode = geometrySpirvSize,
        .pName = "main",
        .setLayoutCount = 1,
        .pSetLayouts = &descriptorSetLayout;
        .pushConstantRangeCount = 0,
        .pPushConstantRanges = NULL,
        .pSpecializationInfo = NULL
    },
    {
        .sType = VK_STRUCTURE_TYPE_SHADER_CREATE_INFO_EXT,
        .pNext = NULL,
        .flags = 0,
        .stage = VK_SHADER_STAGE_VERTEX_BIT,
        .nextStage = VK_SHADER_STAGE_GEOMETRY_BIT,
        .codeType = VK_SHADER_CODE_TYPE_SPIRV_EXT,
        .codeSize = vertexSpirvSize[0],
        .pCode = pVertexSpirv[0],
        .pName = "main",
        .setLayoutCount = 1,
        .pSetLayouts = &descriptorSetLayout;
        .pushConstantRangeCount = 0,
        .pPushConstantRanges = NULL,
        .pSpecializationInfo = NULL
    },
    {
        .sType = VK_STRUCTURE_TYPE_SHADER_CREATE_INFO_EXT,
        .pNext = NULL,
        .flags = 0,
        .stage = VK_SHADER_STAGE_FRAGMENT_BIT,
        .nextStage = 0,
        .codeType = VK_SHADER_CODE_TYPE_SPIRV_EXT,
        .codeSize = fragmentSpirvSize[0],
        .pCode = pFragmentSpirv[0],
        .pName = "main",
        .setLayoutCount = 1,
        .pSetLayouts = &descriptorSetLayout;
        .pushConstantRangeCount = 0,
        .pPushConstantRanges = NULL,
        .pSpecializationInfo = NULL
    },
    {
        .sType = VK_STRUCTURE_TYPE_SHADER_CREATE_INFO_EXT,
        .pNext = NULL,
        .flags = 0,
        .stage = VK_SHADER_STAGE_FRAGMENT_BIT,
        .nextStage = 0,
        .codeType = VK_SHADER_CODE_TYPE_SPIRV_EXT,
        .codeSize = fragmentSpirvSize[1],
        .pCode = pFragmentSpirv[1],
        .pName = "main",
        .setLayoutCount = 1,
        .pSetLayouts = &descriptorSetLayout;
        .pushConstantRangeCount = 0,
        .pPushConstantRanges = NULL,
        .pSpecializationInfo = NULL
    },
    {
        .sType = VK_STRUCTURE_TYPE_SHADER_CREATE_INFO_EXT,
        .pNext = NULL,
        .flags = 0,
        .stage = VK_SHADER_STAGE_VERTEX_BIT,
        .nextStage = VK_SHADER_STAGE_GEOMETRY_BIT | VK_SHADER_STAGE_FRAGMENT_BIT,
        .codeType = VK_SHADER_CODE_TYPE_SPIRV_EXT,
        .codeSize = vertexSpirvSize[1],
        .pCode = pVertexSpirv[1],
        .pName = "main",
        .setLayoutCount = 1,
        .pSetLayouts = &descriptorSetLayout;
        .pushConstantRangeCount = 0,
        .pPushConstantRanges = NULL,
        .pSpecializationInfo = NULL
    }
};

VkResult result;
VkShaderEXT shaders[5];

result = vkCreateShadersEXT(device, 5, &shaderCreateInfos, NULL, shaders);
if (result != VK_SUCCESS)
{
}

Later, during command buffer recording, bind the linked shaders in different
combinations and draw.

VkCommandBuffer commandBuffer;

VkShaderEXT shaders[5];

const VkShaderStageFlagBits stages[3] =
{
    VK_SHADER_STAGE_FRAGMENT_BIT,
    VK_SHADER_STAGE_VERTEX_BIT,
    VK_SHADER_STAGE_GEOMETRY_BIT,
};

VkShaderEXT bindShaders[3] =
{
    shaders[2], // FS
    shaders[1], // VS
    shaders[0]  // GS
};

vkCmdBindShadersEXT(commandBuffer, 3, stages, bindShaders);

vkCmdDraw(commandBuffer, 3, 1, 0, 0);

const VkShaderStageFlagBits fragmentStage = VK_SHADER_STAGE_FRAGMENT_BIT;
vkCmdBindShadersEXT(commandBuffer, 1, &fragmentStage, &shaders[3]);

vkCmdDraw(commandBuffer, 3, 1, 0, 0);

const VkShaderStageFlagBits vertexStage = VK_SHADER_STAGE_VERTEX_BIT;
vkCmdBindShadersEXT(commandBuffer, 1, &vertexStage, &shaders[4]);

vkCmdDraw(commandBuffer, 3, 1, 0, 0);

### Version History

  * Revision 1, 2023-03-30 (Daniel Story)
  ** Initial draft
