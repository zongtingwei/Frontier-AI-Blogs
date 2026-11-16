---
article_id: e3b34dca226ac3c66f07
source_content_hash: e61b7ae517ee6c4fa6f0463c067af567efcc4c924eda8c036cfb80db7fec3d40
source_summary_hash: 729e7aaf727a239c96803df2a1397ceebcb57f782d285ed33a77d0b87d5e0e41
generated_at: '2026-11-16T12:56:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: new Apps Script projects will be parented by a new
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:56:06+00:00'
  input_hash: 092e4207a99a29e5e1e049626058502e3496990108e6cc8a459b66583e12c0fd
---

# Apps Script projects brought under GCP resource hierarchy for admin control

The blog describes a change in how Apps Script manages GCP projects: new Apps Script projects' associated GCP projects will now live under a new system-gsuite > apps-script folder at the organization root, making them governed by IT admins' organization policies. Developers no longer need to visit the Cloud Console to enable Google APIs, as enabling in the Apps Script editor suffices.

## Practical use

IT admins can centrally govern Apps Script projects, such as restricting ACL domains for Cloud projects, specifying restricted APIs, and blocking creation of new GCE instances; internally created projects also stop being labeled 'risky' in Google Security Checkup.

## Evidence and limitations

The change applies to newly created projects only; organizations without defined organization policies gain no automatic controls; the feature was already available on Rapid and Scheduled Release domains at launch.

[Source](https://workspaceupdates.googleblog.com/2019/05/more-control-apps-script-policies-google.html)
