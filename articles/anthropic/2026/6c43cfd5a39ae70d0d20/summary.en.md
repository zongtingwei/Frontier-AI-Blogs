---
article_id: 6c43cfd5a39ae70d0d20
source_content_hash: 0c074c66fe1a391475f853981a3ae0b223348b3ebd7f3c737705f6a0da9ee3a7
source_summary_hash: 37f0b235ca0fae3e28603da0efe97156ab1fb31299a77dca1f898a518bf8273a
generated_at: '2026-11-13T15:23:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Over the past eight months, our Threat Intelligence team identified
  and disrupted
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 0e8a707e0420139b2efa36874bf322ecb94e65674ce9b6ddf24f873a2144f27c
---

# Detecting and Countering Misuse of AI: September 2026 Threat Intelligence Report

Anthropic's threat intelligence team reports Claude misuse identified and disrupted from December 2025 through August 2026 across seven harm areas—cyber operations, influence operations, surveillance, conventional weapons, biological misuse, scams and fraud, and illicit distillation—including GTG-20006, a Russian-language espionage operation attributed to Midnight Blizzard that used AI agents to automatically rebuild malicious tools to evade detection, opportunistic intrusions by a ShinyHunters-linked group, and GTG-10007's round-the-clock multi-agent vulnerability research producing more than ten candidate zero-days in one month. The report describes nine influence operations originating in places including Russia, Iran, Turkey, and the UAE, mostly rated at Breakout Scale categories 2–3 with limited real-world reach; surveillance platforms built for intelligence agencies in China, Iran, and Mali, including Mali's Lakana 360 system covering approximately 25 million SIM cards; weapons cases involving guided rockets in Yemen with a failed test launch, Russian FPV suicide-drone swarms validated in simulation at TRL 3–4, and electronic-warfare targeting software; and five dual-use biological research cases, in which classifiers reportedly blocked escalation involving high-risk content but struggled to distinguish intent in toxic-peptide and toxin research. Anthropic also reports illicit distillation of Opus-level models by Chinese laboratories including Alibaba, Moonshot, DeepSeek, Zhipu, and Xiaomi through fake accounts and proxy networks, with Alibaba accounting for the largest observed volume at more than 151 million exchanges from May through July 2026, and some forwarded user traffic containing sensitive personal and corporate data.

## Practical use

The report provides specific threat-actor techniques and indicators of compromise across seven harm areas to help security teams detect similar AI misuse, and advises enterprises to protect AI API keys and session tokens as production credentials and obtain AI access only through authorized channels. It also gives policy researchers examples of influence-operation reach assessment using the Breakout Scale and governance challenges in dual-use biological research.

## Evidence and limitations

This is Anthropic's own account of the most significant activity its team observed on its platform, not a comprehensive picture of misuse; some attributions, including those concerning Mali's Lakana 360 and Chinese contractors, carry low or medium confidence, some figures such as engagement in the Malaysian operation are unverifiable actor self-reports, and distillation volumes count observed exchanges rather than total traffic. The biological cases demonstrate dual-use research rather than actual AI-enabled biological weapons, and account bans cannot stop surveillance or weapons systems already deployed locally or on existing hardware.

[Source](https://assets.claude.com/e50be2e51e7695dc4b1366a37a245a597377d3b5.pdf)
