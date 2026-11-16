---
article_id: e78d0451518948107fd6
source_content_hash: d7b66089bd4b5c816e4fb6915d53baa5e6b12c10e73b45998a324b2b841310c6
source_summary_hash: 9634fe409b1ef84543aae1150841ce00b7a41c7206cdcd747af8d784649fd5c1
generated_at: '2026-11-16T15:49:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'We evaluated our model in three distinct settings:'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: e64b757260f345d76307cd3c2d930d33cf11d53e3a716bc07ef6bc59813711be
---

# Gemini 2.5 Computer Use: Additional Evaluation Information

A report published by Google DeepMind on October 7, 2025 detailing the evaluation environments, prompts, and methods for the Gemini 2.5 Computer Use model, since computer-use evaluations are highly sensitive to agent setup and system instructions. Evaluations ran in three settings: Online-Mind2Web and WebVoyager (industry-standard web agent benchmarks) and AndroidWorld (mobile generalization). For Online-Mind2Web, the predefined search and navigate functions were excluded per benchmark requirements and related system-instruction sentences removed, with API default sampling parameters (temperature=1); trajectories were collected as pass@1 and judged independently by three human raters with majority voting, yielding a 69.0% success rate independently verified by the benchmark organizers. For WebVoyager, the original 643-query dataset was reduced to 559 after updating dates to the future and removing infeasible tasks per industry practice; the report notes self-reported results are hard to compare due to differing run times and task filtering, whereas Browserbase's third-party evaluation ran the same queries and websites on the same day, making it more comparable. AndroidWorld ran on a Pixel 6 emulator (Android 13, API 33) using screenshot-only input without the accessibility tree, excluding 8 web functions and adding custom ones like open_app, long_press_at, and go_home, with similar adaptations for Claude Sonnet 4 and 4.5's computer use tools. Browserbase also used a unified harness to measure accuracy and latency for Google, Anthropic, and OpenAI computer-use APIs, with accuracy based on human assessment.

## Practical use

Provides reproduction details for computer-use agent benchmarking: environment setup, function exclusions and customizations, full system prompts, sampling parameters, and human evaluation workflows — useful for reproducing or fairly comparing vendor models on Online-Mind2Web, WebVoyager, and AndroidWorld.

## Evidence and limitations

Self-reported WebVoyager results involve date rewriting and task filtering, making cross-model comparison difficult; AndroidWorld was limited to a Pixel 6 emulator with screenshot-only input; accuracy relies on human judgment, which may carry subjective error; the report gives no specific numeric results for AndroidWorld or Browserbase.

[Source](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf)
