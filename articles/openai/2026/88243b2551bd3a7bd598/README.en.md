# How We Built Intelligent UI in ChatGPT

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-18

OpenAI describes ChatGPT's Intelligent UI system, which lets the model generate a dedicated interface for each answer using JSX syntax, proprietary components, and a server-side compiler that turns the model's response into a JavaScript program. Earlier attempts at inline HTML generation were slow and prone to crashing mobile WebViews, while prebuilt answer cards could not cover diverse requests, so the team built a server-side compiler, a client-side runtime sandbox, and platform-native renderers. Through default component styles, streaming rendering, and token-efficiency optimizations, CPU overhead of the new stack was reduced from doubling to low single-digit percentages before launch, and automated red-teaming was used to test for data-exfiltration risks.

## Practical use

Shows the technical path and tradeoffs of ChatGPT's response system evolving from Markdown to dynamic interfaces, including concrete engineering decisions on streaming compilation, state persistence, sandbox security, and performance optimization—useful for products building model-generated UIs.

## Evidence and limitations

The content is OpenAI's official description of its own product; performance and security figures are self-reported with no third-party verification. Examples like the weather comparison are demonstrative, not independent evaluations.

[Source](https://openai.com/index/how-we-built-intelligent-ui)
