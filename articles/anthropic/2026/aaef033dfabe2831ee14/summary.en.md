---
article_id: aaef033dfabe2831ee14
source_content_hash: 6c9ea7d6006d5f757427f2126b477974ab3ad84d6912bdf8e450455cbb93b0f5
source_summary_hash: 2dabf2653d2764fc6971edcf2da3c90a071c0240b1134cd56b2c255b74f7d471
generated_at: '2026-11-13T10:47:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The calculation of the overall CJS score is based on four axes.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:15+00:00'
  input_hash: 3b22de99a3b9983e25663cd0a638c16e635c04d9fe76d790bb67e9f516e5ee43
---

# More details on Fable 5's cyber safeguards and our jailbreak framework

The article explains the intended boundaries of the Fable 5 cyber safety classifier, categorizing uses as prohibited, high-risk dual-use, low-risk dual-use, and benign activity, and notes that expanding the safety margin would block some legitimate requests. It also introduces a draft of the CJS jailbreak severity framework, which assesses risk along four axes: capability uplift, breadth of uplift, ease of weaponization, and discoverability. The framework emphasizes comparison against tools that existed at evaluation time, notes that an initial calculated tier is only a lower bound, and that special risks can raise the final tier.

## Practical use

Provides reference dimensions for safety assessment reports, helping distinguish between bypassed model refusals, actual increases in attack capability, and easy technical spread.

## Evidence and limitations

This is a draft framework awaiting feedback, not industry consensus; the classifier descriptions cover intended behavior and do not prove actual blocking effectiveness. The provided text does not show the full scoring tables, so the tier calculations cannot be reproduced from it.

[Source](https://www.anthropic.com/news/fable-safeguards-jailbreak-framework)
