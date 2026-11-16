# Strategic Attentive Writer for Learning Macro-Actions

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/7a4d94d5b8c182f1303cce1c8897b495b4a6161fa3f17f1317156f2ebbf3d565.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2016-06-15

This technical report proposes STRAW (STrategic Attentive Writer), a deep recurrent neural network architecture that implicitly learns temporally abstracted macro-actions end-to-end through pure environment interaction. The model has two modules — an action plan (an A×T matrix storing future action probabilities) and a commitment plan (deciding when to terminate a macro-action and replan), both updated along the time axis with differentiable attention read/write operations; during commitment periods only a time-shift operator ρ is executed, saving forward computation. To support structured exploration, a STRAWe variant adds a VAE-inspired 128-dimensional Gaussian noise channel between the feature extractor and planning module, with KL encoding cost and replanning penalty regularization terms. RL experiments use A3C across 8 ATARI games, 2D maze navigation, and Penn Treebank character prediction: STRAW(e) achieves the highest score on 6 of 8 games, and on Frostbite STRAWe scores 8108, over 6x the LSTM baseline's 1281. On text, learned macro-actions naturally correspond to frequent 4-grams (e.g., 'the', 'ing'); maze experiments show replanning concentrates at junctions and corners, and with curriculum learning STRAWe stays near Dijkstra-optimal as goals get farther while LSTM degrades. Ablations show learned commitment and replanning beats per-step replanning or random fixed-length commitments.

## Practical use

Useful for researchers in hierarchical RL and temporal abstraction: the report fully specifies the math, update algorithms (Algorithm 1, Eq. 2), training loss with regularization terms, and A3C training details (hyperparameter ranges, gradient clipping), enabling reproduction or improvement of automatic macro-action discovery. The ablations provide experimental grounding for design choices like action patch size, noise channel dimension, and the replanning mechanism.

## Evidence and limitations

As a NIPS 2016 paper (arXiv:1606.04695v1), experiments cover only 8 ATARI games, 11x11 and 15x15 random mazes, and Penn Treebank character prediction, with discrete action spaces; continuous control or larger environments are untested. ATARI results are mean scores of the top 5 agents per architecture after 500 training epochs, with 200 random hyperparameter runs per method taking the best, introducing selection bias. STRAW underperforms the LSTM on the reactive game Breakout, and the model assumes a single observation suffices to generate an entire action sequence, suiting observation-rich settings.

[Source](https://arxiv.org/pdf/1606.04695)
