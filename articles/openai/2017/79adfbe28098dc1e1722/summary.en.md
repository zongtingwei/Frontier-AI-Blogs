---
article_id: 79adfbe28098dc1e1722
source_content_hash: a050afc7096e680d7f22c3af0c2baadfe99a92300ec1683ddbf969c20d7df741
source_summary_hash: eacc2a3b201c6dc567cb9c0c031ac74517db6002ab196ac4f1a70fd83ddced84
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we sample tasks according to the absolute value of the slope of the
  learning curve
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 9f4121b442a6d7da2abb26d32cd50899b40f76a26c81bd36f96586f08b3a1bc8
---

# Teacher–Student Curriculum Learning: Allocating Training Tasks by Learning Progress

The report introduces Teacher–Student Curriculum Learning (TSCL), framing the teacher’s selection of training subtasks as a partially observable Markov decision process in which the teacher observes only student scores and seeks to maximize the sum of performance improvements across tasks, using absolute learning-curve slopes to attend to both rapidly improving tasks and tasks being forgotten. Four heuristic algorithms—Online, Naive, Window, and Sampling—estimate learning progress through moving averages, linear regression, or recent reward sampling, and LSTM decimal-addition experiments compare training steps needed to reach 99% validation accuracy across three random seeds: automatic curricula outperformed uniform sampling and manual baselines on one-dimensional nine-digit addition, whereas uniform sampling was already competitive and manual curricula harder to beat in the two-dimensional setting, with no universally best algorithm. Minecraft experiments used PPO for visual navigation and tested only Window across five predefined subtasks, achieving final-task performance close to a manual curriculum while direct final-task training made no progress; the abstract reports learning an order of magnitude faster than uniform sampling, but an added backward-movement penalty and the exclusion of some failed runs, with results shown only for successful runs, limit conclusions about stability and the size of the speedup.

## Practical use

The framework offers dynamic sampling for training with an existing discrete set of subtasks, reducing the need to design task ordering, mastery thresholds, and review proportions manually. It also shows how validation accuracy or episode rewards can provide curriculum feedback and why uniform sampling should remain a baseline.

## Evidence and limitations

Subtasks must be specified in advance, continuous task parameters and automatic subtask generation remain untested, and optimizing performance across all tasks assumes that intermediate abilities transfer to the final task. Experimental coverage is limited, and Minecraft tested only one teacher algorithm while excluding failed runs, so the reported speedup cannot be generalized.

[Source](https://arxiv.org/pdf/1707.00183)
