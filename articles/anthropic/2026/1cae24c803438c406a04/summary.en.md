---
article_id: 1cae24c803438c406a04
source_content_hash: 5e3553bcbc87903f485b4000a17bff740a3278157ff1d85bb7792ed097e6486a
source_summary_hash: 0668392e1004b54e8a3ced78f73781d96255f4c8c3ff6ffd9dd2b36e50a5e85d
generated_at: '2026-12-04T12:16:32+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: compares consecutive requests and finds where the prompt prefix diverged
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:32+00:00'
  input_hash: 009e6f0c4e6b80b6c3089df8d1429060f78134e016591553a8715202bf2efbc2
---

# Claude API Cache Diagnostics Leaves Beta

Cache diagnostics had left beta on the Claude API. It compared consecutive requests and identified where the prompt prefix diverged, showing why a cache missed instead of leaving users to guess what changed in a long prompt.

## Practical use

Adding the `diagnostics` object to a Messages request opted in, providing a direct way to troubleshoot caching in long prompts.

## Evidence and limitations

The object had to be sent on every turn, with `previous_message_id` set to `null` on the first, because fingerprints were stored only for requests that included it. Responses always included the field, which was `null` when the request omitted the object.

[Source](https://claude.com/changelog/cache-diagnostics-out-of-beta)
