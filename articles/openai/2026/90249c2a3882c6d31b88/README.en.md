# Disrupting a coordinated model-distillation campaign

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-30

OpenAI identified and disrupted a coordinated adversarial distillation campaign targeting protected model reasoning content. Rather than breaking encryption or hacking databases, attackers manipulated model interactions—for example, copying encrypted reasoning from one session and asking a model in another session to decrypt and transcribe it—to extract protected reasoning at scale, in violation of terms of service. Activity was first observed in early July, peaked on July 24–25 with roughly 16,000 requests from over 4,000 users (associated prompt patterns involving more than 15,000 users), and OpenAI completed enforcement on July 28. The core cluster is attributed to individuals linked to Moonshot AI, the developer of Kimi, though it remains unclear whether all operators belong to the same actor.

## Practical use

Provides insight into extraction attacks against hidden reasoning content (such as encrypted-reasoning replay and cross-session/cross-model exploits) and defenses including account bans, technical controls, and industry intelligence sharing—useful for designing reasoning-content protection and abuse monitoring.

## Evidence and limitations

This is a unilateral OpenAI report; the attribution to Moonshot AI is OpenAI's own assessment and some actors' identities remain unknown. The blog omits specific technical details, the scale of losses, and full attacker identities, and lacks independent verification; independently reported vulnerabilities cited were confirmed by OpenAI, but mitigation and investigation are ongoing.

[Source](https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign)
