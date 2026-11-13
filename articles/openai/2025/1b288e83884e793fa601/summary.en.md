---
article_id: 1b288e83884e793fa601
source_content_hash: c9d1711a217d7eeb4bd1f4783889794bbd6a65c95ee211dbc760481e686863ac
source_summary_hash: 6567c0ef4e71e81ef37e6a5b626dd70e1ba9d9816e80fbf9dbded4fe0d690b72
generated_at: '2026-11-13T10:45:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The full FrontierScience evaluation spans over 700 textual questions
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: 2288f8bfc0ae368fed20e634b6cad666d7bedd77a56db675273cd48613058f4c
---

# Evaluating AI's ability to perform scientific research tasks

The article introduces FrontierScience, covering physics, chemistry, and biology, written and verified by experts, with an Olympiad-style short-answer track and a research subtask track whose public selected sets contain 100 and 60 questions respectively. In OpenAI's initial evaluation, GPT-5.2 scored 77% and 25% on the two tracks; research questions use a 0–10 rubric where a 7 counts as correct, graded by GPT-5. The results show progress on constrained scientific reasoning while exposing factual, arithmetic, and multi-step reasoning errors.

## Practical use

Useful for comparing scientific reasoning models, designing gradable research subtasks, and analyzing intermediate reasoning failures.

## Evidence and limitations

It does not evaluate the full research process, genuinely novel hypotheses, or real experiment interaction. Model grading has limitations, question selection may be biased toward internal models, and GPT-5.2 and other reasoning models were run with different reasoning-effort settings.

[Source](https://openai.com/index/frontierscience)
