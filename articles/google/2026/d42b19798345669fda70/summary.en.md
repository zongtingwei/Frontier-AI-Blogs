---
article_id: d42b19798345669fda70
source_content_hash: fe5824161ad7a2d68e6ae4cb0188e89b0d34e4ea99471cde423a6fbfd6477b4a
source_summary_hash: 0a9562f14bbfa6a136ab5063df70389ebdd823353ba9c1586e0a2f3056115984
generated_at: '2026-11-18T03:09:38+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: When the session maps to a known device, they can also see which device
  it came from
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-18T03:09:38+00:00'
  input_hash: ef423d50a3c9a9591d7f87e9a005486a971094a9107cf50652d09e3d5f1fa5a0
---

# Google Classroom Admin Logs Add Application and Device Fields

The blog describes adding Actor application name and User device ID columns to Classroom logs in both the audit and investigation tool and the security investigation tool. These complement the Resources column and filter available since October, which identify affected classes, class work, and student submissions. Administrators can distinguish actions by Classroom users from those by third-party apps and, when a session maps to a known device, inspect its type and OS version alongside affected resources. Resources appears by default, while the new columns must be added through Manage columns.

## Practical use

Helps administrators determine whether a person or connected app made a change and trace actions such as creating class work or publishing announcements to a device and affected class resources.

## Evidence and limitations

There are no admin or end-user controls. The announcement said the feature was available to Rapid and Scheduled Release domains at publication. It applied to Education Fundamentals, Standard, and Plus, plus Nonprofits; the columns appear in the security investigation tool only for editions that include it, such as Education Standard and Plus.

[Source](https://workspaceupdates.googleblog.com/2026/11/more-detail-google-classroom-log-events-admin.html)
