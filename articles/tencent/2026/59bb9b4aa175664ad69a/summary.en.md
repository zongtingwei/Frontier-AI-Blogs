---
article_id: 59bb9b4aa175664ad69a
source_content_hash: a0d849e3494099d9dd16a2bf2ad5a4b85e958a1e1259459da2a143b1d6ff0479
source_summary_hash: 9636aed4d6ed7a62b216cc1a203915912526f64803dfbdce222775f923ed31f3
generated_at: '2026-11-16T07:28:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Even the best model, GPT-5.5 (High), solves only 22.2%.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:28:34+00:00'
  input_hash: 3aa7ad2cdd7376faedfb2602c26157a456b383dade774e7cf23bba6655a7d2ff
---

# CL-bench Life: Evaluating models on fragmented everyday context

The blog introduces CL-bench Life, a hand-curated benchmark with 405 context-task pairs and 5,348 human scoring rubrics, covering three scenario types: social communication, fragmented information and revisions, and behavioral records. Officially reported results: the 12 models evaluated at the time averaged a 14.5% task success rate, with the best model GPT-5.5 (High) at 22.2%, and pass rates rose noticeably when scoring thresholds were relaxed. Error analysis found the main problems were misinterpreting or misusing context, such as confusing speakers and relying on already-revised information; input length alone does not explain task difficulty.

## Practical use

Useful for comparing models' ability to integrate group chats, note revisions, and long-term activity records, and for distinguishing partial from full task completion via fine-grained scoring; also a reference for debugging speaker attribution, information updating, and event-linking errors.

## Evidence and limitations

Results are limited to the models, task set, and scoring conditions described in the blog; pass rates are sensitive to scoring thresholds and should not be equated with real personal-assistant reliability. The length-performance analysis alone does not establish failure causes, and the blog does not report validation of long-term memory or context organization.

[Source](https://hunyuan.tencent.com/blog/100039)
