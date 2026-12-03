# Introducing Gemini 4 Live and Gemini 4 Live Translate

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-02

Google introduced Gemini 4 Live, which cuts time-to-first-audio to 0.39 seconds—more than 3x faster than Gemini 3.8 Live—and scores 79.6% on Tau Voice v2 at high thinking level versus 65.1% for the previous model, with custom voice cloning and proactive video support. Gemini 4 Live Translate reduces translation start latency from over 3 seconds to under 2, covers 70+ languages, and adds automatic echo cancellation. Both models offer 2,000+ preset voices via AI Studio and the Gemini Live API, and are deployed in Search Live, Google Translate, Google Meet, and smart glasses.

## Practical use

Developers can use the latency and benchmark data (Tau Voice v2, S2S AutoMQM) to evaluate model choices and build voice agents or real-time translation apps using the live API, proactive video, and preset voice library; general users can see how these features land in Google Translate and Meet.

## Evidence and limitations

Latency and quality figures are Google self-reported benchmark results, and some competitor scores come from those parties' public papers or blogs; evaluation conditions have scope limits (e.g., ProactiveVideoQA uses only WEB and EGO subsets, covering 82.7% of turns), and product availability reflects information at the time of the blog post.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate)
