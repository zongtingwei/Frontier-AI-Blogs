---
article_id: 52bd1bd4c5e15ac32e3b
source_content_hash: 5bc70d45c0551616c5c3abe81cfd6b299cd45f9cd597c900f122ce9f792e4677
source_summary_hash: 7c2123a48ef405d3536bbd608df409dd31300573b3c6743113827ce680ceddec
generated_at: '2026-11-16T12:43:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: brought to a new screen on accounts.google.com to confirm their identity
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:15+00:00'
  input_hash: e7cc8ab5d10104b13c22c80a34c92e8847e3681f48352cac222bbca25e98863c
---

# A more secure sign-in flow on Chrome coming May 7th, 2018

The blog announced that starting May 7, 2018, users signing in to G Suite via SAML in Chrome would, after signing in on the SAML provider's site, be brought to a confirmation screen on accounts.google.com. The screen was intended to prevent attackers from silently signing users into attacker-controlled Google accounts via phishing links, shown once per account per device.

## Practical use

Organizations can understand the security purpose and display frequency of the confirmation screen, and how to disable it for trusted domains using the X-GoogApps-AllowedDomains HTTP header or the AllowedDomainsForApps group policy, supporting change management.

## Evidence and limitations

Users who sign in directly or use G Suite or Cloud Identity as their identity provider were unaffected, and the screen was not shown on Chrome OS devices; rollout was extended, potentially longer than 15 days.

[Source](https://workspaceupdates.googleblog.com/2018/04/more-secure-sign-in-chrome.html)
