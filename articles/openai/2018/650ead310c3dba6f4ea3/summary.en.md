---
article_id: 650ead310c3dba6f4ea3
source_content_hash: 9906f69c688cfeff48caa746f781267424b2297a9836593a63d65c557f22c791
source_summary_hash: 1eb56a9b93b62f7d1286caf4c4b5a9a832c17af36a01e0981ad3915f48cfa3f1
generated_at: '2026-11-13T10:50:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’ve tried the method on five toy algorithmic tasks.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:06+00:00'
  input_hash: 570dea44680a3dafd3c890b0cbdeace6e60b53f61756302ec1e0f1734a101124
---

# Learning complex goals with iterated amplification

The article proposes iterated amplification: when complex tasks cannot be directly evaluated, training signals are built layer by layer from task decomposition and solutions to smaller tasks, after which a system is trained to directly solve larger tasks. The envisioned scheme requires humans to decompose tasks and complete minimal subtasks, but the experiments at the time actually used algorithmic supervision, achieving performance close to direct supervised learning on five toy algorithmic tasks, without yet incorporating real human feedback.

## Practical use

Provides an approach to constructing supervision for goals that are hard to label or evaluate directly, useful for analyzing the relationships among task decomposition, composition of sub-solutions, and layer-by-layer learning.

## Evidence and limitations

Evidence is limited to five simple algorithmic tasks; real human participation and complex tasks beyond human ability remain untested. Scalable alignment capability is a research vision that rests on assumptions such as decomposability.

[Source](https://openai.com/index/learning-complex-goals-with-iterated-amplification)
