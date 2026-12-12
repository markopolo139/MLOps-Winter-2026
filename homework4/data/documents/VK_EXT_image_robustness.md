# VK_EXT_image_robustness

## Registry Metadata
- **Extension Name:** VK_EXT_image_robustness
- **Extension Number:** 336
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Graeme Leese @gnl21
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** VK_VERSION_1_3
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkansc
- **Introduced Types / Structs (1):** VkPhysicalDeviceImageRobustnessFeaturesEXT
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (3):** VK_EXT_IMAGE_ROBUSTNESS_SPEC_VERSION, VK_EXT_IMAGE_ROBUSTNESS_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_IMAGE_ROBUSTNESS_FEATURES_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2020-04-27
*IP Status*::
    No known IP claims.
*Contributors*::
  - Graeme Leese, Broadcom
  - Jan-Harald Fredriksen, ARM
  - Jeff Bolz, NVIDIA
  - Spencer Fricke, Samsung
  - Courtney Goeltzenleuchter, Google
  - Slawomir Cygan, Intel

### Description

This extension adds stricter requirements for how out of bounds reads from
images are handled.
Rather than returning poison, most out of bounds
reads return R, G, and B values of zero and alpha values of either zero or
one.
Components not present in the image format may be set to zero or to values
based on the format as described in images-component-substitution.

### Promotion to Vulkan 1.3

Vulkan APIs in this extension are included in core Vulkan 1.3, with the EXT
suffix omitted.
External interactions defined by this extension, such as SPIR-V token names,
retain their original names.
The original Vulkan API names are still available as aliases of the core
functionality.

### Issues

1. How does this extension differ from VK_EXT_robustness2?

The guarantees provided by this extension are a subset of those provided by
the robustImageAccess2 feature of VK_EXT_robustness2.
Where this extension allows return values of (0, 0, 0, 0) or (0, 0, 0, 1),
robustImageAccess2 requires that a particular value dependent on the image
format be returned.
This extension provides no guarantees about the values returned for an
access to an invalid Lod.

### Examples

None.

### Version History

  * Revision 1, 2020-04-27 (Graeme Leese)
  * Initial draft
