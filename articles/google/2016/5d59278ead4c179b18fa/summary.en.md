---
article_id: 5d59278ead4c179b18fa
source_content_hash: 82c7c785e2d09e852558367943ee1637b205759ff37da5ef28f1a21d90c861c3
source_summary_hash: a456613646b4fb688237bb11a9d09e5978663246122867e8d8d2941f9b49c42c
generated_at: '2026-11-16T15:51:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Combining these properties, the proposed model, dubbed STRategic At-

  tentive Writer (STRAW) can learn high-level, temporally abstracted macro-

  actions'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: c0fd3475f4fb8a5fa3b90141aba046a3ac75dd39d41bb62e7ac7558fd7f2eda1
---

# Strategic Attentive Writer for Learning Macro-Actions

This technical report proposes STRAW (STrategic Attentive Writer), a deep recurrent neural network architecture that implicitly learns temporally abstracted macro-actions end-to-end through pure environment interaction. The model has two modules — an action plan (an A×T matrix storing future action probabilities) and a commitment plan (deciding when to terminate a macro-action and replan), both updated along the time axis with differentiable attention read/write operations; during commitment periods only a time-shift operator ρ is executed, saving forward computation. To support structured exploration, a STRAWe variant adds a VAE-inspired 128-dimensional Gaussian noise channel between the feature extractor and planning module, with KL encoding cost and replanning penalty regularization terms. RL experiments use A3C across 8 ATARI games, 2D maze navigation, and Penn Treebank character prediction: STRAW(e) achieves the highest score on 6 of 8 games, and on Frostbite STRAWe scores 8108, over 6x the LSTM baseline's 1281. On text, learned macro-actions naturally correspond to frequent 4-grams (e.g., 'the', 'ing'); maze experiments show replanning concentrates at junctions and corners, and with curriculum learning STRAWe stays near Dijkstra-optimal as goals get farther while LSTM degrades. Ablations show learned commitment and replanning beats per-step replanning or random fixed-length commitments.

## Practical use

Useful for researchers in hierarchical RL and temporal abstraction: the report fully specifies the math, update algorithms (Algorithm 1, Eq. 2), training loss with regularization terms, and A3C training details (hyperparameter ranges, gradient clipping), enabling reproduction or improvement of automatic macro-action discovery. The ablations provide experimental grounding for design choices like action patch size, noise channel dimension, and the replanning mechanism.

## Evidence and limitations

As a NIPS 2016 paper (arXiv:1606.04695v1), experiments cover only 8 ATARI games, 11x11 and 15x15 random mazes, and Penn Treebank character prediction, with discrete action spaces; continuous control or larger environments are untested. ATARI results are mean scores of the top 5 agents per architecture after 500 training epochs, with 200 random hyperparameter runs per method taking the best, introducing selection bias. STRAW underperforms the LSTM on the reactive game Breakout, and the model assumes a single observation suffices to generate an entire action sequence, suiting observation-rich settings.

[Source](https://arxiv.org/pdf/1606.04695)
