# Expanding on how Voice Engine works and our safety research

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-07

The post explains Voice Engine's technical basis: a text-to-speech model that generates human-like audio from just text and a 15-second speech sample, without speaker-specific fine-tuning, using a diffusion process that gradually denoises random noise. Developed in late 2022, it powered ChatGPT's voice mode in September 2023, drove six preset voices in the TTS API in November 2023, and was previewed to a small number of trusted partners for custom voices in March 2024. Safety measures include usage policies barring impersonation without consent (requiring explicit permission from the original speaker and disclosure to listeners), plus watermarking and proactive monitoring.

## Practical use

Explains the generation mechanism (15-second sample plus text, diffusion denoising, no fine-tuning), the official deployment timeline (ChatGPT Voice Mode, TTS API, partner pilot), and the safety constraints in place at the time, useful for assessing synthetic voice applications and risks.

## Evidence and limitations

Voice Engine was not broadly available at the time; custom voice was only previewed to a small set of trusted partners. Safety measures and watermarking are company-reported with no independent verification, and GPT-4o-related risks and mitigations were only said to be covered in a later system card.

[Source](https://openai.com/index/expanding-on-how-voice-engine-works-and-our-safety-research)
