---
article_id: b9028523d1d692380ffb
source_content_hash: 2615eade9ece55d2325f6d6e9121fa025f196d504af2d0cffc08e00753a56b8c
source_summary_hash: b1df2ba074a292e827535979f882881eb84c541cf30125f447e1e82d88bb1325
generated_at: '2026-11-13T10:50:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The majority of our paper analyzes debate as a concept; the experiments
  above are quite preliminary.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:06+00:00'
  input_hash: 359dd271ac2d57603d00e2eb49ff1a04b3c2873b77c35a991b16418fcfb01ea4
---

# AI Safety via Debate

The article proposes a supervision approach where two agents debate and a human judge decides the winner, aiming to reduce complex disagreements to facts a human can verify. In an MNIST proof of concept, the judge was actually a pretrained classifier; both sides pre-commit to answers and alternately reveal a total of six pixels, improving accuracy from 59.4% under random pixels to 88.9%. The article also introduces a prototype website for humans to participate in image debates.

## Practical use

Provides a conceptual framework for using adversarial argument to filter evidence and extend a limited supervisor's judgment, plus an experimental design that can be simplified for testing.

## Evidence and limitations

The experiments are very preliminary and do not yet test natural-language debate or value alignment with capable AI. The method does not guarantee truthful statements, optimal play, or robustness, and may be affected by judge bias and additional compute costs.

[Source](https://openai.com/index/debate)
