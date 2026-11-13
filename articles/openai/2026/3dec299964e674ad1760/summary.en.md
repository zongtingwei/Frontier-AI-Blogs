---
article_id: 3dec299964e674ad1760
source_content_hash: f793990cb28bb9f37d905315163e25043b12021c08e798ece58eff963309e86e
source_summary_hash: 7cc38611b3c1fcc7a29fe04a94af648a6599bdd99df49fc16a1f23e1d14fd665
generated_at: '2026-11-13T10:48:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It also requires designing the system so that the impact of manipulation
  is constrained
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: f21499c4a79e7bb6604d29f85b3afa0b96d8c2fe3782a503ddecab79c12f2dcf
---

# Designing AI agents to resist prompt injection

The article frames real-world prompt injection as social-engineering-like manipulation: attackers use external content to induce agents into actions the user did not request, so defenses must both detect attacks and constrain the impact of successful ones. OpenAI describes combining safety training, source and dangerous-action analysis, and a Safe Url mechanism that confirms or blocks potential exfiltration of sensitive information. It also explains the roles of sandboxing and communication checks and recommends designing agent systems with permissions like those of a human in an equivalent role.

## Practical use

Gives architecture guidance for browsing, email, and tool-calling agents: map connections between untrusted inputs and dangerous operations, and place independent controls at information-exfiltration and high-impact actions.

## Evidence and limitations

The article gives no overall defense success rate; the 50% success rate in the email case corresponds to a specific historical attack and prompt and does not represent general risk. The authors also do not claim input filtering or Safe Url fully eliminates prompt injection.

[Source](https://openai.com/index/designing-agents-to-resist-prompt-injection)
