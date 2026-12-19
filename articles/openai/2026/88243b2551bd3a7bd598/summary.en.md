---
article_id: 88243b2551bd3a7bd598
source_content_hash: a3d194053802b8aa2052f1848af49b2cde991065a2f3a9a0d5df2d7d31b2b919
source_summary_hash: e7f7ef8c3e76e08ebbbf17f197a72d7bd27054caa1bb4c996f7303d2ac5a6adc
generated_at: '2026-12-19T06:37:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a server-side compiler that turns the model’s response into a JavaScript
  program
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:44+00:00'
  input_hash: 45407b698d574a089d4667300e4187b81199ab7de5e6752f08641c32f4a8497e
---

# How We Built Intelligent UI in ChatGPT

OpenAI describes ChatGPT's Intelligent UI system, which lets the model generate a dedicated interface for each answer using JSX syntax, proprietary components, and a server-side compiler that turns the model's response into a JavaScript program. Earlier attempts at inline HTML generation were slow and prone to crashing mobile WebViews, while prebuilt answer cards could not cover diverse requests, so the team built a server-side compiler, a client-side runtime sandbox, and platform-native renderers. Through default component styles, streaming rendering, and token-efficiency optimizations, CPU overhead of the new stack was reduced from doubling to low single-digit percentages before launch, and automated red-teaming was used to test for data-exfiltration risks.

## Practical use

Shows the technical path and tradeoffs of ChatGPT's response system evolving from Markdown to dynamic interfaces, including concrete engineering decisions on streaming compilation, state persistence, sandbox security, and performance optimization—useful for products building model-generated UIs.

## Evidence and limitations

The content is OpenAI's official description of its own product; performance and security figures are self-reported with no third-party verification. Examples like the weather comparison are demonstrative, not independent evaluations.

[Source](https://openai.com/index/how-we-built-intelligent-ui)
