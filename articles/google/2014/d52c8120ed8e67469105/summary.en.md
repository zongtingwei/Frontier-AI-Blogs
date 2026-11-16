---
article_id: d52c8120ed8e67469105
source_content_hash: b794ea960d553eddae8eef81a6efcd5450b0f3f87e9e50068f5e936d47eb7bf6
source_summary_hash: 57e32176754afecd593aa2523ae345f1ce179e2872df6296d00f122c4bdffb68
generated_at: '2026-11-16T12:44:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: logging admin actions related to Google Apps Marketplace (GAM) apps
  in Admin console
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:51+00:00'
  input_hash: c0013bb00708ef3f0217093fe07b9f9655019f850b73428bc9df018ceebddbe0
---

# Additional audit-logging for Marketplace apps usage

The blog announced that admin actions related to Google Apps Marketplace (GAM) apps began being logged in the Admin console at the time. Admins could view logs for installing/uninstalling a GAM app and for granting/revoking data grants for an app, available in the Reporting section. The feature applied to both Rapid release and Scheduled release tracks.

## Practical use

Allows domain admins to trace GAM app installations, uninstallations, and data grant changes in the Admin console for auditing and troubleshooting.

## Evidence and limitations

The post only mentions logs for install/uninstall and data grant actions; no other audit events are described. Posted in June 2014, it reflects the feature state at that time.

[Source](https://workspaceupdates.googleblog.com/2014/06/additional-audit-logging-for.html)
