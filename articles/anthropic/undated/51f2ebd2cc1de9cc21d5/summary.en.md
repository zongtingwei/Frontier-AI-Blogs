---
article_id: 51f2ebd2cc1de9cc21d5
source_content_hash: 49f7f732514c1ce88a057ddd0e5ef3bf01a9e4577a9e6b1bbba9fa10c0724a58
source_summary_hash: 95a39388e0fbe34395ec8a2ddc5c7798bfcaf17945aac640f71207cf525a5c30
generated_at: '2026-11-13T10:58:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The top heads identified by the OV tally method above also had the
  largest coefficients
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:58:15+00:00'
  input_hash: 297ab27e723ce054a5281c8714b8ae144034eacbe9de3b1f6e74da8717f913ea
---

# Circuits Updates - September 2024

This research update covers two preliminary explorations. The team combined weight analysis, independent component analysis, ablation, and attribution methods in an eighteen-layer model to reproduce successor attention heads that promote sequence progression such as numbers and dates, though rankings across methods did not fully agree. A second experiment added synthetic biosafety data when training sparse autoencoders on Claude 3 Sonnet, causing the model to learn features more specific to dangerous biological behaviors, suggesting targeted sampling may improve feature coverage.

## Practical use

Offers a multi-method cross-validation approach for analyzing attention head function, and an experimental reference for researchers seeking safety-related features in a targeted way.

## Evidence and limitations

The authors explicitly frame the results as preliminary, lab-discussion-level findings; the successor heads' uses in natural contexts are not yet sufficiently validated, and improved feature coverage does not equal improved real-world safety protection.

[Source](https://transformer-circuits.pub/2024/september-update/index.html)
