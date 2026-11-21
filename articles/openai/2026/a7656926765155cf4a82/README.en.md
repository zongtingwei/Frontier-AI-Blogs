# How I stay in the flow with Ultrafast

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-20

The author shares practices for fast iteration in Codex's Ultrafast mode (launched with GPT-6.2 Astra and Sol, offering up to 4.5× faster token generation) across UI development, slides, and document editing: pairing it with hot-reload dev servers, in-app browser previews, short tasks, annotations, queued dictation, and Light/Low reasoning. They note overall speedup is limited when time is dominated by tool calls like builds, tests, compilation, or image generation: in an Android timer example, Standard took 16.7 seconds vs Ultrafast at 15.7, with ~13 seconds in unchanged testing time.

## Practical use

Offers a concrete method for judging when Ultrafast helps and doesn't, plus specific fast-iteration techniques. API users can set service_tier to ultrafast and measure end-to-end latency, favoring low tool-wait scenarios like doc Q&A, quick tool calls, and voice.

## Evidence and limitations

Data comes from the author's personal workflow and an official single-task example (average of three runs); the speedup depends on the ratio of model generation to tool-wait time and isn't universal. API promo pricing of 3× Standard runs until Feb 28, 2027, then reverts to 6×, which is time-bound pricing information.

[Source](https://developers.openai.com/blog/how-i-stay-in-the-flow-with-ultrafast)
