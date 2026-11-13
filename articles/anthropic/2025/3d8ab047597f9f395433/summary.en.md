---
article_id: 3d8ab047597f9f395433
source_content_hash: e483d6add42e0b2a2e003ea3d6358c5cf930b80950c3a5ec843fd9756435eee7
source_summary_hash: 379c881d70b5df5305f0e3b084b411c6e96716b42283a7fea39fe8eb6748983e
generated_at: '2026-11-13T10:46:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A limitation of the research setup is the lack of active defenses on
  the simulated networks
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:18+00:00'
  input_hash: 27a1696b8d4b14d66a81e79b45d13d32ecb9d5b3c28a292406b630a5351bf896
---

# LLMs with cyber toolkits can conduct multistage cyber operations on business-sized computer networks

The article describes the Incalmo toolkit developed by researchers at Anthropic and Carnegie Mellon University, which translates models' high-level attack plans into concrete operations, tested across six LLMs on ten simulated networks. The research reports that with the toolkit, models fully compromised five networks and partially compromised four others, while almost all attempts failed without it; tests covered 25 to 50 hosts and multistage operations. The results suggest tool augmentation may lower the barrier to complex attacks and point to research directions for automated penetration testing.

## Practical use

Helps cyber capability assessments distinguish model-intrinsic capability from tool-supported contributions, and offers reference for designing multistage evaluation scenarios closer to enterprise networks for authorized defensive testing.

## Evidence and limitations

The simulated networks had no active defenses, the attacks relied on known vulnerabilities, and some tools were built specifically for the experimental setup; the results do not indicate the ability to find new vulnerabilities or directly compromise real enterprise networks, and defensive benefits remain to be further validated.

[Source](https://www.anthropic.com/research/cyber-toolkits)
