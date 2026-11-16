---
article_id: d48fc540f546e734db5c
source_content_hash: 31c4aa0cb1a7ce8377e1d652db9a2444acf867497cb2acee01f60ff477975add
source_summary_hash: 8ff07a4e64bd357fd5d1d0ac5b4cef234711c7d8cb8f4f48a8da02347f5517f2
generated_at: '2026-11-16T12:56:17+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: With the launch of Chrome 40 to the stable channel, we’ll no longer
  use the whitelist to allow certain NPAPI plugins
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:56:17+00:00'
  input_hash: bbb069074646f746262d185a1e08982b96fcccb29b461ff2f07841582cd20851
---

# Upcoming NPAPI Support Changes in Chrome and Their Impact on Google Talk Audio Dialing

The blog explains that Chrome 40 would stop allowing a small set of NPAPI plugins through the whitelist by default, so Google Talk users making audio calls would see a blocked-plugin notice and need to grant one-time approval. Chrome 41 would require approval each time the browser loaded, and Chrome 42 would disable NPAPI by default; at that point, Talk audio calls would use the Hangouts dialer, with Google Voice required for standard telephone calls.

## Practical use

Admins using Google Talk could notify users about the plugin approval and consider moving to Hangouts Chat, which the blog said did not require a plugin.

## Evidence and limitations

This is a 2015 historical notice about planned Chrome 40, 41, and 42 changes; it does not establish that the products, plugin, or dialing workflow remained available later.

[Source](https://workspaceupdates.googleblog.com/2015/01/upcoming-changes-to-npapi-support-in.html)
