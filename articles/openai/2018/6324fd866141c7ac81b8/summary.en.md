---
article_id: 6324fd866141c7ac81b8
source_content_hash: af825950b08924ddda828c3bc09e629df48d73976fbd864e6bef84ba8ce68ed8
source_summary_hash: 5f0f79ceec3775f74ccb9fa4b03b8a055e9b2baab7d06e92ea67286a00d20624
generated_at: '2026-11-13T15:53:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: policies are able to adapt to significant calibration error.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 967663f04ee2afd382ad9abcab3e61015c802c8e5b7d12cc3518da181c9d3a99
---

# Transferring Robotic Control from Simulation to a Physical Arm through Dynamics Randomization

The report studies disk pushing with a seven-degree-of-freedom Fetch arm, randomizing 95 MuJoCo parameters including link masses, joint damping, disk friction, controller gains, action intervals, and observation noise while training with sparse binary rewards, hindsight experience replay, and recurrent deterministic policy gradients; an LSTM implicitly infers dynamics from state and action histories, only the training-time value network receives true simulation parameters, and the policy receives no physical-robot training before deployment. LSTM success rates are 0.91±0.03 in simulation and 0.89±0.06 on the physical robot across 28 physical trials, whereas a feedforward policy trained without randomization fails all 10 physical trials; fixing action intervals or removing observation noise reduces physical success to 0.29±0.11 and 0.25±0.12, respectively, indicating the role of delay and sensor-error modeling in this task. With altered contact conditions beneath the disk, LSTM success is 0.91±0.04, but validation covers only a limited range of pushing tasks, disk positions come from motion capture, and simulation and physical evaluation episodes last 100 and 200 steps respectively, so these results do not establish general visual manipulation capabilities.

## Practical use

The work provides a reference for sim-to-real experiments that compare recurrent and feedforward policies and separately ablate control delays, observation noise, and physical-parameter randomization. It also illustrates reporting simulation performance separately from limited physical trials.

## Evidence and limitations

Physical sample sizes are small and trial counts differ across models, with success defined as the disk ending within 7 centimeters of the target; training uses approximately 100 million samples and is therefore not low-data training. Transfer to broader tasks, visual inputs, or arbitrary unseen dynamics remains unverified.

[Source](https://arxiv.org/pdf/1710.06537)
