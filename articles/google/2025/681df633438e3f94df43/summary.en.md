---
article_id: 681df633438e3f94df43
source_content_hash: 8ae0cc965a9c31e701aaccd17649a9eee576d30d4aa8158738d2840928366a10
source_summary_hash: 285d8c50dbfe254d842b59ac4eb9cefb89bb5fb9f772ca12e21de9c1f57fb443
generated_at: '2026-11-16T11:37:58+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: admins can use the information to better identify security risks, determine
  whether a false positive was returned
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:37:58+00:00'
  input_hash: 19e43c619475d8254b2d71c19dfa6cd9f8dad872d830c10de64f8632527b3195
---

# Gmail data loss prevention adds sensitive content snippets

The blog announced sensitive content snippets for Gmail data loss prevention (DLP): content from messages triggering rules would be logged in the security investigation tool so administrators could assess risks, check false positives, and choose a response. Log details could show matched content and detector information, including the detector ID, the starting character position of the match, and its length; storage settings were located under data protection settings in the Admin console. Rollout began on March 18, 2025, with visibility expected within one to three days.

## Practical use

The feature supplied matching evidence for administrators investigating specific DLP alerts, helping them understand why a rule triggered and decide what to do next.

## Evidence and limitations

Reviewing snippets required the “view sensitive content” privilege, and only super administrators could hide or unhide sensitive data in logs; eligibility was limited to the editions and products listed in the announcement. The source reported no measured reduction in false positives or data leaks.

[Source](https://workspaceupdates.googleblog.com/2025/03/gmail-data-loss-prevention-sensitive-content-snippets.html)
