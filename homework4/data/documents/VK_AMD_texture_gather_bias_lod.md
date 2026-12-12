# VK_AMD_texture_gather_bias_lod

## Registry Metadata
- **Extension Name:** VK_AMD_texture_gather_bias_lod
- **Extension Number:** 42
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Rex Xu @amdrexu
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkTextureLODGatherFormatPropertiesAMD
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_AMD_TEXTURE_GATHER_BIAS_LOD_SPEC_VERSION, VK_AMD_TEXTURE_GATHER_BIAS_LOD_EXTENSION_NAME, VK_STRUCTURE_TYPE_TEXTURE_LOD_GATHER_FORMAT_PROPERTIES_AMD

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-03-21
*IP Status*::
    No known IP claims.
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLregistry}/AMD/AMD_texture_gather_bias_lod.txt[`GL_AMD_texture_gather_bias_lod`]
*Contributors*::
  - Dominik Witczak, AMD
  - Daniel Rakos, AMD
  - Graham Sellers, AMD
  - Matthaeus G. Chajdas, AMD
  - Qun Lin, AMD
  - Rex Xu, AMD
  - Timothy Lottes, AMD

### Description

This extension adds two related features.

Firstly, support for the following SPIR-V extension in Vulkan is added:

  * `SPV_AMD_texture_gather_bias_lod`

Secondly, the extension allows the application to query which formats can be
used together with the new function prototypes introduced by the SPIR-V
extension.

### New SPIR-V Capabilities

  * <<spirvenv-capabilities-table-ImageGatherBiasLodAMD,
    `ImageGatherBiasLodAMD`>>

### Examples

struct VkTextureLODGatherFormatPropertiesAMD
{
    VkStructureType sType;
    const void*     pNext;
    VkBool32        supportsTextureGatherLODBiasAMD;
};

VkPhysicalDeviceImageFormatInfo2   formatInfo;
VkImageFormatProperties2           formatProps;
VkTextureLODGatherFormatPropertiesAMD textureLODGatherSupport;

textureLODGatherSupport.sType = VK_STRUCTURE_TYPE_TEXTURE_LOD_GATHER_FORMAT_PROPERTIES_AMD;
textureLODGatherSupport.pNext = nullptr;

formatInfo.sType  = VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_IMAGE_FORMAT_INFO_2;
formatInfo.pNext  = nullptr;
formatInfo.format = ...;
formatInfo.type   = ...;
formatInfo.tiling = ...;
formatInfo.usage  = ...;
formatInfo.flags  = ...;

formatProps.sType = VK_STRUCTURE_TYPE_IMAGE_FORMAT_PROPERTIES_2;
formatProps.pNext = &textureLODGatherSupport;

vkGetPhysicalDeviceImageFormatProperties2(physical_device, &formatInfo, &formatProps);

if (textureLODGatherSupport.supportsTextureGatherLODBiasAMD == VK_TRUE)
{
}
else
{
}

### Version History

  * Revision 1, 2017-03-21 (Dominik Witczak)
  ** Initial draft
