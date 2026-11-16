---
article_id: f2570586bfe9085c259e
source_content_hash: a43d7efb335f17adc35a893e125719396dbb720a99e3ab4ea6efbf79dae1dbc4
source_summary_hash: f043400936b56efa074930a88f87ee25366e8bbd6a7596caedd0dfd9abf42cfe
generated_at: '2026-11-16T11:06:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: there are environment-task pairs for which there is no Markov reward
  function that can capture the task
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:21+00:00'
  input_hash: 2c95f37e8dbf3351c0bfc4917094d72e656939e4dae52ee5e66279723b604398
---

# On the Expressivity of Markov Reward

This blog describes DeepMind's first systematic steps toward testing the Sutton–Littman reward hypothesis: in finite environments, it examines whether three task types—sets of acceptable policies (SOAP), policy orders (PO), and trajectory orders (TO)—can be expressed by a Markov reward function depending only on the same state space. The first main result shows environment-task pairs exist (e.g., 'go all the way around the grid clockwise or counterclockwise') for which no Markov reward function can capture the task; the second gives a procedure that decides whether a given task is expressible and outputs a reward function when one exists.

## Practical use

Clarifies the expressive limits of scalar reward, offering conceptual reference for reward design and theoretical work on the reward hypothesis.

## Evidence and limitations

Results are limited to finite environments, Markov rewards, and specific notions of 'task' and 'expressivity'; the blog notes that generalizing beyond these remains open.

[Source](https://deepmind.google/blog/on-the-expressivity-of-markov-reward)
