# DeepMind and Google Play Collaboration: Improving Personalised App Recommendations

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-11-18

The blog describes DeepMind's collaboration with Google Play to improve its recommendation system: the architecture includes a candidate generator (a deep retrieval model), a reranker (user preference model), and a multi-objective optimisation model. Technical details include replacing LSTM and then a Transformer with an efficient additive attention model to cut computational cost, using importance weighting to correct impression bias in the candidate generator, moving the reranker from pointwise to pairwise learning, and solving the multi-objective optimisation online per request with relative constraints.

## Practical use

Demonstrates concrete engineering practice for recommendation systems under real product constraints: how to trade off accuracy, serving latency, and training cost, and how to handle impression bias and relative ranking—directly useful for engineering teams building large-scale recommenders.

## Evidence and limitations

The blog provides no quantitative improvement figures or evaluation metrics; effects are described qualitatively by the team. It describes the Google Play system as it was then, a corporate self-reported account that cannot be independently verified for the present.

[Source](https://deepmind.google/blog/advanced-machine-learning-helps-play-store-users-discover-personalised-apps)
