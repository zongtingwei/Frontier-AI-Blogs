# Gemini Robotics: Bringing AI into the Physical World

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f2c1ab4e73a76013b9ebf5a4ff90bb3d291eee0730304d3ebf4531256a204b78.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-03-25

Google DeepMind's technical report describes a robot model family built on Gemini 2.0. Gemini Robotics-ER is a VLM with enhanced embodied reasoning, supporting 2D/3D object detection, open-vocabulary pointing, trajectory and grasp prediction, and multi-view correspondence; it scores 48.3 on the self-built ERQA benchmark (400 multiple-choice questions, 54.8 with chain-of-thought) and sets a record of 48.3 AP@15 on SUN-RGBD 3D detection, and can zero-shot or in-context control ALOHA 2 dual-arm robots (65% average real-robot success with ICL). Gemini Robotics is an end-to-end VLA model with a cloud backbone (distilled from Gemini Robotics-ER, under 160ms latency) plus an onboard action decoder, ~250ms end-to-end latency and 50Hz effective control; trained on thousands of hours of ALOHA 2 teleoperation data collected over 12 months plus multimodal data, it exceeds 80% success on half of 20 out-of-the-box tasks and beats re-implemented π0 and multi-task diffusion policy baselines on vision, instruction, and action generalization. After specialization via fine-tuning it performs long-horizon dexterous tasks like folding paper foxes and packing lunch boxes (100% success, over 2 minutes), learns new short tasks from ~100 demonstrations, and adapts to new embodiments including dual-arm Franka and the Apptronik Apollo humanoid; the report also covers semantic action safety, releasing the ASIMOV safety dataset and using a constitutional-style approach for safety post-training.

## Practical use

Shows the full pipeline from frontier VLM multimodal reasoning to low-level robot control: architecture (cloud backbone plus local action decoder), data recipe, zero/few-shot control methods, generalization evaluation across three axes over 85 tasks, and a safety evaluation framework. The ERQA benchmark and ASIMOV dataset are reusable for embodied reasoning and robot safety research.

## Evidence and limitations

All results are Google DeepMind self-reported, mainly on ALOHA 2 with limited Franka and Apollo platforms, focused on tabletop short-horizon manipulation; the report acknowledges weaknesses in long-video spatial grounding, precise numeric prediction (point/box accuracy), and combining multi-step reasoning with dexterous execution, and embodiment adaptation remains preliminary. Success rates rest on limited trials (mostly 10-20), with no long-term deployment or real home/industrial validation.

[Source](https://arxiv.org/pdf/2503.20020)
