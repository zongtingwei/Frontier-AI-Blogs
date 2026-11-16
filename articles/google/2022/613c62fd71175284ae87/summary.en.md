---
article_id: 613c62fd71175284ae87
source_content_hash: d8cb68ca33437990071586521865b3fd6e1ce24d03568675f93f81e2a75d4a52
source_summary_hash: dbdd4cfd866109123ff3f20e068b370f35484e931c959ed894cf564a80662d26
generated_at: '2026-11-16T11:11:54+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: can both keep the plasma steady and be used to accurately sculpt it
  into different shapes
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:54+00:00'
  input_hash: b1de9a130914f3d2619bc28d6831cceb0d837a08649304e840a01847b357e47c
---

# Deep Reinforcement Learning for Tokamak Plasma Control

DeepMind and EPFL's Swiss Plasma Center trained deep reinforcement-learning controllers in simulation and validated them on the TCV tokamak in Lausanne. A single neural network controlled all 19 magnetic coils, keeping plasma stable and shaping it into configurations including snowflake, an ITER-like shape, and a two-plasma droplet achieved for the first time on TCV; changing the requested goal allowed the algorithm to find controllers autonomously. An update adds that the open-source TORAX simulator, released in 2024 and written in JAX, models temperature, density, and electric-current changes in the plasma core to expand controller-training capabilities.

## Practical use

The work demonstrates a training and hardware-validation path for complex physical control when experiments are scarce and simulation is costly, alongside a single-controller design for multiple coils and target shapes and a subsequent simulation tool.

## Evidence and limitations

These are magnetic plasma-control experiments on TCV, not a demonstration of fusion power generation or commercial energy production. Slow simulators and day-to-day hardware variation remained constraints, while broader industrial and scientific applications are predictions.

[Source](https://deepmind.google/blog/accelerating-fusion-science-through-learned-plasma-control)
