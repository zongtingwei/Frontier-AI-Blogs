---
article_id: 4146f51d7857159e2807
source_content_hash: 5c268ed60cc153bee2bcfd03c4fc8bcf86e2528ff20850b75eff8daf196270bf
source_summary_hash: cb87b082afe25e1bf0a2ea060eb69681939c00e03396bd1a4b28f3cb8aafe46d
generated_at: '2026-11-16T12:53:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: enable SAML apps for specific groups of users in your organization
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:59+00:00'
  input_hash: 7a3ef9475e77a8fcc8624ef2c6159ca90e8828f10e456d68d2adee6f554ea0ca
---

# Grant SAML app access to specific groups

The blog introduces the ability for admins to enable SAML apps for specific groups of users in their organization, whereas previously they could only be enabled by organizational unit (OU). This allows turning apps on or off for sets of users without changing the organizational structure. SAML apps, combined with Single-Sign-On (SSO), let users access enterprise cloud applications after signing in once, via pre-integrated catalog apps or custom SAML applications.

## Practical use

Helps admins assign SAML app access by business group rather than org structure, simplifying permission management; the feature is available by default and controlled at the group level.

## Evidence and limitations

No end-user setting; rollout was gradual in both Rapid Release and Scheduled Release domains starting January 15, 2020, with up to 15 days for feature visibility. The information reflects the status described in the January 2020 official blog.

[Source](https://workspaceupdates.googleblog.com/2020/01/saml-sso-google-groups.html)
