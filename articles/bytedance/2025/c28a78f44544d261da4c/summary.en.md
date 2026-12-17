---
article_id: c28a78f44544d261da4c
source_content_hash: b790a50cb842e69cd401e7f1f4d69acf8250b1117a8279f3fb9cd9c412d8b38f
source_summary_hash: 62eda6a22ec7fb5208e0476adfd53d8dc5801c6d49608b1e93540f8f8d348a68
generated_at: '2026-12-17T05:37:26+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The raw task execution videos, collected from the environments described
  above, serve as the sole source
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:26+00:00'
  input_hash: 8905296514f832c0172eefb127d6e8b1c7213188545d298a516a4a49c78a0d34
---

# VideoWorld: An Experimental Model Learning Reasoning and Planning from Video Alone

VideoWorld was jointly proposed by the Doubao team, Beijing Jiaotong University, and the University of Science and Technology of China. Raw task videos are its only knowledge source: VQ-VAE and an autoregressive Transformer learn next-frame prediction, while a latent dynamics model compresses changes across frames into compact codes. The blog reports that a 300M-parameter model reached professional 5-dan level in 9×9 Go without reinforcement-learning search or rewards and generalized across tasks and environments in simulated robotics; its code and models were open-sourced at the time.

## Practical use

It offers a research example of video learning without action annotations, compact dynamics representation, and long-horizon planning. Its Go and CALVIN latent-code visualizations and intervention experiments also support analysis of learned temporal dependencies.

## Evidence and limitations

The main evidence comes from Go and simulated robotic manipulation, while high-quality real-world video generation and generalization across environments remain challenges. Latent-code clustering and interventions support the team's causal interpretation but do not prove general understanding of real-world causality.

[Source](https://seed.bytedance.com/en/blog/seed-research-latest-breakthrough-in-video-generation-learning-to-understand-the-world-through-vision-alone-now-open-source)
