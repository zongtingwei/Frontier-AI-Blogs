---
article_id: 646f1157fd8be029a59f
source_content_hash: 9871eb55370328bc8422d9c505d5f22ff367a7911887347c3aeb25e5201f1fff
source_summary_hash: 0c01ab05fefc7fffec0d71b883d575cb4eb16ffc5ec87de54c77d2597fd06327
generated_at: '2026-12-19T06:35:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: trained to think for longer before responding. These are the smartest
  models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:09+00:00'
  input_hash: a674efb258205cb1c179095fed63fdefad60a4b8b9fb26b618c11ce9114fa04a
---

# Introducing OpenAI o3 and o4-mini

OpenAI released the o3 and o4-mini reasoning models in April 2025. o3 targets coding, math, science, and visual perception, achieving then-SOTA results on benchmarks like Codeforces, SWE-bench, and MMMU, with external expert evaluations showing 20% fewer major errors than o1 on hard real-world tasks; o4-mini is a smaller, efficient model that performed best on AIME 2024 and 2025, reaching 99.5% pass@1 on AIME 2025 with the Python interpreter (o3: 98.4%). Both models were the first in ChatGPT to agentic ally combine all tools—web search, Python file analysis, image reasoning, and image generation—and could incorporate images directly into their chain of thought (e.g., interpreting blurry whiteboard photos or sketches). OpenAI reported good performance on internal refusal benchmarks and, under the updated Preparedness Framework, both models scored below the 'High' threshold in biochemistry, cybersecurity, and AI self-improvement; the release was accompanied by the open-source Codex CLI terminal coding agent.

## Practical use

Useful for the models' benchmark scores at launch, cost-performance comparisons, the multimodal 'thinking with images' mechanism, and safety evaluation methods, including SWE-bench and AIME evaluation details, API access, and the design of terminal coding agents like Codex CLI.

## Evidence and limitations

Availability and capabilities reflect April 2025: o3 and o4-mini have since been removed from ChatGPT and deprecated in the API. AIME results were obtained with tools like the Python interpreter and are explicitly not comparable to tool-free models; SWE-bench used a fixed n=477 task subset, and browsing evaluations may not be fully reproducible due to backend differences between ChatGPT and API search; error-reduction and cost conclusions are vendor-reported, with evaluation details in the official system card.

[Source](https://openai.com/index/introducing-o3-and-o4-mini)
