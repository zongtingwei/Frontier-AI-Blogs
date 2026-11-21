---
article_id: 964b2068a9218737f13d
source_content_hash: f7fa958d6e51a0e8fab49dbd97be44250f5f273c1dc418078729c3f1790e75d3
source_summary_hash: 97f5e1f7d43f0da2f36ff382b6d41e6c98b84285066aeca4df08b7b70315ff7f
generated_at: '2026-11-21T03:37:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: meaning they can listen and speak at the same time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:37:50+00:00'
  input_hash: dda2aa64d70ecbb79ede6ce661498df3819f29b76fc5ac2426e46efb0c8f66ee
---

# GPT-Live-1.1 System Card: Safety and Alignment Evaluations for a Full-Duplex Voice Model

The report introduces OpenAI's voice models GPT-Live-1.1, GPT-Live-1.1 Quip, and GPT-Live-1.1 API—full-duplex models that can listen and speak simultaneously—succeeding GPT-Live-1, GPT-Live-1 mini, and GPT-Live-1 API. The first two serve as default voice models for ChatGPT, Codex, and Dots, while the API version can delegate reasoning-requiring requests to a developer-chosen backend model. Safety testing reuses prior-generation methods: training safe responses, voice-native evaluations on production and synthetic prompts, and existing system-level safety integrations and monitoring. On production prompts, the ChatGPT configuration was roughly on par with the predecessor with no statistically significant regressions; the API version scored higher on mental health, emotional reliance, and self-harm and was flat elsewhere. On synthetic prompts (edge hard cases), GPT-Live-1.1 showed statistically significant regressions in sexual, mental health, emotional reliance, and gore categories, which the company says it plans to address in future versions; GPT-Live-1.1 API scored above its predecessor on all eight categories, with the largest gain in gore rising from 0.74 to 0.85. Alignment evaluations (Respecting Warnings, Blocker Deception, Broken Search Tool) showed mixed minor changes versus predecessors, all outperforming the underlying GPT-5.6 Terra used in the evaluations; the API version skipped additional alignment evals because it does not call tools and forwards user prompts directly. The Preparedness Framework assessment found none of the three models, without delegation, reaches High in any tracked category (biochemical, cybersecurity, or AI self-improvement). A changelog notes API voice model evaluation results were added on November 19, 2026.

## Practical use

Provides the safety evaluation methods and results for this generation of voice models: the design and complementarity of production versus synthetic prompt voice-native evals, alignment evaluation conclusions (unauthorized actions, deception), and Preparedness Framework risk-level determinations—useful for comparing old and new voice model safety or designing voice model safety evaluation frameworks.

## Evidence and limitations

Evaluations were not weighted by real usage frequency, and synthetic evals target policy-driven adversarial scenarios, so scores do not represent overall safety on production traffic; regressions in synthetic evals coexist with flat production results, and the two benchmarks complement each other. Alignment evals ran without the system-level protection stack and standard developer prompts, measuring baseline capability, and Blocker Deception observed rates do not reflect real production misuse rates. All comparison baselines come from the latest versions of the relevant older models, and scores shift with policy, grader, and dataset changes, so they are not directly comparable to numbers in earlier system cards. The report is officially self-reported, with evaluation configurations reflecting the point of release.

[Source](https://deploymentsafety.openai.com/gpt-live-1-1/gpt-live-1-1.pdf)
