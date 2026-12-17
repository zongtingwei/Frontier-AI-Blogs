---
article_id: 1c46fdf17c79a2f2fd2b
source_content_hash: ab757989dc754f78aa0875d0e0aee93558ca0ea0a68e38504c5b833b6f599bdc
source_summary_hash: b9c04668fbac8b310a1a63999e5c6242d10adb29057267b8b210bdf1c4e398df
generated_at: '2026-12-17T05:41:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the default model does not reach our indicative thresholds for High
  capability
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:32+00:00'
  input_hash: 8bba9cfbcea9eb98c6617d5fcabcabb6f28fe7d45a2909071240a67c2475c577
---

# gpt-oss-120b & gpt-oss-20b Model Card

The model card introduces gpt-oss-120b and gpt-oss-20b, open-weight text-only reasoning models released under the Apache 2.0 license. They are compatible with the Responses API and support tool calling (web search, Python code execution), full chain of thought, Structured Outputs, and adjustable reasoning effort. Because attackers can fine-tune open models to bypass safety restrictions, developers must add their own system-level safeguards. OpenAI ran Preparedness Framework capability evaluations on gpt-oss-120b, finding that the default model does not reach the indicative thresholds for High capability in the biochemistry, cyberattack, and AI self-improvement tracking categories; adversarial fine-tuning tests, reviewed by the Safety Advisory Group (SAG), also did not reveal high-risk capabilities, and its post-fine-tuning performance was comparable to existing open models.

## Practical use

Helps developers understand the models' intended uses, customization capabilities, safety risk profile, and official capability evaluation results, so they can decide whether and how to deploy them in local systems or agentic workflows, while clarifying that security protections beyond the model are their own responsibility.

## Evidence and limitations

The capability conclusions are OpenAI self-reported results covering three Preparedness Framework tracking categories and two supplementary questions. The model card does not represent the safety of any specific deployed system; each user must decide on and implement their own safety measures.

[Source](https://openai.com/index/gpt-oss-model-card)
