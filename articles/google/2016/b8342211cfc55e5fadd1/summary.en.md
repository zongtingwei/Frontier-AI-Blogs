---
article_id: b8342211cfc55e5fadd1
source_content_hash: f457e231efcfbb52615fa04be0dc3216e3968a671344286d5b172458d3b534f4
source_summary_hash: ed9e9f71f6edd21d8ccbbbae825c5b6ae254628fdab13b9c84752cbba1c6fe91
generated_at: '2026-11-16T12:44:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GAPS can now be installed and configured from the command line
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:16+00:00'
  input_hash: 1827f263d71b42d2e08eff22c97a616868dcdbfce40aa5af73c8d805553c0502
---

# Google Apps Password Sync (GAPS) Updated to v1.6

GAPS v1.6 added support for Windows Server Core 2008/2012 installations (requiring Service Account authentication for Core installs), command-line installation and configuration, LDAP configuration using the GAPS service security context (removing the need for AD administrator credentials), and crash reporting stored locally on the GAPS server, while dropping Windows Server 2003 support. Fixes include retrying network timeouts and 5xx errors when refreshing the OAuth access token, and preventing non-domain-admins from starting the configuration wizard.

## Practical use

Admins can determine whether to download the updated version and understand changes to Core Server installs, command-line deployment, and service account authentication.

## Evidence and limitations

Impacts admins only, with admin action required to download the latest version; describes the feature set of that version at the time.

[Source](https://workspaceupdates.googleblog.com/2016/07/updated-version-v16-of-google-apps.html)
