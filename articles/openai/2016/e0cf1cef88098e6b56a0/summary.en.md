---
article_id: e0cf1cef88098e6b56a0
source_content_hash: 9e70d50bb52208197b38e5a802de33e93c7a33db57a86ed42a7892e5802f8010
source_summary_hash: ef4933572434faa36227141bcd7c2c5c698327353caa1924af32a4c22ea23043
generated_at: '2026-11-13T10:56:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the sequence of states traversed in simulation remains reasonable for
  the real world
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:10+00:00'
  input_hash: 0035921637e8d0af37f7b54b1bde94b5f1e54c33d317137a3b5287c820084873
---

# Transfer from simulation to real world through learning deep inverse dynamics model

The article addresses cases where a simulation-trained policy's state trajectories remain reasonable in the real world, but its specific control actions fail due to differences in friction, contact, mass, or geometry. The method computes the next states the simulated policy is expected to reach, then uses a learned deep inverse dynamics model to select real-world actions that achieve those states, paired with an incremental data collection scheme. According to the official report, its experiments outperformed multiple baselines, including output error control and Gaussian dynamics adaptation.

## Practical use

It offers a reference approach for retaining a simulated policy's state targets while separately adapting real-world control actions, and highlights the data collection step for the inverse dynamics model.

## Evidence and limitations

Applicability depends on the simulated state sequence remaining reasonable in the real world; the summary does not specify robot type, experiment scale, or magnitude of improvement, and model performance is constrained by training data.

[Source](https://openai.com/index/transfer-from-simulation-to-real-world-through-learning-deep-inverse-dynamics-model)
