---
article_id: 2d862b7c42a471ca9193
source_content_hash: bde0318c0c2dde50475974cf340f614310fad49b5d07dc8cfd853d869c1e8e35
source_summary_hash: 4c7bfbfcc538dc1e8681fbf919b336bab4941f819908b6f2bf05ee352ab01060
generated_at: '2026-11-16T15:49:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: SIMA 2 substantially closes the gap with human
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 9d054628fe1394562f0d2149429d52545e58e0ec01b90ac2edf1c1bb4736aa2d
---

# SIMA 2: A Generalist Embodied Agent for Virtual Worlds

SIMA 2 is a Gemini Flash-Lite fine-tuned VLA agent that takes 720p video frames from 3D research environments and commercial games (Valheim, No Man's Sky, Space Engineers, etc.) and outputs structured text actions via simulated keyboard/mouse, supporting dialogue, internal reasoning, multimodal (sketch/diagram) instructions, and zero-shot multilingual commands. Training combines human demonstration data (including Setter-Solver two-person annotation), Gemini-synthesized bridge data, and online RL with verifiable rewards. It roughly doubles SIMA 1's success rate in human and automated evals on training environments, approaching a constrained human baseline; on unseen environments ASKA and MineDojo it exceeds SIMA 1 by over 10%, completing 26 of 50 MineDojo task categories, while untuned Gemini Flash-Lite/Pro baselines achieve only 3.2%/7.0%. Reasoning benchmarks (LiveCodeBench, AIME, GPQA Diamond) drop only ~4-25.5% relatively, and hierarchical pairing with Gemini Pro handles complex diagram tasks; in ASKA and Genie 3, self-improvement via a Gemini task generator and reward model on self-generated experience lets the agent approach and partly exceed human reference trajectory scores.

## Practical use

Useful for understanding how to fine-tune a foundation model into an embodied agent without significantly losing reasoning ability (mixed pretraining data, bridge data, RL design), plus its self-improvement loop (Gemini task generator + reward model) and evaluation suite 2.0 design (persistence detection, sequential tasks, human baselines) as references for embodied agent research and evaluation.

## Evidence and limitations

All results come from Google DeepMind's self-reported virtual environment and game evaluations, with no real physical world testing; self-improvement is only preliminarily verified in specific environments like ASKA and Genie 3. Human-agent comparisons carry caveats (humans mostly failed on timeouts, agents on poor exploration) and cannot be equated directly; SIMA 2 remains limited in long-horizon multi-step reasoning, memory context, and fine motor control; the Gemini Pro combination is a qualitative demonstration, and the report is released as a limited research preview.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds/SIMA_Tech_Report_2025.pdf)
