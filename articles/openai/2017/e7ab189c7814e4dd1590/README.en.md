# Temporal Segment Models: Learning Trajectory Distributions for Prediction and Control

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/7375e05a7e9194549dfaccd42cdcb116a60d1733fbcbb414eb8c349cdae3825f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-07-13

The report learns temporal-segment dynamics with a conditional variational autoencoder that predicts a distribution over a full segment of future states from past states, past actions, and planned future actions, using an autoregressive decoder built from dilated causal convolutions; a separately learned action-segment prior lets trajectory optimization search in latent space, reducing abnormal actions that exploit model errors. Experiments are limited to a simulated 2D two-joint arm in basic reaching, obstacle-collision, and object-pushing settings, trained on 500 trajectories for the basic environment and 5000 for each of the other two, with 10-step segments and an eight-dimensional latent space; prediction is evaluated on 1000 held-out trajectories and open-loop control on 100 random targets per task, with segment models outperforming single-step and LSTM baselines in complex collision settings and the action prior yielding the best execution returns and prediction–execution agreement. Offline policy optimization eventually matched model-free policy-gradient performance while requiring fewer model samples and also outperformed baselines under observation noise and five-step action delays, but these results come from simulations covered by previously collected exploration data, with neither image inputs nor real robots tested and likelihood evaluation relying on a Gaussian-fitting approximation.

## Practical use

The work provides a reference for evaluating dynamics models through long-horizon predictions, environment execution returns, and the gap between predicted and executed outcomes. It also tests whether action priors reduce an optimizer’s exploitation of model errors.

## Evidence and limitations

The experiments depend on smooth random torques providing sufficient exploration coverage in simple environments, leaving data collection in complex environments to future work. Test likelihoods are computed by fitting Gaussians to model samples, baseline fixed variances are fitted on the test set, and policy-optimization sampling comparisons require distinguishing model samples, environment samples, and previously collected training trajectories.

[Source](https://arxiv.org/pdf/1703.04070)
