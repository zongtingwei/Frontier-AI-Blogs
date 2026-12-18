---
article_id: 581dd87d0e73fa146e82
source_content_hash: 2b2deed8cfd87086f19fcaa1ef86879f9878294be6d1f3ef32ca1313f60b470b
source_summary_hash: 0b1fa7c204c19af45d54d28922cd5445c82bdafeb9848bb4cc4c6b2d8e8acc8e
generated_at: '2026-12-18T01:59:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: self-play allows simulated AIs to discover physical skills like tackling,
  ducking, faking, kicking, catching, and diving
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:34+00:00'
  input_hash: e2491318b620bdc303fffe935b8c770236757bc35ae2cfd41bf97778b9732b6a
---

# Competitive Self-Play: Simulated Robots Emerge Movement Skills

The blog describes training multiple 3D robots in the MuJoCo simulation environment on adversarial games like sumo, chase, and soccer. Each agent is trained independently with Proximal Policy Optimization, and the reward is annealed from a dense auxiliary reward down to zero, scoring only by win/loss. Agents thereby emerge skills such as tackling, ducking, faking, kicking, catching, and diving without hand-designed environments; the blog also reported transfer learning (standing under unseen wind disturbances) and a method against overfitting: having agents play against ensembles of parallel-trained opponents plus earlier policies.

## Practical use

Shows how self-play with simple objectives and competitive pressure can yield complex behaviors, and demonstrates the practical use of diverse opponent ensembles to reduce overfitting to specific opponents. The blog open-sourced the MuJoCo environments and trained policies for reproducing the experiments.

## Evidence and limitations

Results are from simulated MuJoCo environments and simple adversarial tasks—an experimental report of the time, with no real robots or clinical validation. The complexity of agent behavior remains constrained by the task setup.

[Source](https://openai.com/index/competitive-self-play)
