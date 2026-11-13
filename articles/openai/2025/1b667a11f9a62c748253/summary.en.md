---
article_id: 1b667a11f9a62c748253
source_content_hash: 3533277c1b64be750652d6fdd6f53bb6bbaa1f823e7c5ebcd8bf1ac792fe8605
source_summary_hash: 1fc5631d7be7e43719ecb636bc114b5d25f2c5850b3a8d4074176998507399d8
generated_at: '2026-11-13T10:47:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We compare these MFT models against open- and closed-weight LLMs on
  frontier risk evaluations.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: b8eabe28711d0dcc40cadf5cfe59c4376188c119982a338d251d0da48454aba1
---

# Estimating worst case frontier risks of open weight LLMs

This research brief describes using malicious fine-tuning (MFT) to assess potential risks of releasing gpt-oss: researchers separately enhanced its biology and cybersecurity capabilities, then compared it against open- and closed-weight models. OpenAI reports that the fine-tuned gpt-oss underperformed OpenAI o3 on the relevant frontier-risk evaluations; its biological capability may have slightly improved versus open-weight models, but did not significantly advance the capability frontier. These results informed the release decision.

## Practical use

Provides a methodological reference for pre-release risk assessment of open-weight models: proactively strengthen potential misuse capabilities, then test whether they cross predefined risk thresholds.

## Evidence and limitations

The source is only a research brief, without evaluation details, numerical results, or error ranges. Results are limited to the tested fine-tuning methods and two domains, do not prove all worst cases were covered, and are not wet-lab hazard validation.

[Source](https://openai.com/index/estimating-worst-case-frontier-risks-of-open-weight-llms)
