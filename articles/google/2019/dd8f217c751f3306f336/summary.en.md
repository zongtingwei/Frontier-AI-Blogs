---
article_id: dd8f217c751f3306f336
source_content_hash: 112ba6d5e48e588709d74c35b994dce721f078f4c9ee3e2dc339e92519c1f487
source_summary_hash: 5351c744bf79549aafc5bb5196e39ebd8f9c0d89f641336de619807d9a566c45
generated_at: '2026-11-16T12:48:52+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Only allow Drive File Stream on authorized devices
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:52+00:00'
  input_hash: 154df783f11099f381bd528721775e54989b0ed3e4fa9022d4723b8d7f0933e2
---

# Drive File Stream Can Be Restricted to Company-Owned Devices

The blog introduces an administrative option to restrict Drive File Stream to authorized company devices. Administrators can find it under Apps > G Suite > Settings for Drive and Docs > Features and Applications and enable it at the organizational-unit level; the option is off by default and available in all G Suite editions.

## Practical use

Organizations can use this control as part of device-management policies to limit Drive File Stream on unauthorized devices.

## Evidence and limitations

The option was labeled Beta and disabled by default. The announcement describes the restriction but provides no measured security or data-leakage outcomes.

[Source](https://workspaceupdates.googleblog.com/2019/12/dfs-company-owned-devices-only.html)
