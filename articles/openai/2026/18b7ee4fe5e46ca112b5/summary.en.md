---
article_id: 18b7ee4fe5e46ca112b5
source_content_hash: c4ed2158602f4aaf33b0a377aa3d8eb1eaf58280423154e7243e1f3a6e8b30e8
source_summary_hash: 8a8539bd3c05924261667af75404c0bd3c79630037af50f649edc562fce8bbd8
generated_at: '2026-11-13T10:48:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We train a model on IH‑Challenge and produce an internal model
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: 3c86a58938a9f553ed99474cfd09949ff9ba9779ba40e4b5b923eaa64143ecd9
---

# Improving instruction hierarchy in frontier LLMs

The article introduces IH-Challenge, a reinforcement-learning training set of simple, programmatically scoreable conflict tasks that are hard to game by blanket refusal, training models to handle instructions by trust hierarchy. OpenAI reports the resulting internal model, GPT-5 Mini-R, beats baselines on multiple instruction-hierarchy tests, safety rule adherence, and prompt injection via tool outputs, generalizing to held-out attacks. Not all general-capability metrics improved; chat win rate and preference scores in the tables declined.

## Practical use

Offers a reference for constructing instruction-conflict training tasks, especially for separating task difficulty, scoring error, and over-refusal, and checking whether training gains transfer to prompt-injection defense.

## Evidence and limitations

Results come from an internal model and the listed evaluations, with some metrics flat or worse, so no overall claim of no capability regression is warranted; improvements on static attack tests do not mean all prompt injections are resisted in deployment.

[Source](https://openai.com/index/instruction-hierarchy-challenge)
