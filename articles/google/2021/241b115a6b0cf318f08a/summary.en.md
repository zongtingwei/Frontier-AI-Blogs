---
article_id: 241b115a6b0cf318f08a
source_content_hash: c3c7b1256fa6f678ca855f2eccddb750108b8b2de3a70e72b4ec7cabe1e5f954
source_summary_hash: 40d0af1210a5c43bced67937b5e24e11bf0e25c19092f94e367bdc011c7d2e4e
generated_at: '2026-11-16T12:45:04+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Enabling the Require enrollment privilege policy for your organization
  will require any user attempting to provision a new device
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:04+00:00'
  input_hash: 10b39f5d94bee1398872c1d23f63af82473d48e1212fa1bfd9440f9a1a425234
---

# New Enrollment Privilege and Naming Updates for Google Meet Hardware

The blog introduced the “Enroll Google Meet hardware” administrator privilege and a policy that can require it for registering new devices; users without the privilege are blocked during setup and no license is consumed. The Admin console also renamed “Chromebox for meetings” references to “Google Meet hardware” and combined device settings into one tab.

## Practical use

Administrators can restrict who registers new Meet hardware, prevent unauthorized enrollment from consuming licenses, and manage devices through more consistent naming and settings.

## Evidence and limitations

The privilege and enforcement policy apply only to the entire organization, not groups or organizational units, and affect future devices only. The feature was for Workspace customers with Google Meet hardware licenses.

[Source](https://workspaceupdates.googleblog.com/2021/07/new-enrollment-privilege-google-meet-hardware.html)
