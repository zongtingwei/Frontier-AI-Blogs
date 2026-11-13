---
article_id: c10a409137ce97239891
source_content_hash: 5274dabca893771a481f6142203f51c329a4581b3f8b19badccb7033c4a36d81
source_summary_hash: ede77e38b7878f3598872cb5b9a3cf6c3112af4e97b340dbf3fa507eff59a804
generated_at: '2026-11-13T15:53:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This work only focused on action adaptation. In the future
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 007507eb2726b824776ca5e22e366bac5565f33421b15bd2fbac06489dd95623
---

# Transferring Simulated Actions to Real Robots with Deep Inverse Dynamics Models

The report proposes adapting simulation policies with a deep inverse dynamics model: the source policy and simulator first compute the desired next observation, then a model with two hidden layers of 256 units each uses that observation and recent observation–action history to generate a target-environment action, alternating execution of the current adapted policy, trajectory collection with exploratory perturbations, and supervised updates to better match actual execution states. Simulation-to-simulation experiments on Reacher, Hopper, Half-Cheetah, and Humanoid test gravity changes and actuator noise; the report finds advantages over output-error control and Gaussian dynamics adaptation in contact-rich environments, with history usually reducing the samples needed to reach 75% of expert performance, although some high-noise Humanoid settings are marked only N/A without sample counts for reaching that threshold. Real-robot experiments cover only back-and-forth motion of a Fetch arm pulled by an elastic cord, with mean normalized trajectory distance over 10 trials of 3.72% for the method versus 4.49% for a PD controller; these results support action adaptation under specific dynamics differences, assuming source trajectories remain reasonable in the target environment, both domains have the same controlled degrees of freedom, and observations can be matched, while cross-domain adaptation of visual and depth observations remains untested.

## Practical use

The work provides an action-level adaptation approach for reusing simulation policies and shows how execution-distribution data collection and history inputs can capture dynamics differences. Its separate evaluation of simulation rewards and physical trajectory errors offers a useful experimental design reference.

## Evidence and limitations

Most experiments concern simulation-to-simulation transfer, with physical evidence limited to one type of disturbed Fetch arm-swinging task; sample-efficiency comparisons use the report's contemporary learning-from-scratch baselines and do not constitute a comprehensive comparison of computational costs. The reasons for N/A entries are unspecified, so they cannot be interpreted as failure to converge or reach the performance threshold.

[Source](https://arxiv.org/pdf/1610.03518)
