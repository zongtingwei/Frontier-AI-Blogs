---
article_id: 93dc5dee213209423c58
source_content_hash: 383119d315e16417464bc6e0cc74bf9617ac39c9a484c6566fbc65277c6f4306
source_summary_hash: 904e47ba338ce843c10edd31d4f59e5dea2bfbbf23d57a1b297200ca15a8689b
generated_at: '2026-11-19T05:34:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "long-running agent workflows\n\n   ●​\n   complex, tool-heavy tasks\n\
  \n   ●​\n   fast, disciplined execution on its own"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:33+00:00'
  input_hash: 2756d8ec8dfd0dbd736648d51f4f433a367b3df2dd7d303f545aef1c7a881fbb
---

# Gemini 4 Neon Model Card: A Mid-Tier Model for Complex Coding and Enterprise Workflows

The report introduces Gemini 4 Neon, a model adapted from Gemini 4 Carbon that sits between Carbon (long-running complex projects) and Hydrogen (fast everyday execution), targeting complex coding, analytical reasoning, and production-grade enterprise workflows with an emphasis on balancing depth and efficiency. It supports text, image, audio, and video inputs with a unified context window of up to 1M tokens, 64K tokens of synchronous output by default, extendable to 1M via background long decoding; training data, architecture, and hardware details follow the Gemini 4 Carbon model card. Released in November 2026 and distributed via the Gemini app, Gemini API, and Google AI Studio, it was evaluated on agentic coding, knowledge work, computer use, multimodal understanding, science and math, and reasoning, with specific scores on the official evaluation page. On safety, internal automated evaluations showed performance comparable to Gemini 4 Hydrogen on text, multilingual, and image content safety (differences of 0.00pp, -0.40pp, and +1.90pp respectively), with refusal tone improved by 1.25pp and unnecessary refusals reduced by 3.00pp. MCC assessment showed general capability improvements over Gemini 4 Argon but below the MCC threshold, so Argon's T/CCL determinations carry over: biology and cyber CCL cannot be ruled out, CBRN-uplift TCL, harmful manipulation, and ML R&D-related CCL are not met, and Loss-of-Control covertness and situational awareness TCL cannot be ruled out. The knowledge cutoff is March 2026.

## Practical use

Helps users understand the model's capability positioning, context and output limits, suitable use cases (long-horizon agentic workflows, tool-heavy tasks, cyber defense, iterative codebase debugging, multimodal knowledge work), and its safety evaluation results and frontier safety risk determinations, aiding model selection and risk assessment.

## Evidence and limitations

The report presents automated evaluation results, not human evaluations or red-teaming; specific benchmark scores are not listed in the card itself. Architecture, training data, and hardware details are referenced from the Gemini 4 Carbon model card without elaboration, the full safety and security report was marked 'coming soon' at the time, and the product and evaluation data reflect the state at the November 2026 release.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf)
