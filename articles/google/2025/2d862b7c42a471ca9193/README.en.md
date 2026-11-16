# SIMA 2: A Generalist Embodied Agent for Virtual Worlds

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f4da71f6a7c84852dec61b798c6c837ba6a9e0b56ce9b6fd3b3cbc86f33adda4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-12-05

SIMA 2 is a Gemini Flash-Lite fine-tuned VLA agent that takes 720p video frames from 3D research environments and commercial games (Valheim, No Man's Sky, Space Engineers, etc.) and outputs structured text actions via simulated keyboard/mouse, supporting dialogue, internal reasoning, multimodal (sketch/diagram) instructions, and zero-shot multilingual commands. Training combines human demonstration data (including Setter-Solver two-person annotation), Gemini-synthesized bridge data, and online RL with verifiable rewards. It roughly doubles SIMA 1's success rate in human and automated evals on training environments, approaching a constrained human baseline; on unseen environments ASKA and MineDojo it exceeds SIMA 1 by over 10%, completing 26 of 50 MineDojo task categories, while untuned Gemini Flash-Lite/Pro baselines achieve only 3.2%/7.0%. Reasoning benchmarks (LiveCodeBench, AIME, GPQA Diamond) drop only ~4-25.5% relatively, and hierarchical pairing with Gemini Pro handles complex diagram tasks; in ASKA and Genie 3, self-improvement via a Gemini task generator and reward model on self-generated experience lets the agent approach and partly exceed human reference trajectory scores.

## Practical use

Useful for understanding how to fine-tune a foundation model into an embodied agent without significantly losing reasoning ability (mixed pretraining data, bridge data, RL design), plus its self-improvement loop (Gemini task generator + reward model) and evaluation suite 2.0 design (persistence detection, sequential tasks, human baselines) as references for embodied agent research and evaluation.

## Evidence and limitations

All results come from Google DeepMind's self-reported virtual environment and game evaluations, with no real physical world testing; self-improvement is only preliminarily verified in specific environments like ASKA and Genie 3. Human-agent comparisons carry caveats (humans mostly failed on timeouts, agents on poor exploration) and cannot be equated directly; SIMA 2 remains limited in long-horizon multi-step reasoning, memory context, and fine motor control; the Gemini Pro combination is a qualitative demonstration, and the report is released as a limited research preview.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds/SIMA_Tech_Report_2025.pdf)
