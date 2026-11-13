---
article_id: c1af6b88bb0c5265898e
source_content_hash: 1906e36794914b7939cc20aa7f7db5380ab2a679bbaf29723f811c05017973c7
source_summary_hash: 8ffd890f881e8b45d82414e630df936250db3e5c0e316a762a75e052081e0740
generated_at: '2026-11-13T10:56:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It can be combined with an arbitrary off-policy RL algorithm and may
  be seen as
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 74d295582792097c8e8457e9859afe5b0d6859fb6aaeab1cff9872b6383dfba5
---

# Hindsight Experience Replay

This abstract proposes Hindsight Experience Replay (HER) to improve learning efficiency under sparse binary rewards, reduce the need for complex reward design, and combine with arbitrary off-policy RL algorithms. The study uses only task-completion as reward across three robotic arm tasks—pushing, sliding objects, and pick-and-place; ablations show HER is a key component for training in these environments. The authors also report that policies trained in simulation could be deployed on a physical robot and complete the tasks.

## Practical use

Provides a method reference for sparse-reward learning in goal-directed robotic tasks, and demonstrates an approach of combining ablation experiments with real-robot transfer to verify a method's role.

## Evidence and limitations

The page contains only the abstract, without details on experience relabeling or success rates, sample sizes, or the scale of physical testing, so benefits and generalization cannot be quantified from it.

[Source](https://openai.com/index/hindsight-experience-replay)
