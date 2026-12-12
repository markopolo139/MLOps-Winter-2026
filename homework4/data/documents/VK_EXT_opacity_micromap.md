# VK_EXT_opacity_micromap

## Registry Metadata
- **Extension Name:** VK_EXT_opacity_micromap
- **Extension Number:** 397
- **Type:** device
- **Author / Vendor:** EXT
- **Contact:** Christoph Kubisch @pixeljetstream, Eric Werness
- **Platform:** cross-platform
- **Depends On:** VK_KHR_acceleration_structure+(VK_KHR_synchronization2,VK_VERSION_1_3)
- **Promoted To:** VK_KHR_opacity_micromap
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** vulkan
- **Introduced Types / Structs (22):** VkMicromapTypeEXT, VkMicromapBuildInfoEXT, VkMicromapUsageEXT, VkMicromapCreateInfoEXT, VkMicromapEXT, VkBuildMicromapFlagBitsEXT, VkBuildMicromapFlagsEXT, VkCopyMicromapModeEXT, VkPhysicalDeviceOpacityMicromapFeaturesEXT, VkPhysicalDeviceOpacityMicromapPropertiesEXT, VkMicromapVersionInfoEXT, VkCopyMicromapToMemoryInfoEXT, VkCopyMemoryToMicromapInfoEXT, VkCopyMicromapInfoEXT, VkMicromapCreateFlagBitsEXT, VkMicromapCreateFlagsEXT, VkBuildMicromapModeEXT, VkMicromapBuildSizesInfoEXT, VkOpacityMicromapFormatEXT, VkAccelerationStructureTrianglesOpacityMicromapEXT, VkMicromapTriangleEXT, VkOpacityMicromapSpecialIndexEXT
- **Introduced Commands (14):** vkCreateMicromapEXT, vkDestroyMicromapEXT, vkCmdBuildMicromapsEXT, vkBuildMicromapsEXT, vkCopyMicromapEXT, vkCopyMicromapToMemoryEXT, vkCopyMemoryToMicromapEXT, vkWriteMicromapsPropertiesEXT, vkCmdCopyMicromapEXT, vkCmdCopyMicromapToMemoryEXT, vkCmdCopyMemoryToMicromapEXT, vkCmdWriteMicromapsPropertiesEXT, vkGetDeviceMicromapCompatibilityEXT, vkGetMicromapBuildSizesEXT
- **Introduced Enums / Constants (40):** VK_EXT_OPACITY_MICROMAP_SPEC_VERSION, VK_EXT_OPACITY_MICROMAP_EXTENSION_NAME, VK_STRUCTURE_TYPE_MICROMAP_BUILD_INFO_EXT, VK_STRUCTURE_TYPE_MICROMAP_VERSION_INFO_EXT, VK_STRUCTURE_TYPE_COPY_MICROMAP_INFO_EXT, VK_STRUCTURE_TYPE_COPY_MICROMAP_TO_MEMORY_INFO_EXT, VK_STRUCTURE_TYPE_COPY_MEMORY_TO_MICROMAP_INFO_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_OPACITY_MICROMAP_FEATURES_EXT, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_OPACITY_MICROMAP_PROPERTIES_EXT, VK_STRUCTURE_TYPE_MICROMAP_CREATE_INFO_EXT, VK_STRUCTURE_TYPE_MICROMAP_BUILD_SIZES_INFO_EXT, VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_TRIANGLES_OPACITY_MICROMAP_EXT, VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT, VK_ACCESS_2_MICROMAP_READ_BIT_EXT, VK_ACCESS_2_MICROMAP_WRITE_BIT_EXT, VK_QUERY_TYPE_MICROMAP_SERIALIZATION_SIZE_EXT, VK_QUERY_TYPE_MICROMAP_COMPACTED_SIZE_EXT, VK_OBJECT_TYPE_MICROMAP_EXT, VK_BUFFER_USAGE_MICROMAP_BUILD_INPUT_READ_ONLY_BIT_EXT, VK_BUFFER_USAGE_MICROMAP_STORAGE_BIT_EXT, VK_PIPELINE_CREATE_RAY_TRACING_OPACITY_MICROMAP_BIT_EXT, VK_GEOMETRY_INSTANCE_FORCE_OPACITY_MICROMAP_2_STATE_BIT_EXT, VK_GEOMETRY_INSTANCE_FORCE_OPACITY_MICROMAP_2_STATE_EXT, VK_GEOMETRY_INSTANCE_DISABLE_OPACITY_MICROMAPS_BIT_EXT, VK_GEOMETRY_INSTANCE_DISABLE_OPACITY_MICROMAPS_EXT, VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_OPACITY_MICROMAP_UPDATE_BIT_EXT, VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_OPACITY_MICROMAP_UPDATE_EXT, VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_DISABLE_OPACITY_MICROMAPS_BIT_EXT, VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_DISABLE_OPACITY_MICROMAPS_EXT, VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_OPACITY_MICROMAP_DATA_UPDATE_BIT_EXT, VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_OPACITY_MICROMAP_DATA_UPDATE_EXT, VK_OPACITY_MICROMAP_FORMAT_2_STATE_EXT, VK_OPACITY_MICROMAP_FORMAT_4_STATE_EXT, VK_OPACITY_MICROMAP_SPECIAL_INDEX_FULLY_TRANSPARENT_EXT, VK_OPACITY_MICROMAP_SPECIAL_INDEX_FULLY_OPAQUE_EXT, VK_OPACITY_MICROMAP_SPECIAL_INDEX_FULLY_UNKNOWN_TRANSPARENT_EXT, VK_OPACITY_MICROMAP_SPECIAL_INDEX_FULLY_UNKNOWN_OPAQUE_EXT, VK_PIPELINE_CREATE_2_RAY_TRACING_OPACITY_MICROMAP_BIT_EXT, VK_BUFFER_USAGE_2_MICROMAP_BUILD_INPUT_READ_ONLY_BIT_EXT, VK_BUFFER_USAGE_2_MICROMAP_STORAGE_BIT_EXT

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2022-08-24
*Interactions and External Dependencies*::
  - This extension provides API support for
    {GLSLregistry}/ext/GLSL_EXT_opacity_micromap.txt[`GLSL_EXT_opacity_micromap`]
