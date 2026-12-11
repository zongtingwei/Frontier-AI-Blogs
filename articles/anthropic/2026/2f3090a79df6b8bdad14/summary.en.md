---
article_id: 2f3090a79df6b8bdad14
source_content_hash: 4d6fcf8ca4f882825575d15e49dd76a6a15a3e267044eb66a39df11ff8cab093
source_summary_hash: f24106f57cdf43db8e25a1eca5ebc5c8954b0a1065962a82cd4074a4b7812ab1
generated_at: '2026-12-10T07:39:42+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Claude can now keep working while it waits for tools, instead
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:03:28+00:00'
  input_hash: 7f387b7bdea28637b3eb241e9be9890b3e9daf7c057d130fbe83992680a3d05e
---

# Claude Messages API supports asynchronous tools

Claude could then continue working while waiting for tools. An application could mark a custom tool result as `"status": "running"` and send the final result in a later message; adding `wait_20261101` to `tools` also let Claude wait when it had nothing else to do. Async tools were generally available on the Messages API and in public beta on Claude Managed Agents with Claude Opus 4.8 and newer models, but were unavailable in batch requests and for some organizations and platforms.

## Practical use

Developers can decouple long-running tool calls from their final results, avoid stopping agent work at every call, and design explicit waiting and resumption flows.

## Evidence and limitations

Applications must implement the running state and later final-result submission. General availability and public-beta scope differ, with model, batch-request, organization, and platform restrictions.

[Source](https://claude.com/changelog/async-tools-keep-claude-working)
