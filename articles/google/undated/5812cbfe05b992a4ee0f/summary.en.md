---
article_id: 5812cbfe05b992a4ee0f
source_content_hash: fae576476a68579ca27d4f5575a7bd617e1d108bddebf52dd72f84014374d7bb
source_summary_hash: 1515b7f5122d39e92318ebbdcf7861d15daaad5e5b17e6e8bbb349e328781ac4
generated_at: '2026-11-16T15:51:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini 3 Flash significantly outperforms Gemini 2.5 Pro across a range
  of benchmarks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: 46be28e414dde672425e9c2f55423b2225663c5337fdafe114333bdcb64ae824
---

# Gemini 3 Flash Model Card

The report describes Gemini 3 Flash, a natively multimodal reasoning model built on Gemini 3 Pro's reasoning foundations, with thinking levels to trade off quality, cost, and latency. It accepts text, image, audio, and video inputs with up to a 1M-token context window and 64K-token text output, trained on Google TPUs with JAX and ML Pathways. Evaluated on reasoning, multimodal, agentic tool use, multilingual, and long-context benchmarks, Google reports it significantly outperforms Gemini 2.5 Pro on benchmarks requiring stronger reasoning and multimodal capabilities (results as of December 2025). Automated safety evaluations versus Gemini 2.5 Flash showed text safety -3.1%, multilingual safety +0.1% (non-egregious), image safety -2.3%, tone +3.8%, and unnecessary refusals -10.4%, with human review attributing most safety declines to false positives or non-serious content; child safety red-teaming met launch thresholds with no severe issues found. Frontier safety conclusions are borrowed from Gemini 3 Pro, with Flash judged lower-capability and unlikely to reach any critical capability level (CCL), and thus deployable; training data, architecture details, known limitations, and acceptable use are deferred to the Gemini 3 Pro model card.

## Practical use

Useful for understanding Gemini 3 Flash's input/output specs, performance and safety comparisons with 2.5 Pro and 2.5 Flash, intended use cases (agentic workflows, everyday coding, reasoning planning, multimodal analysis), and deployment rationale. For more data or evaluation details, the report directs readers to the Gemini 3 Pro model card and official evaluation methodology pages.

## Evidence and limitations

The report provides no actual benchmark score tables, with performance comparisons described only qualitatively, and training data and known limitations are inherited from the Gemini 3 Pro card without elaboration. Safety results come from automated evaluations (not human or red-team scoring) using an improved evaluation suite, so they are not directly comparable to earlier model cards, and the frontier safety conclusion is inferred from Gemini 3 Pro rather than directly assessed on Flash; the report reflects the state as of December 2025.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Flash-Model-Card.pdf)
