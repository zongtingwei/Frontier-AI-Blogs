# Build more natural voice experiences with GPT-Live-1 in the API

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-10

OpenAI announced the GPT-Live-1 voice model in the API, which handles listening and speaking in a single model, replacing the traditional STT-LLM-TTS pipeline and reducing latency and brittle interruption handling. It can delegate deep reasoning and tool calls to backend models (such as GPT-6 Astra or third-party models), lets developers control tone, pacing, and style via system prompts, and natively provides ASR transcripts with response text, turn detection, and telephony deployment. The company reports a 30 percentage point Full Duplex Bench improvement over GPT-Realtime-2.1, a top Tau3 ranking when paired with Astra (medium), and early customer Speak reporting nearly 80% fewer interruptions; the voice-layer pricing is $0.05 per minute.

## Practical use

Explains the architectural simplification for full-duplex voice agents, backend model pairing options (e.g., Luna for high-frequency tasks, Astra for complex customer service), pricing, and the dimensions of benchmarks like Full Duplex Bench and Tau3, useful for planning voice application technology choices.

## Evidence and limitations

Benchmark scores and interruption-reduction figures come from OpenAI self-reporting or early customer evaluations, not independent third-party verification; Tau3 and banking task results depend on specific backend configurations (e.g., Astra medium, Terra low). Voice options and language support are still expanding, and a limited-time demo suggests features may change over time.

[Source](https://openai.com/index/introducing-gpt-live-1-in-the-api)
