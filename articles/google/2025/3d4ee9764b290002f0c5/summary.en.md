---
article_id: 3d4ee9764b290002f0c5
source_content_hash: af0f803ee90ef5360b46e85493d80b6002c9e2d81f51aded28cebb6ba67b95e4
source_summary_hash: c3b0cc353bd563a9c9b709202b2b16074813cff82e8e0c6b9a5372a9cb7587ce
generated_at: '2026-11-16T11:34:40+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the first rule matching any detected private IP addresses will be used.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:42+00:00'
  input_hash: 9563e49469ce4da68569cb7612df0dd64dae25192f766b895f758f3546dd383b
---

# Google Meet eCDN updates custom rule matching and network visibility

The blog described a change to Meet eCDN custom rules that selects the first match from top to bottom, removing blocking-rule priority for overlapping IP ranges and recommending that smaller ranges precede larger ranges containing them. Clients would match all private IP addresses on device interfaces and use the first rule matching any address, instead of selecting a single address and prioritizing IPv4. The Random policy was renamed Testing, and viewers using it would also appear in the Meet Quality Tool eCDN table.

## Practical use

Helps administrators review rule ordering for overlapping networks, check matching behavior for devices with multiple addresses, and inspect viewers using the testing policy in the quality tool.

## Evidence and limitations

The priority change affects only overlapping IP ranges, and the multiple-address change affects only devices configured with multiple private IP addresses. Testing is primarily for tests and is not designed to deliver full production performance. Gradual rollouts were scheduled to begin on October 6 and October 28, 2025, for Rapid Release and Scheduled Release domains respectively, each taking up to 15 days.

[Source](https://workspaceupdates.googleblog.com/2025/09/blog-post.html)
