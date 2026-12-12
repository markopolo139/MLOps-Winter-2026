# VK_NV_push_constant_bank

## Registry Metadata
- **Extension Name:** VK_NV_push_constant_bank
- **Extension Number:** 581
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Vassili Nikolaev @vasnik1
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkPushConstantBankInfoNV, VkPhysicalDevicePushConstantBankFeaturesNV, VkPhysicalDevicePushConstantBankPropertiesNV
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (5):** VK_NV_PUSH_CONSTANT_BANK_SPEC_VERSION, VK_NV_PUSH_CONSTANT_BANK_EXTENSION_NAME, VK_STRUCTURE_TYPE_PUSH_CONSTANT_BANK_INFO_NV, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PUSH_CONSTANT_BANK_FEATURES_NV, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PUSH_CONSTANT_BANK_PROPERTIES_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2025-09-15
*Contributors*::
  - Pat Brown, NVIDIA
  - Piers Daniell, NVIDIA
  - Rodrigo Locatti, NVIDIA
  - Daniel Story, Nintendo

### Description

The `VK_NV_push_constant_bank` extension allows applications to specify
a bank and offset for push constants, enabling more flexible push constant
management in descriptor heap scenarios where shaders are able to access
different descriptors.

Traditional push constants are placed in a default location, but this
extension allows applications to specify which hardware constant bank to use
and at what offset within that bank.
This provides greater control over memory layout and enables more efficient
use of hardware resources in advanced descriptor heap configurations.

The extension integrates with `VK_EXT_descriptor_heap` by allowing
`VkPushConstantBankInfoNV` structures to be chained to
`VkDescriptorSetAndBindingMappingEXT`, `VkPushDataInfoEXT`,
`VkPushConstantsInfo`, or `VkIndirectCommandsLayoutTokenEXT`
structures, specifying the hardware bank where push constants should be
placed as part of the descriptor heap mapping configuration or push data
operations.

Key features include:

  * Bank and offset specification for push constant placement
  * Integration with descriptor heap mapping through structure chaining
  * Support for GLSL shader qualifiers for bank and offset specification in
    SPIR-V
  * Validation of bank bounds and alignment requirements
  * Compatibility with existing push constant API

The number of available push constant banks is implementation-dependent and
can be queried through separate limits in
`VkPhysicalDevicePushConstantBankPropertiesNV`:
`maxGraphicsPushConstantBanks` and `maxComputePushConstantBanks` for
non-descriptor heap usage, and `maxGraphicsPushDataBanks` and
`maxComputePushDataBanks` for descriptor heap scenarios.
Applications must ensure bank indices remain within the appropriate
implementation-defined range based on the shader type and usage context.

Shader support for banks and member offsets are defined by the
{spirv}/NV/SPV_NV_push_constant_bank.html[`SPV_NV_push_constant_bank`]
SPIR-V extension, which can be used with the
{GLSLregistry}/nv/GLSL_NV_push_constant_bank.txt[`GLSL_NV_push_constant_bank`]
GLSL extension.

### New SPIR-V Capabilities

  * <<spirvenv-capabilities-table-PushConstantBanksNV,
    `PushConstantBanksNV`>>

### New SPIR-V Decorations

  *  `BankNV`
  *  `MemberOffsetNV`

### Issues

None.

### Version History

  * Revision 1, 2025-09-15 (NVIDIA Vassili Nikolaev)
  ** Initial draft
