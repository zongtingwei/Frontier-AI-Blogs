---
article_id: 7ca0509c4d193e0b1fef
source_content_hash: 129e180e0236a334c048e9aaad7ff4512bcbdd3953cd54d9e7bc6e2687b88508
source_summary_hash: f5d352763587df775987f243d8570c0a7c33fe3b8a4238473dd97c5e0123227b
generated_at: '2026-11-16T15:50:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Psychlab is a simulated psychology laboratory inside the first-person
  3D game world of DeepMind Lab
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: f64cd05c7f23d61cdcba4f23515461dc70ba33f207906591a4f1758b06e523b8
---

# Psychlab: A Psychology Laboratory for Deep Reinforcement Learning Agents

This technical report introduces Psychlab, a simulated psychology laboratory embedded in the first-person 3D game world of DeepMind Lab, enabling classic psychophysics paradigms to be run with both humans and deep reinforcement learning agents. Tasks are built via a Lua-based GUI scripting API, with eight exemplar tasks including visual search, change detection, random dot motion discrimination, multiple object tracking, Glass pattern detection, and Landolt C acuity; human subject results reproduced classic effects from the psychology literature, validating the implementation. Using UNREAL agents for visual psychophysics studies, the authors found lower visual acuity than humans at the same 84×84 resolution and faster learning on larger targets (linked to gradient summation under convolutional weight sharing), and introduced a simple foveated visual downsampling model that improved UNREAL performance across all eight DM-Lab laser tag tasks. UNREAL failed on motion discrimination, change detection, and multiple object tracking, suggesting its LSTM has limited ability to integrate information across time.

## Practical use

Useful for learning how to build behavioral experiment platforms within 3D RL environments that allow direct human-agent comparison; the adaptive staircase procedures, psychometric curve methods, and foveated preprocessing ideas can transfer to agent visual capability diagnostics and input representation design.

## Evidence and limitations

Conclusions rest on a single agent (UNREAL) and the version of the DM-Lab/Psychlab codebase used at the time, which differs from the later open-sourced release; human data came from one expert subject (also an author) in a within-subject design. Findings such as UNREAL's reaction time patterns differing from humans on visual search need not generalize to other agent architectures, and the foveal model is only a rough approximation of retinal sampling.

[Source](https://arxiv.org/pdf/1801.08116)
