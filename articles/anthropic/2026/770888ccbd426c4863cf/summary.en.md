---
article_id: 770888ccbd426c4863cf
source_content_hash: 61e393eee0d12d528468ab94bd86fd51662b7b3cf3170c10619bd1cecbb84c40
source_summary_hash: 9628eefa65add4e711fe78e5336af9a28567ef3ec0835aa5cc1094b7f7c217e1
generated_at: '2026-11-13T10:48:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: no technique reliably performs well on the 3 challenges.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: 4c3fcc679c72e2c856842fe7708d59bac1dd57d04d3ccaad19fc51491156e27d
---

# 3 Challenges and 2 Hopes for the Safety of Unsupervised Elicitation

The research stress-tests unsupervised knowledge elicitation and easy-to-hard generalization across salient-but-truth-irrelevant features, training-set class imbalance, and tasks requiring expressed uncertainty. Using Llama 3.1 base models, the authors compare prompting and linear probing, and try ensembling predictors and combining unsupervised with simple-task supervision signals. The new methods occasionally improve results, but none reliably handles all three challenges, and some misidentify political leaning or data source as the target concept.

## Practical use

Offers stress-test design references for research on supervising models without reliable labels, suggesting evaluations cover rare failures, confounded features, and mis-calibrated confidence.

## Evidence and limitations

Experiments don't cover SFT, weak-to-strong generalization, or models deliberately interfering with elicitation; some mixed-data setups involve unrealistic distribution shifts, so the findings don't refute all unsupervised methods.

[Source](https://alignment.anthropic.com/2026/challenges-hopes)
