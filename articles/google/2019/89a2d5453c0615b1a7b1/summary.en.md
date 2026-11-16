---
article_id: 89a2d5453c0615b1a7b1
source_content_hash: 34d5cec0c81d159f5cba4e9eef26cca26f51488758434035b5464813be43dae8
source_summary_hash: 7aa42ec01b216ce6ec0badf02dfdad99180416721cb4377fc60511e3629b1386
generated_at: '2026-11-16T12:42:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Tag endpoint devices running Chrome as approved or blocked
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:44+00:00'
  input_hash: e8d0ee5fca39053058b6b571d565e55bdc98ad621fbe9151572a276c377d0612
---

# Control Access to Corporate Data on Chrome, Mac, and Windows Devices with Endpoint Verification

Admins can tag desktop devices with endpoint verification installed (Chromebooks and devices running the Chrome browser) as approved or blocked, and configure access levels accordingly in Access Context Manager, extending fine-grained control previously limited to mobile device management. Admins can also set whether newly registered devices require manual approval, and approve/block actions generate audit events in the Admin Console.

## Practical use

Admins can restrict access from lost or compromised devices, view device inventories, approve new devices based on internal criteria, and configure email notifications for approval requests.

## Evidence and limitations

Manual device verification is OFF by default and must be enabled at the domain or OU level; individual device access controls are ON by default. Full rollout began February 28, 2019; available to all G Suite editions.

[Source](https://workspaceupdates.googleblog.com/2019/02/endpoint-verification-corporate-data.html)
