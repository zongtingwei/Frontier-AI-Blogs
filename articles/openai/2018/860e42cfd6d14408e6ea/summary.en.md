---
article_id: 860e42cfd6d14408e6ea
source_content_hash: 378c526fbbf0cbbf56afeda2c4dbc360a5db05a551b255a4f28610e9557a3b3f
source_summary_hash: c86d4e6ec106e9c9e5665130261a7602d3108dd38cb577b1a5022c99d2daaf2a
generated_at: '2026-11-13T15:53:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The judge is treated as fixed when computing optimal play by the agents.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 2516880d08e6036ccbdcb3856b099b0799427c470baac2f11400f7fe1f7154a0
---

# AI Safety via Debate: A Theoretical Framework and Preliminary MNIST Experiments

The report proposes supervising complex tasks through zero-sum debate: two agents state answers and alternate arguments, a human judge chooses the side providing more truthful and useful information, and proposed self-play training aims to make exposing errors more advantageous than maintaining lies; theoretically, agents with unlimited computation can address PSPACE problems under optimal play with a polynomial-time judge, but this does not establish practical model capabilities or reliable human oversight. Preliminary experiments use a fixed, pretrained sparse-image classifier as judge, let both debaters see the full MNIST image and alternately reveal nonzero pixels, and select actions with Monte Carlo tree search; with labels committed in advance, the honest side's mean win rates are 88.9% with 6 revealed pixels and 85.2% with 4, compared with judge classification accuracies of 59.4% and 48.2% on random-pixel inputs, and removing label commitment lowers win rates. The report discusses judge bias, comprehension limits, training instability, and safety vulnerabilities, proposing unvalidated directions such as rewarding justified uncertainty and improving judging mechanisms; natural-language debate remains a proposal, human cat-versus-dog image debates were only informal playtests, and the evidence does not establish that debate solves alignment.

## Practical use

The work offers an experimental framework for studying how weaker supervisors might assess stronger models through competing evidence. Its controls for label commitment, information visibility, and move order are useful references, alongside separate evaluation of judge correctness and debater persuasiveness.

## Evidence and limitations

The MNIST debaters have full access to the fixed judge through search on the test set, modeling an idealized setting without debater generalization error rather than demonstrating natural-language self-play training. Human value judgments, honesty at approximate equilibria, and training safety remain unvalidated, and the method does not independently solve distribution shift or adversarial robustness.

[Source](https://arxiv.org/pdf/1805.00899)
