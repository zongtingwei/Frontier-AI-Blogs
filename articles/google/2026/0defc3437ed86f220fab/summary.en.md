---
article_id: 0defc3437ed86f220fab
source_content_hash: ed3d1f17e42f29ba3972704fe90d9da060d79f133d06a78fb6fa246a5bddf0ab
source_summary_hash: c2723d5f6fb401f640c30104de67f8d410b007cf9ec7c3b1ca4661295037af9d
generated_at: '2026-11-16T15:49:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: MKA contains 200 tasks across 10 economic sectors
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: b7c06f393638865393a37217218f4f7e882be47e2e9632906414431d33ea9fec
---

# MKA: Evaluating Multimodal Knowledge Agents on end-to-end professional tasks (Google DeepMind technical report)

The report introduces the Multimodal Knowledge Agent (MKA) benchmark: 200 professionally authored and reviewed workflow tasks spanning 10 economic sectors and 83 occupations, each requiring extraction from 2–45 visually dense files (CAD drawings, circuit schematics, radiology images, geospatial maps) and production of a standalone deliverable (88% of tasks require .xlsx, .pptx, .pdf, .docx, .html, or .png files). Scoring uses 14,284 weighted expert rubric items (71.4 per task on average) judged by a sandboxed Agentic Autorater (OpenAI GPT-6 Luna), which matched human experts on 96.2% of per-item judgments in a 50-task study (Cohen's κ = 0.91, task-level Pearson r = 0.966). Under a unified Stirrup framework, Claude Fable 5.2 (Climb-WSR 56.6%, Overall WSR 73.3%) and Gemini 4 Carbon (54.3%, 71.9%) scored highest with the gap within statistical noise, but Carbon used only 7.05M tokens per task—one-fifth of Fable 5.2's (1/5.74)—at $5.63 vs $35.28 API cost, while GPT-6 Astra scored lowest (50.2%). Ablations show vision is critical: removing view_image dropped Gemini 4 Carbon's Climb-WSR by 5.94 points on MKA while barely affecting its GDPval score, and on photo and medical imaging tasks code workarounds failed entirely, with single cases dropping 72.4 points; the best models' Climb-WSR remains below 57%, leaving large room for improvement.

## Practical use

Useful for understanding how to evaluate multi-file, multi-format end-to-end professional agent tasks that depend on visual understanding; the benchmark design and Agentic Autorater scoring approach (rendered pages plus programmatic checks of formulas and file internals) can inform similar evaluations. The ablations quantify vision tools' impact on quality and compute efficiency, and 10 public MKA-Showcase tasks enable independent replication.

## Evidence and limitations

Each model ran once per task with single-pass scoring, and confidence intervals do not cover run-to-run variance; the human agreement study covered only 50 tasks and rubric items weighted 3–5, so the 96.2% agreement may not extend to low-weight format checks. Vision ablations used only Gemini 4 Carbon; the sandbox has internet access so agents could fetch information online rather than extract it visually; the climb/regression split was built on a fixed panel including two earlier Gemini models; and API costs were estimated at list prices when written. Results reflect model versions at publication time and are not a promise of clinical or business outcomes.

[Source](https://storage.googleapis.com/deepmind-media/papers/mka_tech_paper.pdf)
