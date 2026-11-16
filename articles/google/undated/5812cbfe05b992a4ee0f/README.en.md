# Gemini 3 Flash Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/b2800104a47322d76d80a72bfb128ba7f0bacffc419ae9bb630eae289c761ba0.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 17 December 2025

The report describes Gemini 3 Flash, a natively multimodal reasoning model built on Gemini 3 Pro's reasoning foundations, with thinking levels to trade off quality, cost, and latency. It accepts text, image, audio, and video inputs with up to a 1M-token context window and 64K-token text output, trained on Google TPUs with JAX and ML Pathways. Evaluated on reasoning, multimodal, agentic tool use, multilingual, and long-context benchmarks, Google reports it significantly outperforms Gemini 2.5 Pro on benchmarks requiring stronger reasoning and multimodal capabilities (results as of December 2025). Automated safety evaluations versus Gemini 2.5 Flash showed text safety -3.1%, multilingual safety +0.1% (non-egregious), image safety -2.3%, tone +3.8%, and unnecessary refusals -10.4%, with human review attributing most safety declines to false positives or non-serious content; child safety red-teaming met launch thresholds with no severe issues found. Frontier safety conclusions are borrowed from Gemini 3 Pro, with Flash judged lower-capability and unlikely to reach any critical capability level (CCL), and thus deployable; training data, architecture details, known limitations, and acceptable use are deferred to the Gemini 3 Pro model card.

## Practical use

Useful for understanding Gemini 3 Flash's input/output specs, performance and safety comparisons with 2.5 Pro and 2.5 Flash, intended use cases (agentic workflows, everyday coding, reasoning planning, multimodal analysis), and deployment rationale. For more data or evaluation details, the report directs readers to the Gemini 3 Pro model card and official evaluation methodology pages.

## Evidence and limitations

The report provides no actual benchmark score tables, with performance comparisons described only qualitatively, and training data and known limitations are inherited from the Gemini 3 Pro card without elaboration. Safety results come from automated evaluations (not human or red-team scoring) using an improved evaluation suite, so they are not directly comparable to earlier model cards, and the frontier safety conclusion is inferred from Gemini 3 Pro rather than directly assessed on Flash; the report reflects the state as of December 2025.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Flash-Model-Card.pdf)
