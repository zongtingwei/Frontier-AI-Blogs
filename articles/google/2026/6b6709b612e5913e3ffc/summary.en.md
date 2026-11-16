---
article_id: 6b6709b612e5913e3ffc
source_content_hash: b85d76f3fcca81d222c42c65e062d364fd186075121df389240fb5d0f14bf627
source_summary_hash: bb10ef8fe5a3e79e9956d9a171037057312619738165eefa6005d12ecdc393bd
generated_at: '2026-11-16T07:19:15+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Our evaluations show significant increases in task precision, robustness,
  and speed.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T07:20:33+00:00'
  input_hash: 5c9e874d7c2728d78640e2da406b5c64a18bc4a162a289204d96aba62f6356b4
---

# Gemini Robotics 2.5: Improving Robotic Dexterity, Industrial Reliability, and Safety Controls

The blog introduces the vision-language-action model Gemini Robotics 2.5, reporting company evaluations across about 200 tasks, including tool use and deformable-object manipulation, with success rates improving by 30%–100% depending on task type and completion speeds increasing by 20%–30% over previous baselines. In a proof of concept on a Mercedes-Benz production line, Apollo 2 combined embodied reasoning and action models to sort and kit automotive parts with a 96% success rate. The model also uses inference-time guidance to avoid physical risks and draws on Gemini 4 Argon to generate simulated practice tasks, build digital twins, and analyze failures.

## Practical use

The work offers robotics developers a reference approach for combining real demonstrations with simulation data, analyzing failures through video, and iteratively validating improvements. The industrial parts-kitting pilot illustrates how embodied reasoning and action models can divide responsibilities.

## Evidence and limitations

The results are company-reported evaluations and a production-line proof of concept; the post does not provide full sample sizes, statistical uncertainty, or long-term operating data, so they do not establish broad industrial reliability. The 99.5% jailbreak resistance rate is Gemini 4 Argon's result on a prompt benchmark, not a measure of safety in physical robot operations.

[Source](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence)
