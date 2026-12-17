---
article_id: 6fae977a081f18e26148
source_content_hash: b8e7a0cefdddfaa419f76c80df8c2710b70e946c380db4519142cd308d2d56f4
source_summary_hash: 0958aa476cdac7d09c351567cd0703d7e03ee11a3eaa527aedc17508542a516b
generated_at: '2026-12-16T12:53:48+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: This cell-level source attribution gives you full visibility to audit,
  verify, and cross-reference outputs
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:48+00:00'
  input_hash: 5323576ee7bf9f6a938e5cbdb75ee893d760ee3aa47f9a2222aad59dc0b2f6ee
---

# Fill with Gemini adds cell-level source citations in Sheets

The blog reported that when the AI function generated cell values in Google Sheets, Gemini would place the exact referenced web sources within each individual cell on the web, enabling output-level review. Upgraded processing also improved response times and cell-to-cell consistency and supported up to 3,000 cells per request. An internal study reported performance up to 55 times faster than manual entry for 500-cell tasks.

## Practical use

Users could summarize, categorize, and process larger batches of spreadsheet data while tracing each generated value to its web sources before relying on the output.

## Evidence and limitations

The 55-fold figure came from a 95-participant internal study comparing manual entry with Fill with Gemini on a 500-cell task using English prompts for English-language users, so it does not generalize to every workload. Citations improve auditability but do not guarantee accuracy. Gradual rollout of up to 15 days began October 20, 2026, and access was limited to the specified Business, Enterprise, Google AI, Education, and AI Expanded Access plans.

[Source](https://workspaceupdates.googleblog.com/2026/10/fill-with-gemini-now-provides-cell-level-citations-for-web-sources-and-supports-larger-requests.html)
