# Psychlab: A Psychology Laboratory for Deep Reinforcement Learning Agents

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/bd49ae5103b911af51c22b16dbd5ff7f5844808d583b710489ce7ef67eebe468.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-02-06

This technical report introduces Psychlab, a simulated psychology laboratory embedded in the first-person 3D game world of DeepMind Lab, enabling classic psychophysics paradigms to be run with both humans and deep reinforcement learning agents. Tasks are built via a Lua-based GUI scripting API, with eight exemplar tasks including visual search, change detection, random dot motion discrimination, multiple object tracking, Glass pattern detection, and Landolt C acuity; human subject results reproduced classic effects from the psychology literature, validating the implementation. Using UNREAL agents for visual psychophysics studies, the authors found lower visual acuity than humans at the same 84×84 resolution and faster learning on larger targets (linked to gradient summation under convolutional weight sharing), and introduced a simple foveated visual downsampling model that improved UNREAL performance across all eight DM-Lab laser tag tasks. UNREAL failed on motion discrimination, change detection, and multiple object tracking, suggesting its LSTM has limited ability to integrate information across time.

## Practical use

Useful for learning how to build behavioral experiment platforms within 3D RL environments that allow direct human-agent comparison; the adaptive staircase procedures, psychometric curve methods, and foveated preprocessing ideas can transfer to agent visual capability diagnostics and input representation design.

## Evidence and limitations

Conclusions rest on a single agent (UNREAL) and the version of the DM-Lab/Psychlab codebase used at the time, which differs from the later open-sourced release; human data came from one expert subject (also an author) in a within-subject design. Findings such as UNREAL's reaction time patterns differing from humans on visual search need not generalize to other agent architectures, and the foveal model is only a rough approximation of retinal sampling.

[Source](https://arxiv.org/pdf/1801.08116)