*Contributors*::
  - Christoph Kubisch, NVIDIA
  - Eric Werness, NVIDIA
  - Josh Barczak, Intel
  - Stu Smith, AMD

### Description

When adding transparency to a ray traced scene, an application can choose
between further tessellating the geometry or using an any-hit shader to
allow the ray through specific parts of the geometry.
These options have the downside of either significantly increasing memory
consumption or adding runtime overhead to run shader code in the middle of
traversal, respectively.

This extension adds the ability to add an _opacity micromap_ to geometry
when building an acceleration structure.
The opacity micromap compactly encodes opacity information which can be read
by the implementation to mark parts of triangles as opaque or transparent.
The format is externally visible to allow the application to compress its
internal geometry and surface representations into the compressed format
ahead of time.
The compressed format subdivides each triangle into a set of subtriangles,
each of which can be assigned either two or four opacity values.
These opacity values can control if a ray hitting that subtriangle is
treated as an opaque hit, complete miss, or possible hit, depending on the
controls described in Ray Opacity Micromap.

This extension provides:

  * a `VkMicromapEXT` structure to store the micromap,
  * functions similar to acceleration structure build functions to build the
    opacity micromap array, and
  * a structure to extend
    `VkAccelerationStructureGeometryTrianglesDataKHR` to attach a
    micromap to the geometry of the acceleration structure.

### Promotion to VK_KHR_opacity_micromap

Functionality in this extension is included in VK_KHR_opacity_micromap.
The type, enum and command names are still aliases of the KHR functionality
with some exceptions.

