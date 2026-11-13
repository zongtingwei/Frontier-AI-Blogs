---
article_id: 90249c2a3882c6d31b88
source_content_hash: 06f3886ab9a01fd2a46bdb43bfffd490ea404655950fa2fb7ccc129fbdedd441
source_summary_hash: 6daac7850fe5383727b374a631f9ab173872a53364e5dc65a66a8e9776caadcc
generated_at: '2026-11-13T10:47:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: they manipulated model interactions so that protected reasoning could
  be reproduced in forms visible to the requester
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: c9db7cab5ec81dc62bda3001e0094277c3bcdeb6ac5e47dd98072550ff272a2f
---

# Disrupting a coordinated model-distillation campaign

OpenAI reported detecting and disrupting a campaign that manipulated model interactions to extract protected internal reasoning, noting there was no cryptographic breaking, database intrusion, or direct access to stored user conversations. From July 24-25 it observed 16,000 relevant requests from over 4,000 users, then identified and blocked related activity involving more than 15,000 users. Responses included account actions, fixing reasoning-replay paths, stronger output detection, and partner collaboration; OpenAI attributed the core cluster to individuals associated with Moonshot AI.

## Practical use

Outlines security governance priorities for model providers: protecting internal reasoning, guarding against cross-session replay, detecting anomalous accounts, and coordinating on third-party deployments.

## Evidence and limitations

The scale and attribution rest on OpenAI's investigation statements; full forensic materials are not published. OpenAI itself could not confirm all activity came from a single actor, and investigation and defenses are ongoing.

[Source](https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign)
