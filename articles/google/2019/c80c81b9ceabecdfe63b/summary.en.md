---
article_id: c80c81b9ceabecdfe63b
source_content_hash: 4c590ac7566262bc612145d7e4a449fd792abe79a9c50233fd70e583c4968b4f
source_summary_hash: b5cb6769bd9a4d04369bb691e68645d07ff9f6a1d9993c0e0f0c4dd91e7b7ddd
generated_at: '2026-11-16T12:42:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: must reference IDs of previous messages in order to thread
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:49+00:00'
  input_hash: 32faa4817d60f148663ff54cd132ea7119b19db6de39c578f8f393f141f8f4cc
---

# Threading changes in Gmail conversation view

The blog describes changes to Gmail's message threading when conversation view is on: in addition to existing conditions (a reply, or same sender/recipients, same subject, within one week), an incoming message's Reference header, if present, must reference IDs of previous messages to thread. Two emails with the same subject from the same sender will no longer be threaded unless one explicitly references the other. On by default, with gradual rollout starting March 29, 2019.

## Practical use

Practical for developers of email notification systems: explains how to set matching subjects and reference headers so notifications thread in Gmail, or use different subjects and unique References values to avoid threading.

## Evidence and limitations

Only affects users with conversation view on; applies to Gmail on the web and mobile apps; describes behavior as of 2019.

[Source](https://workspaceupdates.googleblog.com/2019/03/threading-changes-in-gmail-conversation-view.html)