While most application-visible functionality is available through both
extensions, two notable differences to be aware of are:

  * The `hostMicromapCommands` feature and its associated host-side
    build, copy, and query commands are only exposed by
    `VK_EXT_opacity_micromap`; those commands are <<legacy-host-builds,
    legacy>> and are not included in `VK_KHR_opacity_micromap.`

  * The two extensions differ in how opacity micromap data is consumed by
    ray query traversal.
    With `VK_EXT_opacity_micromap` enabled, opacity micromap data
    present in the acceleration structure is always consumed.
    With only `VK_KHR_opacity_micromap` enabled and its `micromap`
    feature enabled, opacity micromap data is consumed only when the shader
    declares the `OpacityMicromapIdKHR` execution mode with its
    specialization-constant operand equal to `VK_TRUE.`
    If both extensions are enabled, the `VK_EXT_opacity_micromap`
    behavior applies and the execution mode is not required.
    Traversal initiated by <<glossary-pipeline-trace-ray, pipeline trace
    ray>> instructions is unaffected by this difference; it requires
    `VK_PIPELINE_CREATE_RAY_TRACING_OPACITY_MICROMAP_BIT_KHR` under
    either extension.

See the VK_KHR_opacity_micromap proposal for details on the differences.

### Reference Code

uint32_t BarycentricsToSpaceFillingCurveIndex(float u, float v, uint32_t level)
{
    u = clamp(u, 0.0f, 1.0f);
    v = clamp(v, 0.0f, 1.0f);

    uint32_t iu, iv, iw;

    float fu = u * (1u << level);
    float fv = v * (1u << level);

    iu = (uint32_t)fu;
    iv = (uint32_t)fv;

    float uf = fu - float(iu);
    float vf = fv - float(iv);

    if (iu >= (1u << level)) iu = (1u << level) - 1u;
    if (iv >= (1u << level)) iv = (1u << level) - 1u;

    uint32_t iuv = iu + iv;

    if (iuv >= (1u << level))
        iu -= iuv - (1u << level) + 1u;

    iw = ~(iu + iv);

    if (uf + vf >= 1.0f && iuv < (1u << level) - 1u) --iw;

    uint32_t b0 = ~(iu ^ iw);
    b0 &= ((1u << level) - 1u);
    uint32_t t = (iu ^ iv) & b0;

    uint32_t f = t;
    f ^= f >> 1u;
    f ^= f >> 2u;
    f ^= f >> 4u;
    f ^= f >> 8u;
    uint32_t b1 = ((f ^ iu) & ~b0) | t;

    b0 = (b0 | (b0 << 8u)) & 0x00ff00ffu;
    b0 = (b0 | (b0 << 4u)) & 0x0f0f0f0fu;
    b0 = (b0 | (b0 << 2u)) & 0x33333333u;
    b0 = (b0 | (b0 << 1u)) & 0x55555555u;
    b1 = (b1 | (b1 << 8u)) & 0x00ff00ffu;
    b1 = (b1 | (b1 << 4u)) & 0x0f0f0f0fu;
    b1 = (b1 | (b1 << 2u)) & 0x33333333u;
    b1 = (b1 | (b1 << 1u)) & 0x55555555u;

    return b0 | (b1 << 1u);
}

### Issues

(1) Is the build actually similar to an acceleration structure build?
  * Resolved: The build should be much lighter-weight than an acceleration
    structure build, but the infrastructure is similar enough that it makes
    sense to keep the concepts compatible.

(2) Why does VkMicromapUsageEXT not have type/pNext?
  * Resolved: There can be a very large number of these structures, so
    doubling the size of these can be significant memory consumption.
    Also, an application may be loading these directly from a file which is
    more compatible with it being a flat structure.
    The including structures are extensible and are probably a more suitable
    place to add extensibility.

(3) Why is there a SPIR-V extension?
  * Resolved: There is a ray flag.
    To be consistent with how the existing ray tracing extensions work that
    ray flag needs its own extension.

(4) Should there be indirect micromap build?
  * Resolved: Not for now.
    There is more in-depth usage metadata required and it seems less likely
    that something like a GPU culling system would need to change the counts
    for a micromap.

(5) Should micromaps have a micromap device address?
  * Resolved: There is no need right now (can just use the handle) but that
    is a bit different from acceleration structures, though the two are not
    completely parallel in their usage.

(6) Why are the alignment requirements defined as a mix of hardcoded values
and caps?
  * Resolved: This is most parallel with the definition of
    ``VK_KHR_acceleration_structure`` and maintaining commonality makes
    it easier for applications to share memory.

### Version History

  * Revision 2, 2022-06-22 (Eric Werness)
  ** EXTify and clean up for discussion
  * Revision 1, 2022-01-01 (Eric Werness)
  ** Initial revision
