---
article_id: 2d3a533e91db8cea0f48
source_content_hash: 0bf6f7e5c4db36b00e3aea90c23bd45dc81b1825f41514810832e9c124d71ab6
source_summary_hash: 4ba7308e375d74f11914cdbb80e53c17bac4dd1526be129541dc25bdcb17e446
generated_at: '2026-12-19T06:35:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: can reason across audio, vision, and text in real time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:02+00:00'
  input_hash: 31b5b99fb0cace1703e3e5b0de5818a3c5745ddfa1e1e604929aaa16984d38fd
---

# Hello GPT-4o: OpenAI's flagship model for real-time text, audio, and vision

OpenAI's 2024 release GPT-4o ('o' for omni) is a single end-to-end trained model that accepts any combination of text, audio, image, and video inputs and generates text, audio, and image outputs. Audio response latency is as low as 232 ms (320 ms average), close to human conversational reaction time; text and code performance matches GPT-4 Turbo, non-English text improved markedly, and on the API it is 2x faster, half the price, with 5x higher rate limits. At launch only text and image inputs with text output were public, audio output was limited to preset voices, and other modalities awaited later infrastructure and safety work.

## Practical use

Explains GPT-4o's modal architecture at release (replacing the earlier three-model Voice Mode pipeline), the new tokenizer's compression gains across 20 languages (e.g., Gujarati tokens dropping from 145 to 33), release scope and API pricing, and risk assessments under the Preparedness Framework (cybersecurity, CBRN, persuasion, and model autonomy all rated at most medium risk, with 70+ external red-team experts).

## Evidence and limitations

This is the official 2024 launch announcement, so capability and availability descriptions do not reflect the current state; audio and video modalities were not fully open at the time. Token compression ratios are based on specific example sentences and may not generalize, and risk ratings are OpenAI's self-reported results.

[Source](https://openai.com/index/hello-gpt-4o)
