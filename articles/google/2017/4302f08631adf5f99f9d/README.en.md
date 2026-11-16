# Visual Interaction Networks

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/3831739d12bb480d13c40e81d13ddc031279e32458768ca33d4258bae7a0b1fe.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-06-05

The report introduces the Visual Interaction Network (VIN) for predicting future states of physical systems from raw video frames. It combines a CNN-based visual encoder that turns three input frames into factorized per-object latent state codes, an Interaction Network-based dynamics predictor using IN kernels with temporal offsets {1,2,4} for iterative forward prediction, and a linear state decoder. Experiments on 2D synthetic systems (springs, gravity, billiards, charged billiards, and force-free Drift) with objects rendered over CIFAR-10 backgrounds, 3- and 6-object datasets, 2.5×10⁵ training and 2.5×10⁴ test simulations per dataset, show that with only 6 input frames VIN beats pixel-to-state baselines like Visual RNN and Visual LSTM; position error is about 6% after 50-step rollouts with objects moving nearly a frame width, and about 7.5% at 50 steps; on hidden-object datasets it infers invisible object positions within 4% of a frame width for the first 8 steps and mass from radius; on some datasets it even outperforms state-to-state models given ground-truth states, which the authors attribute to encoder noise making the dynamics predictor more robust to accumulated error.

## Practical use

Offers architecture design details (state codes, coordinate channels, temporal-offset aggregation, auxiliary encoder losses) and training setup for end-to-end object-level physical dynamics prediction from pixels, plus baseline selection, Inverse Normalized Loss metrics, and per-dataset numerical results—useful for research on object-based physical prediction and long-rollout models.

## Evidence and limitations

Results are limited to 2D synthetic simulations with low visual complexity, few objects (3 or 6), and mostly constant or observable mass/radius, with no validation on real videos or physical scenes. Long-rollout visual realism is only qualitatively assessed, and performance depends on synthetic rendering and fixed backgrounds, making this a reference-level research finding.

[Source](https://arxiv.org/pdf/1706.01433)
