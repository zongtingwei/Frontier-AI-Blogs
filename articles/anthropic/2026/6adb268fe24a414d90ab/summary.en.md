---
article_id: 6adb268fe24a414d90ab
source_content_hash: 0757681c3f2192580fb79633d7798a594a78341fa2d8ee32c2a6756cc77bbe19
source_summary_hash: 1920294f57d4c250c35c8b461427da33e5f17e2aaab9c3cd7c410710e0684033
generated_at: '2026-12-04T12:15:54+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: To keep using fast mode, change the model to
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:55+00:00'
  input_hash: c6a0a5e27968c28a8209fa1e969dddde2f4ea93349b5613e3fb1366ab611bdd7
---

# Fast Mode Retirement for Claude Opus 4.8

The changelog stated that fast mode for Claude Opus 4.8 would end on November 30, 2026. Afterward, requests to claude-opus-4-8 with speed: "fast" would return an error, causing applications that still sent them to fail. To continue using fast mode, developers needed to switch to claude-opus-5-5 while leaving speed: "fast" unchanged.

## Practical use

Maintainers of affected applications could update the model identifier before retirement to avoid failed requests.

## Evidence and limitations

The migration guidance applies only to the specified models and speed: "fast" requests; the changelog gives no compatibility results for other modes or models.

[Source](https://claude.com/changelog/fast-mode-opus-4-8-removal)
