# VK_EXT_sample_locations

## Registry Metadata
- **Extension Name:** VK_EXT_sample_locations
- **Extension Number:** 144
- **Type:** device
- **Author / Vendor:** AMD
- **Contact:** Daniel Rakos @drakos-amd
- **Platform:** cross-platform
- **Depends On:** VK_KHR_get_physical_device_properties2,VK_VERSION_1_1
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan,vulkansc
- **Introduced Types / Structs (8):** VkSampleLocationEXT, VkSampleLocationsInfoEXT, VkAttachmentSampleLocationsEXT, VkSubpassSampleLocationsEXT, VkRenderPassSampleLocationsBeginInfoEXT, VkPipelineSampleLocationsStateCreateInfoEXT, VkPhysicalDeviceSampleLocationsPropertiesEXT, VkMultisamplePropertiesEXT
- **Introduced Commands (2):** vkCmdSetSampleLocationsEXT, vkGetPhysicalDeviceMultisamplePropertiesEXT
- **Introduced Enums / Constants (9):** VK_EXT_SAMPLE_LOCATIONS_SPEC_VERSION, VK_EXT_SAMPLE_LOCATIONS_EXTENSION_NAME, VK_IMAGE_CREATE_SAMPLE_LOCATIONS_COMPATIBLE_DEPTH_BIT_EXT, VK_STRUCTURE_TYPE_SAMPLE_LOCATIONS_INFO_EXT, VK_STRUCTURE_TYPE_RENDER_PASS_SAMPLE_LOCATIONS_BEGIN_INFO_EXT, VK_STRUCTURE_TYPE_PIPELINE_SAMPLE_LOCATIONS_STATE_CREATE_INFO_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SAMPLE_LOCATIONS_PROPERTIES_EXT, VK_STRUCTURE_TYPE_MULTISAMPLE_PROPERTIES_EXT, VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2017-08-02
*Contributors*::
  - Mais Alnasser, AMD
  - Matthaeus G. Chajdas, AMD
  - Maciej Jesionowski, AMD
  - Daniel Rakos, AMD
  - Slawomir Grajewski, Intel
  - Jeff Bolz, NVIDIA
  - Bill Licea-Kane, Qualcomm

### Description

This extension allows an application to modify the locations of samples
within a pixel used in rasterization.
Additionally, it allows applications to specify different sample locations
for each pixel in a group of adjacent pixels, which can increase
antialiasing quality (particularly if a custom resolve shader is used that
takes advantage of these different locations).

It is common for implementations to optimize the storage of depth values by
storing values that can be used to reconstruct depth at each sample
location, rather than storing separate depth values for each sample.
For example, the depth values from a single triangle may be represented
using plane equations.
When the depth value for a sample is needed, it is automatically evaluated
at the sample location.
Modifying the sample locations causes the reconstruction to no longer
evaluate the same depth values as when the samples were originally
generated, thus the depth aspect of a depth/stencil attachment must be
cleared before rendering to it using different sample locations.

Some implementations may need to evaluate depth image values while
performing image layout transitions.
To accommodate this, instances of the `VkSampleLocationsInfoEXT`
structure can be specified for each situation where an explicit or
automatic layout transition has to take place.
`VkSampleLocationsInfoEXT` can be chained from
`VkImageMemoryBarrier` structures to provide sample locations for layout
transitions performed by `vkCmdWaitEvents` and
`vkCmdPipelineBarrier` calls, and
`VkRenderPassSampleLocationsBeginInfoEXT` can be chained from
`VkRenderPassBeginInfo` to provide sample locations for layout
transitions performed implicitly by a render pass instance.

### Issues

1) When using with Dynamic Rendering, is there a
VkRenderPassSampleLocationsBeginInfoEXT equivalent struct

*RESOLVED*: No, there are no subpasses that need to have a sample location
set.

### Version History

  * Revision 1, 2017-08-02 (Daniel Rakos)
  ** Internal revisions
