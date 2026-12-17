# VideoWorld: An Experimental Model Learning Reasoning and Planning from Video Alone

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-10

VideoWorld was jointly proposed by the Doubao team, Beijing Jiaotong University, and the University of Science and Technology of China. Raw task videos are its only knowledge source: VQ-VAE and an autoregressive Transformer learn next-frame prediction, while a latent dynamics model compresses changes across frames into compact codes. The blog reports that a 300M-parameter model reached professional 5-dan level in 9×9 Go without reinforcement-learning search or rewards and generalized across tasks and environments in simulated robotics; its code and models were open-sourced at the time.

## Practical use

It offers a research example of video learning without action annotations, compact dynamics representation, and long-horizon planning. Its Go and CALVIN latent-code visualizations and intervention experiments also support analysis of learned temporal dependencies.

## Evidence and limitations

The main evidence comes from Go and simulated robotic manipulation, while high-quality real-world video generation and generalization across environments remain challenges. Latent-code clustering and interventions support the team's causal interpretation but do not prove general understanding of real-world causality.

[Source](https://seed.bytedance.com/en/blog/seed-research-latest-breakthrough-in-video-generation-learning-to-understand-the-world-through-vision-alone-now-open-source)
