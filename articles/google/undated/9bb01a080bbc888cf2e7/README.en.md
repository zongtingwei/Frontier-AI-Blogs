# Gemini Robotics 1.5 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/b41a2f732f4755c7564b973bcc6ff8aebf3bb9a9f163328437e89533d372b2f4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 September 2025

The Gemini Robotics 1.5 tech report introduces GR 1.5, a multi-embodiment Vision-Language-Action model with a new architecture and Motion Transfer (MT) mechanism that can control ALOHA, Bi-arm Franka, and the Apollo humanoid without robot-specific post-training, including zero-shot cross-embodiment skill transfer. GR-ER 1.5 is an embodied-reasoning VLM achieving then-best scores on 15 academic benchmarks while retaining general capabilities. Key innovations include Thinking VLA, which interleaves natural-language thinking traces between actions and markedly improves multi-step task progress scores (e.g., ALOHA multi-step 0.55 vs 0.26); combined as an agent system (GR-ER 1.5 as orchestrator, GR 1.5 as action model), progress scores on 8 long-horizon tasks often approach 80%, well above Thinking VLA alone (max 44%) or a baseline orchestrated by Gemini 2.5 Flash. Over 90% of evaluation episodes used MuJoCo simulation, with simulation and real-robot evaluations showing rank consistency.

## Practical use

Useful reference for training methods for multi-embodiment robot foundation models (Motion Transfer), the effect of thinking on multi-step tasks, embodied-reasoning benchmark design (complex pointing, success detection, progress understanding), and safety evaluation (ASIMOV-2.0, automated red-teaming) with quantified results, for VLA research and evaluation design.

## Evidence and limitations

All results are the authors' own evaluations on their three robot platforms; Bi-arm Franka received extra post-training for long-horizon tasks, and the GRoD baseline comparison is not fully matched (different data volume and release timing). MT weakens when embodiment gaps are large, the report states GR 1.5's dexterity is on par with the previous generation, evaluation relies heavily on simulation with real-robot testing still required, and safety mechanisms are assessment results, not proven deployment safety.

[Source](https://storage.googleapis.com/deepmind-media/gemini-robotics/Gemini-Robotics-1-5-Tech-Report.pdf)
