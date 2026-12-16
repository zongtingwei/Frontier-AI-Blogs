---
article_id: 242a079b630ec9687919
source_content_hash: 2be5aa90a571ea4896190cfea1575aeb4780881e9677315a61848a574a1b550c
source_summary_hash: 5e9209be1bb1b37a352df2751fc2e727f754e6bafb4c59dcf81214dd0b7066f2
generated_at: '2026-12-16T03:43:42+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: These expanded filters help administrators trace suspicious activity
  across Workspace services by isolating events
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T03:43:42+00:00'
  input_hash: c1ebeeac34aa77941e0595aa481845d37ad27be264426827b0db8124458e712f
---

# Expanded nested filtering for Google Workspace log events in the Admin console

The blog introduced expanded nested filtering for applicable log data sources in the security investigation tool and the audit and investigation tool, through both the linear filter and the condition builder. Administrators can filter using four attribute groups: network info, resources, actor application info, and user device info. The new network info filter supports IP ASN, region code, and subdivision code, helping isolate suspicious activity linked to particular network regions, OAuth applications, resources, or managed and unmanaged devices. Full rollout to Rapid Release and Scheduled Release domains was scheduled to begin on December 15, 2026, with feature visibility taking one to three days.

## Practical use

Administrators can combine network, application, resource, and device conditions to narrow events across Workspace services during security investigations. There is no separate admin control: after rollout, the filters automatically appear in the filter menu and condition builder for applicable data sources, with no end-user setting or impact.

## Evidence and limitations

The feature is limited to Google Workspace editions eligible for Audit Log; the security investigation tool and classification labels are available only for select editions. Classification label filters remain limited to Drive and Gmail, Resource relation remains view-only, and each attribute group applies only to the data sources listed in the original post.

[Source](https://workspaceupdates.googleblog.com/2026/12/expanded-nested-filtering-across-google-Workspace-log-events-in-the-Admin-console.html)
