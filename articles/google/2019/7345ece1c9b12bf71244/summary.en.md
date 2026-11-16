---
article_id: 7345ece1c9b12bf71244
source_content_hash: f1927f9d81e857f12cd84729da5e2c52fd1c85372e0212f17f604fea6d7b5382
source_summary_hash: febafae04092e00cfa79f6d09993f8e1b5b4344993e4bb2fec88e0b420df6dda
generated_at: '2026-11-16T11:12:38+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Maintaining separate replay buffers for agent experience and expert
  demonstrations allows us
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:38+00:00'
  input_hash: 195fc607c1c8a9e35a44ed148649b1251cf688707454238f266f7ccb182627f3
---

# R2D3 Uses Expert Demonstrations for Hard Exploration

The blog introduces R2D3, which stores experience from multiple actors and expert demonstrations in separate replay buffers with separate prioritization. The learner samples batches from both according to demonstration ratio ρ and trains with 5-step double Q-learning and a dueling architecture. Hard Eight comprises procedurally generated, partially observable 3D tasks with variable initial conditions, long action sequences, and sparse rewards; additional experiments reported reasonable behavior on Remember Sensor after using action repeat 4 and stale LSTM states, success across all seeds on Throw Across with 130 demonstrations, and proper stacking on Wall Sensor Stack after an environment bug was fixed.

## Practical use

It provides concrete design ideas for replay sampling, recurrent training, and diagnosing exploration failures in demonstration-assisted reinforcement learning, while highlighting demonstration quality and environment bugs.

## Evidence and limitations

The results are limited to the described simulated suite and settings. “Reasonable behavior” was not quantified, and Throw Across required expanding an initially low-success demonstration set, so the findings do not establish effectiveness on other tasks or in real-world environments.

[Source](https://deepmind.google/blog/making-efficient-use-of-demonstrations-to-solve-hard-exploration-problems)
