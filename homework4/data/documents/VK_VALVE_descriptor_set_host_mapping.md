# VK_VALVE_descriptor_set_host_mapping

## Registry Metadata
- **Extension Name:** VK_VALVE_descriptor_set_host_mapping
- **Extension Number:** 421
- **Type:** device
- **Author / Vendor:** VALVE
- **Contact:** Hans-Kristian Arntzen @HansKristian-Work
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkPhysicalDeviceDescriptorSetHostMappingFeaturesVALVE, VkDescriptorSetBindingReferenceVALVE, VkDescriptorSetLayoutHostMappingInfoVALVE
- **Introduced Commands (2):** vkGetDescriptorSetLayoutHostMappingInfoVALVE, vkGetDescriptorSetHostMappingVALVE
- **Introduced Enums / Constants (5):** VK_VALVE_DESCRIPTOR_SET_HOST_MAPPING_SPEC_VERSION, VK_VALVE_DESCRIPTOR_SET_HOST_MAPPING_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DESCRIPTOR_SET_HOST_MAPPING_FEATURES_VALVE, VK_STRUCTURE_TYPE_DESCRIPTOR_SET_BINDING_REFERENCE_VALVE, VK_STRUCTURE_TYPE_DESCRIPTOR_SET_LAYOUT_HOST_MAPPING_INFO_VALVE

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-02-22
*IP Status*::
    No known IP claims.
*Contributors*::
  - Hans-Kristian Arntzen, Valve

### Description

This extension allows applications to directly query a host pointer for a
`VkDescriptorSet` which can be used to copy descriptors between
descriptor sets without the use of an API command.
Memory offsets and sizes for descriptors can be queried from a
`VkDescriptorSetLayout` as well.

There is currently no specification language written for this extension.
The links to APIs defined by the extension are to stubs that only include
generated content such as API declarations and implicit valid usage
statements.

This extension is only intended for use in specific embedded environments
with known implementation details, and is therefore undocumented.

### Stub API References

There is currently no specification language written for this command.
This section acts only as placeholder and to avoid dead links in the
Specification and reference pages.

There is currently no specification language written for this command.
This section acts only as placeholder and to avoid dead links in the
Specification and reference pages.

There is currently no specification language written for this type.
This section acts only as placeholder and to avoid dead links in the
Specification and reference pages.

There is currently no specification language written for this type.
This section acts only as placeholder and to avoid dead links in the
Specification and reference pages.

There is currently no specification language written for this type.
This section acts only as placeholder and to avoid dead links in the
Specification and reference pages.

### Version History

  * Revision 1, 2022-02-22 (Hans-Kristian Arntzen)
  ** Initial specification
