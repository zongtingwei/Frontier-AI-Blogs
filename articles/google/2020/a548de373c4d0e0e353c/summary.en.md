---
article_id: a548de373c4d0e0e353c
source_content_hash: ccabcfa78621838591be3ded406029283c53cadf943bd93d2930377805320390
source_summary_hash: 52c47b60d2736976dbc2dcb2bcb769085d9c83ede83abb4d03ee4e63ae919d86
generated_at: '2026-11-16T12:49:04+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re making two updates to the Admin console
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:04+00:00'
  input_hash: 434702598c4b0269e0fbf7157f1e7ff7d57b6da457c2a4580e45dba468368757
---

# Admin console updates for 2SV and SAML SSO controls

The blog introduced a new 2-Step Verification settings area, per-organizational-unit control of 2SV enrollment, and interface safeguards intended to reduce the risk of administrators enforcing 2SV before enrollment and locking themselves out. SAML application single sign-on settings were also moved to a dedicated security section; functionality was unchanged, but certificate management and IdP metadata download were streamlined, with availability for all G Suite and Cloud Identity customers at that time.

## Practical use

Administrators could deploy 2SV enrollment policies by organizational unit, use exception groups for special users, and manage SAML certificates and IdP metadata in the dedicated area.

## Evidence and limitations

The post stated that SAML functionality itself did not change; the initial per-OU 2SV state depended on the organization-wide setting before launch, and no measured security or lockout reduction results were provided.

[Source](https://workspaceupdates.googleblog.com/2020/05/new-admin-controls-2-step-verification-SSO-SAML.html)
