---
article_id: ce6beefdaae8b53abfd3
source_content_hash: 1ade2eaceb9a654bca3a9f734d8ffc69f5d32b1fc860c2838c089fabf062d279
source_summary_hash: 21dd2bc3b1ae3f28aca844fc4379d788f10cb94918d140472394b2ab6098ae2b
generated_at: '2026-11-16T12:53:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This information can still be found by going to the device detail page
  under the Calendar card
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:44+00:00'
  input_hash: cf890daec6496cf4bfb968b7e014a2a48d80db284663a6fac434e9b36d418bb2
---

# Certain Google Meet hardware information will no longer be accessible on the Admin console

The blog describes changes to how certain Google Meet hardware information can be accessed: exports from the Meet Devices list page will no longer include the fields assignedCalendarGeneratedResourceName, assignedRoomResourceName, assignedRoomBuilding, and assignedRoomFloor, and hardware-issue email alerts will no longer include the "Asset location" value. The information remains available on the device detail page under the Calendar card, or via the resources.calendars.list method in the Admin SDK API using the resource calendar email. The change began gradual rollout on January 2, 2024, affects all Workspace customers with Meet hardware devices, and requires no end-user action.

## Practical use

Admins can anticipate changes to exports and alert emails, and switch to the device detail page or Admin SDK API to retrieve meeting-room location information without disrupting workflows.

## Evidence and limitations

API queries require the resource calendar email; details are governed by the official Help Center documentation.

[Source](https://workspaceupdates.googleblog.com/2023/12/certain-google-meet-hardware-information-no-longer-accessible-on-admin-console.html)
