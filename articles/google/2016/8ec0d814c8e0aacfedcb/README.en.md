# DeepMind Lab: A 3D Reinforcement Learning Research Platform Built on the Quake III Engine (Technical Report)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/07a1d3c827f2b173f422ba33115a2c8be6ff558baa751d5aeaa77fb667bdd1cd.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2016-12-14

DeepMind Lab is a first-person 3D game platform built on the ioquake3 version of id Software's Quake III Arena engine, designed for research on general AI and machine learning systems. It exposes a reinforcement learning API that each step returns reward, RGB/RGBD pixel observations and optional velocity information; the action space covers 3D movement, two-axis view control and laser-tag firing, with lockstep interaction advancing at a user-specified frame rate. Built-in example levels include static-map fruit collection, static and randomized-goal maze navigation, procedurally generated time-limited (three-minute) mazes regenerated each episode, and laser-tag levels against built-in AI bots—some with randomized bot color textures to prevent reliance on color detection. The platform runs on Linux, offers a C API, Python bindings, a Lua level API and text-file map definitions. Benchmarks on a 6-core Intel Xeon 3.50GHz CPU and NVIDIA Quadro K600 GPU show 996.6 fps for nav_maze_static_01 at 84x84 and 950.0 fps at 320x240 with GPU rendering; earlier versions were reportedly used for asynchronous RL methods, unsupervised auxiliary tasks, and navigation research.

## Practical use

Explains the platform's architecture, observation/action interfaces, built-in task types and performance benchmarks, helping readers judge its fit for agent navigation, exploration and visual RL research, and how to build custom tasks via the Lua and text level APIs.

## Evidence and limitations

The report dates from December 2016 and reflects the platform's state at that time. Benchmarks used only random-action agents on two typical levels on specific hardware, varying with resolution and level; ML findings are cited from other papers with no new training results here, and the platform supports Linux only.

[Source](https://arxiv.org/pdf/1612.03801)
