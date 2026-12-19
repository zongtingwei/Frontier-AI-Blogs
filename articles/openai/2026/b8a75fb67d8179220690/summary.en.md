---
article_id: b8a75fb67d8179220690
source_content_hash: 6ba29e8a53f6850315e6507e0d3d005b69bc26aa1b26c2e174faf40f48c15718
source_summary_hash: 4d604778b9b7d11f4d2fa8a9e5a0d71db9a42d3753dca349b1560436b95941ce
generated_at: '2026-12-19T06:34:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: improves Full Duplex Bench performance by 30 percentage points over
  GPT‑Realtime‑2.1
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:04+00:00'
  input_hash: 43d876123376df14523fbd68338ed8ac18f9784360e5e9e00780e88ee5c0f014
---

# Build more natural voice experiences with GPT-Live-1 in the API

OpenAI announced the GPT-Live-1 voice model in the API, which handles listening and speaking in a single model, replacing the traditional STT-LLM-TTS pipeline and reducing latency and brittle interruption handling. It can delegate deep reasoning and tool calls to backend models (such as GPT-6 Astra or third-party models), lets developers control tone, pacing, and style via system prompts, and natively provides ASR transcripts with response text, turn detection, and telephony deployment. The company reports a 30 percentage point Full Duplex Bench improvement over GPT-Realtime-2.1, a top Tau3 ranking when paired with Astra (medium), and early customer Speak reporting nearly 80% fewer interruptions; the voice-layer pricing is $0.05 per minute.

## Practical use

Explains the architectural simplification for full-duplex voice agents, backend model pairing options (e.g., Luna for high-frequency tasks, Astra for complex customer service), pricing, and the dimensions of benchmarks like Full Duplex Bench and Tau3, useful for planning voice application technology choices.

## Evidence and limitations

Benchmark scores and interruption-reduction figures come from OpenAI self-reporting or early customer evaluations, not independent third-party verification; Tau3 and banking task results depend on specific backend configurations (e.g., Astra medium, Terra low). Voice options and language support are still expanding, and a limited-time demo suggests features may change over time.

[Source](https://openai.com/index/introducing-gpt-live-1-in-the-api)
