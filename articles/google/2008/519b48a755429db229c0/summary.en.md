---
article_id: 519b48a755429db229c0
source_content_hash: 023ba4bf75df087a5dbae2f26d99f08b8c012cd5749ab95b5ed29782fb746b24
source_summary_hash: c455790acc818499aa650ed1dc40ef1b675bcf775f26573df507622e63776599
generated_at: '2026-11-16T13:01:14+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Premier Edition administrators can now ensure that users access Gmail,
  Google Talk
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:01:15+00:00'
  input_hash: 66db0c0d501e7f62793ada525ebebdf01599e7e068005c60a43d3d336404b324
---

# SSL enforcement available as an administrative setting

The blog reports that Premier Edition administrators could require users to access Gmail, Google Talk, Google Calendar, Google Docs, and Google Sites over HTTPS, encrypting data in transit between the user’s browser and the servers. The setting was enabled in the control panel under “Domain settings” by selecting “Enable SSL” and saving.

## Practical use

This provided administrators with a centralized way to require encrypted web transport for the listed Google services.

## Evidence and limitations

This is a historical Premier Edition administrative setting. HTTPS transport encryption does not by itself establish end-to-end security beyond the article’s description, and the article does not specify coverage for every client or connection method.

[Source](https://workspaceupdates.googleblog.com/2008/08/ssl-enforcement-available-as.html)
