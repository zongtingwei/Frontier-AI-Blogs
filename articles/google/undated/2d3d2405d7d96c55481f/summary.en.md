---
article_id: 2d3d2405d7d96c55481f
source_content_hash: 8b218e97b57740543e2f4206516d47afed874422a8010230f3da6b3a73d17fd4
source_summary_hash: db74dc43568a988ef9857172f18900dcdb3d02d423525068082e1b463695766d
generated_at: '2026-11-16T15:52:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: may exhibit some of the general limitations of foundation models, such
  as hallucinations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:45+00:00'
  input_hash: 21de76d04b35e27a8b01789cd275651e49905c3669d6612754f222fbfb757b72
---

# Gemini 3.7 Flash Model Card

This is the official model card for Gemini 3.7 Flash, released in August 2026. The model is an iteration of the Gemini 3 family built on Gemini 3.6 Flash, with core improvements in reasoning algorithms and support for agentic video understanding, plus customizable thinking configurations to trade off quality, cost, and latency. It accepts text, image, audio, and video input with a 1M token context window and 64K text output, is distributed via the Gemini App, Gemini API, and Google AI Studio, and was evaluated on reasoning, coding, agentic tool use, multimodal, multilingual, and long-context benchmarks. Automated safety evaluations relative to Gemini 3.6 Flash showed text-to-text safety +1.17pp (lower is better), multilingual safety -0.48pp, tone -0.47pp (higher is better), and unwarranted refusals +0.84pp (lower is better); human red-teaming confirmed child safety met release thresholds, with safety similar to or better than Gemini 3.6 Flash. Under the April 2026 Frontier Safety Framework, the model reached no tracked or critical capability levels, though the CBRN Uplift Level 1 CCL and cybersecurity CCL hit alert thresholds. Known limitations include hallucinations, a knowledge cutoff of March 2026 (January 2025 for some domains), and occasional slow responses or timeouts.

## Practical use

Provides official specifications, distribution channels, benchmark coverage, specific automated safety evaluation numbers, and Frontier Safety Framework conclusions across CBRN, cybersecurity, harmful manipulation, and ML R&D, serving as an official reference for model selection and understanding its safety boundaries.

## Evidence and limitations

Training data, architecture, and hardware details defer to the Gemini 3.6 Flash model card without specifics; the page 5 benchmark table values are not included in the text. Safety results are automated rather than human or red-team evaluations, are not directly comparable to earlier model cards due to evaluation-set updates, and red-teaming only compared against Gemini 3.1 Pro; the knowledge cutoff limits awareness of later events.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-7-Flash-Model-Card.pdf)
