---
article_id: b9a55bef2849cfcbb3ac
source_content_hash: 873945952ee40e5038a45a7b6338361ea4f078840592221d89aa506cde774f9f
source_summary_hash: a91157dd4862cdf90ca7e15d2342321330c86f7db4aceb8bfe6b979efec1d8b3
generated_at: '2026-11-16T11:12:09+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Our system is composed of two deep convolutional neural networks that
  take
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:09+00:00'
  input_hash: 89c66e5fb7206f9cf43dcd4bcd93554626514d9e8ec636c00e1960c563de2a73
---

# Using AI to Predict Progression to Exudative Age-Related Macular Degeneration

The study used anonymized OCT scans from 2,795 patients across seven Moorfields sites in London; each patient had exAMD in one eye and high risk in the other. Two deep convolutional networks processed the raw scan and a segmentation into thirteen anatomical tissue categories to estimate the other eye's risk of conversion within six months; compared with six experienced experts, the system performed as well as or sometimes better and showed less variability in agreement.

## Practical use

It demonstrates joint modeling of raw images and anatomical segmentations, expert benchmarking, and visualization of risk alongside tissue changes, offering a reference for follow-up of high-risk patients and the design of preventative-treatment studies.

## Evidence and limitations

It was not yet a product for routine clinical practice and did not demonstrate improved patient outcomes; results came from a selected high-risk Moorfields population, other demographics require evaluation, and false positives and costs remain concerns. At 90% specificity, sensitivity was only 34%, and threshold selection changes this tradeoff.

[Source](https://deepmind.google/blog/using-ai-to-predict-retinal-disease-progression)
