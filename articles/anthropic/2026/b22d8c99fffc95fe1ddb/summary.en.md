---
article_id: b22d8c99fffc95fe1ddb
source_content_hash: cd044544897b43fd2b6d925c140bfacef4c99c41d1406ff181ae687916c55d27
source_summary_hash: 9949ce94ba4e606dccff0a5ac9dbfb9226e4df8f79af10de16c3ef69e0155891
generated_at: '2026-11-13T10:55:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: While each request is smaller with message threads, Claude still reads
  the full conversation on every turn
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:18+00:00'
  input_hash: d2af1052d495da807a2bd92fade01190f670d97e65d0d30bd5b6cca0fef1a8a7
---

# Make long-running agents faster with message threads

The article introduces message threads in the Messages API, then entering public beta: the first request submits the full conversation, and subsequent requests send only new messages plus the previous response ID, reducing wait times from repeatedly re-uploading long sessions. The vendor reports that after enabling it by default for most Claude Code users, median time-to-first-token for requests of 500k to 1M tokens dropped by roughly 35%. Threads are stored encrypted in memory, never written to disk, and expire five minutes after the last request; the model still reads the full conversation each turn, so token usage is unchanged.

## Practical use

Useful for evaluating transfer optimization in long coding sessions, sequential screenshots, and document-heavy tasks; clients must keep the full history locally to re-establish a thread after it expires.

## Evidence and limitations

The 35% figure is vendor-reported latency data at specific context sizes, not an overall speedup for all tasks; the mechanism does not reduce token usage, and the feature was in public beta at the time.

[Source](https://claude.com/resources/articles/message-threads)
