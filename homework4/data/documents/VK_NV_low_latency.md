# VK_NV_low_latency

## Registry Metadata
- **Extension Name:** VK_NV_low_latency
- **Extension Number:** 311
- **Type:** device
- **Author / Vendor:** NV
- **Contact:** Charles Hansen @cshansen
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** VK_NV_low_latency2
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (1):** VkQueryLowLatencySupportNV
- **Introduced Commands (7):** vkSetLatencySleepModeLegacyNV, vkLatencySleepLegacyNV, vkSetLatencyMarkerLegacyNV, vkGetLatencyTimingsLegacyNV, vkQueueNotifyOutOfBandLegacyNV, vkGetSleepStatusLegacyNV, vkShutdownLatencyDeviceLegacyNV
- **Introduced Enums / Constants (3):** VK_NV_LOW_LATENCY_SPEC_VERSION, VK_NV_LOW_LATENCY_EXTENSION_NAME, VK_STRUCTURE_TYPE_QUERY_LOW_LATENCY_SUPPORT_NV

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-06-26
*Contributors*::
  - Charles Hansen, NVIDIA
  - Will Campbell, NVIDIA

### Description

This extension adds the `VkQueryLowLatencySupportNV` structure, a
structure used to query support for NVIDIA Reflex.

Revision 2 adds entry points exposing the legacy NVIDIA Reflex
implementation.
These are only intended for use by compatibility layers, applications
should not call these methods directly.

There is currently no specification language written for this extension.
The links to APIs defined by the extension are to stubs that only include
generated content such as API declarations and implicit valid usage
statements.

### Stub API References

This is an undocumented legacy function and is superseded by the
`VK_NV_low_latency2` extension.

This is an undocumented legacy function and is superseded by the
`VK_NV_low_latency2` extension.

This is an undocumented legacy function and is superseded by the
`VK_NV_low_latency2` extension.

This is an undocumented legacy function and is superseded by the
`VK_NV_low_latency2` extension.

This is an undocumented legacy function and is superseded by the
`VK_NV_low_latency2` extension.

This is an undocumented legacy function and is superseded by the
`VK_NV_low_latency2` extension.

This is an undocumented legacy function and is superseded by the
`VK_NV_low_latency2` extension.

### Issues

1) Why does `VkQueryLowLatencySupportNV` have output parameters in an
input chain?

*RESOLVED*: We are stuck with this for legacy reasons - we are aware this is
bad behavior and this should not be used as a precedent for future
extensions.

### Version History

  * Revision 1, 2023-02-10 (Charles Hansen)
  ** Internal revisions

  * Revision 2, 2026-06-26 (Will Campbell)
  ** Added LegacyNV entry points
