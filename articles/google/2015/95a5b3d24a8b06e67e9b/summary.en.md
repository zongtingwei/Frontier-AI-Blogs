---
article_id: 95a5b3d24a8b06e67e9b
source_content_hash: 91f36e06a1b480aefb31aff623b94361079ad284f49240e19799caf40de5bb35
source_summary_hash: 0b2ea17db81c483d4b1b42f8fdc6a4ff6e23a67984b9c7fdcd3d7cc0b527b7d3
generated_at: '2026-11-16T12:44:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: preserve your employees’ Gmail messages indefinitely, in order to meet
  legal or preservation obligations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:48+00:00'
  input_hash: 415ad03612f79585ddff497a370b08206bfe0b6beaf695989b8c494d58139413
---

# Improvements to Holds in Google Apps Vault

The blog describes three improvements to Google Apps Vault holds, which preserve employees' Gmail messages indefinitely to meet legal or preservation obligations: holds can now be created and managed per organizational unit, with delegated admins managing holds for OUs or employees under their delegation; hold behavior changed so a hold with no users specified now applies to no users instead of defaulting to all users in the domain; and the hold interface and language were improved to match the updated retention flow.

## Practical use

Admins can understand the hold granularity, delegated management capabilities, and default-behavior change of Vault at the time, avoiding a hold unexpectedly covering a whole domain after users are removed.

## Evidence and limitations

Impact is admins only; this is a 2015 Vault behavior update, and specifics should be checked against the Help Center documentation of that time.

[Source](https://workspaceupdates.googleblog.com/2015/08/better-preservation-in-google-apps-vault.html)
