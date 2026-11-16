# Robust Imitation of Diverse Behaviors

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/ab19b17787b553a3ef7f23c0b2eb5ecbbd8b218b719ac747c9c4429db3d6484a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-07-14

The report proposes an imitation learning method combining a VAE with GAIL: a bidirectional LSTM encoder maps demonstration trajectories to latent embeddings (with an MLP action decoder and a WaveNet-like autoregressive state decoder), learning semantic policy embeddings; GAIL's discriminator is then conditioned on these embeddings and integrated over the variational posterior, yielding diverse and robust policies. Experiments in MuJoCo include a 9-DoF Jaco arm reaching task (1500 training trajectories), a 9-DoF 2D bipedal walker (1200 trajectories with target speeds of -1, 0, 1, and 3 m/s), and a 62-DoF humanoid (250 trajectories from 6 motion styles). Results show the latent space supports smooth interpolation with corresponding behavior interpolation; adversarial fine-tuning markedly improves controller stability and speed-matching accuracy, and greatly reduces the humanoid's fall rate; pure BC policies are fragile, while GAIL alone lacks behavioral diversity and suffers mode collapse.

## Practical use

Readers learn how to obtain robust and diverse neural policies from few demonstrations, including conditional discriminator objective design, a structure using VAE policy means to speed up adversarial training, and proxy metrics such as velocity error and fall rate to quantify adversarial training gains—directly useful for imitation learning and motor control research.

## Evidence and limitations

All experiments are in MuJoCo simulation (including the simulated Jaco arm) with no real-robot validation; the humanoid's behavior-switching experiments 'are not always successful' and are only empirical. Adversarial training quality relies on proxy metrics like velocity error and fall rate without a general quantitative evaluation, and generalization is mainly shown via supplementary videos.

[Source](https://arxiv.org/pdf/1707.02747)
