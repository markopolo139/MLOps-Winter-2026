# VK_SEC_throttle_hint

## Registry Metadata
- **Extension Name:** VK_SEC_throttle_hint
- **Extension Number:** 675
- **Type:** device
- **Author / Vendor:** SEC
- **Contact:** Ralph Potter gitlab:@r_potter
- **Platform:** cross-platform
- **Depends On:** None
- **Promoted To:** None
- **Deprecated By:** None
- **Obsoleted By:** None
- **Provisional:** No
- **Ratified:** N/A
- **Introduced Types / Structs (3):** VkThrottleHintTypeSEC, VkThrottleHintSubmitInfoSEC, VkPhysicalDeviceThrottleHintFeaturesSEC
- **Introduced Commands (0):** None
- **Introduced Enums / Constants (4):** VK_SEC_THROTTLE_HINT_SPEC_VERSION, VK_SEC_THROTTLE_HINT_EXTENSION_NAME, VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_THROTTLE_HINT_FEATURES_SEC, VK_STRUCTURE_TYPE_THROTTLE_HINT_SUBMIT_INFO_SEC

## Specification Notes

### Other Extension Metadata

*Last Modified Date*::
    2026-04-09
*IP Status*::
    No known IP claims.
*Contributors*::
  - Jonghyuk Eun, Samsung
  - Minyoung Son, Samsung
  - Jihyoung Hong, Samsung
  - Pavan Lanka, Samsung
  - Ralph Potter, Samsung

### Description

This extension is intended to convey throttle hints to the device, but does
not specify the throttling behavior or any minimum guarantees.
This extension is intended to communicate information from layered API
implementations such as ANGLE to internal proprietary system schedulers.

It has no behavioral implications beyond enabling more intelligent behavior
from the system scheduler.

Application developers should avoid using this extension.
It is documented solely for the benefit of tools and layer developers, who
may need to manipulate `pNext` chains that include these structures.

There is currently no specification language written for this extension.
The links to APIs defined by the extension are to stubs that only include
generated content such as API declarations and implicit valid usage
statements.

This extension is only intended for use in specific embedded environments
with known implementation details, and is therefore undocumented.

### Stub API References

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

  * Revision 1, 2026-04-09 (Ralph Potter)
  ** Initial specification
