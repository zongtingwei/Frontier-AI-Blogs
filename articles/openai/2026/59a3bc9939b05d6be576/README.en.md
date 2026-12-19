# Introducing GPT-Live-1.2 with full-duplex video

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-18

GPT-Live-1.2 extends its full-duplex audio architecture to video, letting the model listen, speak, and process camera footage or a shared screen during voice conversations, and delegate complex reasoning tasks to frontier models. It becomes the default voice model for Plus, Pro, Business, and Enterprise users, with real-time video and screen sharing on iOS and Android; GPT-Live-1.2 Quip is the default for Free and Go users. The company reports it scores at or above the other evaluated models on 4 of 5 video benchmarks and 4 of 5 speech benchmarks, and adds multilingual speech, bringing ChatGPT to 41 voices across 11 languages.

## Practical use

Readers can learn how full-duplex video works in practice (step-by-step guidance, text translation, screen sharing) and how to integrate via API, including the speech_eagerness parameter for tuning response timing; developers can build voice agents that simultaneously listen, speak, and see.

## Evidence and limitations

Benchmark scores and competitor comparisons are company-reported, with some competitor scores taken from their blogs or papers and adapted evaluation protocols. The company acknowledges real-time video may miss fast motions, misread small text, or misjudge step completion; safety evaluations were self-conducted, and accessibility use cases reflect third-party trial feedback rather than general results.

[Source](https://openai.com/index/introducing-gpt-live-1-2)
