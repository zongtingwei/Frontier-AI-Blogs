---
article_id: 21425385112b9ed6a50d
source_content_hash: eb3c7dae6c10f97689a9f814d7921579cab0871df8eb7f2d399b1ef6ad45ae2d
source_summary_hash: 4592fc1c681e54ddc2d5c6bc016d9c89ea17928f8e710adca685e2ad70128d31
generated_at: '2026-11-13T10:48:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we can test this by artificially suppressing or amplifying the feature
  while the model runs
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: 20ee0cbdea37f274ff644c8232f30a40f0caa5a645f9d494c66dac9b36bfb47d
---

# A “diff” tool for AI: Finding behavioral differences in new models

The article presents Dedicated Feature Crosscoder, a cross-model interpretability method using shared and model-specific feature dictionaries to screen for latent behavioral differences between models. In the open-weight models compared, the research identified features tied to political stance and copyright refusals, and verified that amplifying or suppressing features changed some output behaviors. The authors position it as a high-recall screening tool for narrowing many candidate features down to directions worth auditing further.

## Practical use

Offers an audit path beyond benchmarks for model upgrades: first locate internal representation differences, then test their link to specific behavior via intervention experiments.

## Evidence and limitations

The method has not yet been applied to frontier models, and model-specific features are only meaningful relative to the compared models; it cannot determine whether behavior came from deliberate training or data influence. Many candidate features do not correspond to substantive risks, and some suppression experiments showed no clear effect.

[Source](https://www.anthropic.com/research/diff-tool)
