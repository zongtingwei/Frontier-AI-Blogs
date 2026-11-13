---
article_id: e59eeac6f00502c53a2c
source_content_hash: c4a0f6dcdef1f2161037dd7e4d83e7ea2c55070164994aad412afaa315774a7c
source_summary_hash: b06dd626ae02a2ae3747cba93bfceac8753e834e5f9216e3d889333e6d66c601
generated_at: '2026-11-13T10:56:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We evaluate model performance and find that frontier models are still
  unable to solve the majority of tasks.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:24+00:00'
  input_hash: dbe2429ca83c7d8d1d47e7433c95f089ada36e788c532940c54b53c04367b91a
---

# Introducing the SWE-Lancer benchmark

SWE-Lancer collects over 1,400 Upwork software engineering tasks, corresponding to about $1 million in real payouts, covering both independent development tasks and technical decision-selection tasks. Development tasks are scored with end-to-end tests triple-verified by engineers, while management tasks are compared against the choices of the originally hired managers. OpenAI found that frontier models are still unable to solve the majority of tasks, and released a Docker image and a Diamond evaluation set; a later update removed the requirement for network access during execution to reduce score variability.

## Practical use

Links real engineering tasks, test outcomes, and historical payouts, making it useful for studying models' engineering capability and potential economic impact.

## Evidence and limitations

Mapped payouts do not mean the models actually earn that income; management tasks use the original managers' choices as the reference. Dataset versions and changes in the execution environment also affect score comparability.

[Source](https://openai.com/index/swe-lancer)
