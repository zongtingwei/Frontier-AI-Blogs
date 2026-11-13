---
article_id: 81859ed20fbb79d50eec
source_content_hash: b6cac80b9ce419b1aa959cfa2c32985861dbb576f4d76065f8b9a814187d1045
source_summary_hash: 16c1441fd99188994fab301ed49f023473baa152023d7249f22c096329e3fbd8
generated_at: '2026-11-13T15:53:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'The idea behind Hindsight Experience Replay (HER) is very simple:'
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: cce552ff81b7122845e8767199e30de782a78c172ad08f22979ddc16f292efb5
---

# Hindsight Experience Replay: Learning Sparse-Reward Tasks by Relabeling Goals

The report introduces Hindsight Experience Replay (HER), which retains experience with original goals while relabeling trajectories with goals corresponding to actually reached states and recomputing rewards for off-policy learning, allowing unsuccessful attempts at the original goal to provide training signals; it combines goal-conditioned policies and value functions and requires that achieved goals be recoverable from states and that changing goals leave environment dynamics unchanged. In bit-flipping experiments, standard DQN solves tasks of at most 13 bits, while HER extends this to 50 bits; adding HER to DDPG substantially improves simulated pushing, sliding, and pick-and-place tasks, with sampling four or eight alternative goals from later states in the same episode performing best, although these tested settings do not establish that all reward-shaping methods are ineffective. Physical pick-and-place initially succeeds in only 2/5 trials and reaches 5/5 after simulation retraining with policy-observation noise of 1-centimeter standard deviation; half of grasp-training episodes start from demonstration states with the object already grasped, pushing includes an additional penetration penalty, and physical deployment initializes simulation from visual estimates and sends simulated joint targets to the robot, qualifying the scope of the sparse-reward and transfer results.

## Practical use

The work explains how failed trajectories can be reused to train multigoal policies. Comparisons of final, future, episode, and random goal sampling provide a reference for evaluating the balance between relabeled and original experience.

## Evidence and limitations

HER requires tasks with relabelable goals and recomputable rewards, and the report mainly validates DQN, DDPG, and specific robotic tasks; physical evaluation covers only pick-and-place, with five trials per setting. Simulation training includes demonstration initial states and contact-penetration penalties, so the findings do not imply that every task needs no additional training design or relies entirely on purely binary rewards.

[Source](https://arxiv.org/pdf/1707.01495)
