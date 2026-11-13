---
article_id: 7d089e2d11806cb16c85
source_content_hash: b4fbdf3691f76c4d9e8f3a44dd781e33993e84b988bdae6511c53a68a4aca6b5
source_summary_hash: 1ae6bf254693e77c9baa5dc020587824f2d9c4c35f48d3f710e5edb37229b18f
generated_at: '2026-11-13T10:56:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: which teaches LLMs to selectively ignore lower-privileged instructions.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: f6d10efd648a377341e84f58e901e011f7b081a35e198cdcd230e2ed073c67be
---

# The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions

The article attributes a major vulnerability behind prompt injection and jailbreaks to models failing to adequately distinguish the priority of system instructions from untrusted user and third-party text. The research proposes an explicit instruction hierarchy and corresponding data generation methods that train models to selectively ignore lower-privileged instructions when they conflict. The authors report that applying the method to GPT-3.5 significantly improved robustness, including against attack types unseen in training, with only slight degradation in standard capabilities.

## Practical use

Offers research ideas for application developers on separating trusted instructions from external content and designing training that resists prompt injection.

## Evidence and limitations

The provided page is only a brief research introduction, with no attack set, quantitative metrics, or full experimental setup. Conclusions are limited to the GPT-3.5 experiments reported in the text and cannot be treated as a guarantee of comprehensive defense.

[Source](https://openai.com/index/the-instruction-hierarchy)
