---
article_id: 7963c116159c502d3053
source_content_hash: 97a140ec530c2e5e486383c025f6f1c4f86bdc7a2d16170bc12732945c28d501
source_summary_hash: e7c2623866366c85bda46247771b9984b555197dae288494d0083ac67e879b06
generated_at: '2026-11-16T12:44:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'you can now audit end-user events as well: successful SAML login and
  failed SAML login'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:38+00:00'
  input_hash: e81e0615a6384f88339a58c0f7f0ee5ac6725d1f7481ee845815d45949126182
---

# Audit End-User SAML Events in the Admin Console

Google Apps for Work acted as a SAML 2.0 Identity Provider enabling Single Sign-On to enterprise cloud applications. Previously the Admin console only tracked admin creation, modification, and deployment of SAML apps; this launch added auditing of end-user events—successful and failed SAML logins—under Reports > Audit > SAML, with error type information and OU-level filters for search. Rollout was gradual, potentially taking longer than 3 days.

## Practical use

Admins can use the SAML audit trail to debug SSO runtime errors and monitor user login events, narrowing searches with OU filters.

## Evidence and limitations

Admins only; a 2016 Admin console feature announcement, and an audit addition rather than a change to how SAML authentication itself works.

[Source](https://workspaceupdates.googleblog.com/2016/06/audit-end-user-saml-events-in-admin.html)
