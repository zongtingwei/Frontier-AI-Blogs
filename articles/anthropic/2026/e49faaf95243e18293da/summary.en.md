---
article_id: e49faaf95243e18293da
source_content_hash: ebd6b9de695424b5b7b6ea633c736866b6bb002ccac132cd2575075f3b6b51c7
source_summary_hash: 59ed01194ce78890d48a90666c898449d639c329b02f95657c78f413212827b0
generated_at: '2026-12-13T12:40:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: keep working on this until I tell you to stop
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:31+00:00'
  input_hash: d72292a8c25a9903e78b0671feb34bb9eceefa64a6856ae7c6f0e2259ed15866
---

# Yes, Claude can do Nine Loops

Physics blogger Matt von Hippel had challenged AI to solve a frontier scattering-amplitudes problem—computing the N=4 super Yang-Mills amplitude to nine loops—using only academically realistic computing resources. Anthropic physicists Liam Fitzpatrick and Siddharth Mishra-Sharma used Claude Science (Fable 5.1) with the simple instruction "keep working on this until I tell you to stop" to complete the six-particle nine-loop planar N=4 SYM amplitude in one run; the bootstrap computation cost about $100 (equivalent to 96 CPU cores running for a week), with total cost of roughly $1,000–2,000, and Claude derived the result via both bootstrap and form-factor routes. Lance Dixon at SLAC independently verified the result, and afterward Song He's group at the Chinese Academy of Sciences also completed most of the nine-loop results with GPT-6 assistance.

## Practical use

It demonstrates that Claude Science can reliably execute fragile, long-chain physics computations unsupervised with only a simple prompt, suggesting bottlenecks experts consider infeasible may just reflect insufficient computing resources and software engineering practice; it also provides concrete case data and costs for gauging AI's current level in theoretical physics.

## Evidence and limitations

The result was verified by Lance Dixon, but the work concerns a toy-model theory, not real-world amplitudes; the authors note Claude used known, human-developed methods rather than new physics ideas, so no inference can be drawn about AI generating new physical principles. The blog was commissioned and paid for by Anthropic, and Dixon received Claude usage credits; month references in the text (e.g., GPT-6, Fable 5.1) reflect the original article's timing.

[Source](https://www.anthropic.com/research/yes-claude-can-do-nine-loops)
