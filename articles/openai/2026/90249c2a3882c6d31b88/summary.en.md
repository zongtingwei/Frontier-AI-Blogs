---
article_id: 90249c2a3882c6d31b88
source_content_hash: 6e2208a4ba4663c143fc2e6102ee0462f014a89444e50633e3dc7360b42141f9
source_summary_hash: 450b592a59ff6d34475531d609358ef547f590f1e106b9842c384333730abd8c
generated_at: '2026-12-16T03:47:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: they manipulated model interactions so that protected reasoning could
  be reproduced in forms visible to the requester
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:12+00:00'
  input_hash: 5b0626052a7104200db0620194de387295360dc09361bfec8d4de09a041058f0
---

# Disrupting a coordinated model-distillation campaign

OpenAI identified and disrupted a coordinated adversarial distillation campaign targeting protected model reasoning content. Rather than breaking encryption or hacking databases, attackers manipulated model interactions—for example, copying encrypted reasoning from one session and asking a model in another session to decrypt and transcribe it—to extract protected reasoning at scale, in violation of terms of service. Activity was first observed in early July, peaked on July 24–25 with roughly 16,000 requests from over 4,000 users (associated prompt patterns involving more than 15,000 users), and OpenAI completed enforcement on July 28. The core cluster is attributed to individuals linked to Moonshot AI, the developer of Kimi, though it remains unclear whether all operators belong to the same actor.

## Practical use

Provides insight into extraction attacks against hidden reasoning content (such as encrypted-reasoning replay and cross-session/cross-model exploits) and defenses including account bans, technical controls, and industry intelligence sharing—useful for designing reasoning-content protection and abuse monitoring.

## Evidence and limitations

This is a unilateral OpenAI report; the attribution to Moonshot AI is OpenAI's own assessment and some actors' identities remain unknown. The blog omits specific technical details, the scale of losses, and full attacker identities, and lacks independent verification; independently reported vulnerabilities cited were confirmed by OpenAI, but mitigation and investigation are ongoing.

[Source](https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign)
