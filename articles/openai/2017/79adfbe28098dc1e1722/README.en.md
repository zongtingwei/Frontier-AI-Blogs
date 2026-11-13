# Teacher–Student Curriculum Learning: Allocating Training Tasks by Learning Progress

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/e9b0e7578ff2f534fa51ba700aa52d62a7c5cf49d171d45b80d99bdcda76795c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-11-29

The report introduces Teacher–Student Curriculum Learning (TSCL), framing the teacher’s selection of training subtasks as a partially observable Markov decision process in which the teacher observes only student scores and seeks to maximize the sum of performance improvements across tasks, using absolute learning-curve slopes to attend to both rapidly improving tasks and tasks being forgotten. Four heuristic algorithms—Online, Naive, Window, and Sampling—estimate learning progress through moving averages, linear regression, or recent reward sampling, and LSTM decimal-addition experiments compare training steps needed to reach 99% validation accuracy across three random seeds: automatic curricula outperformed uniform sampling and manual baselines on one-dimensional nine-digit addition, whereas uniform sampling was already competitive and manual curricula harder to beat in the two-dimensional setting, with no universally best algorithm. Minecraft experiments used PPO for visual navigation and tested only Window across five predefined subtasks, achieving final-task performance close to a manual curriculum while direct final-task training made no progress; the abstract reports learning an order of magnitude faster than uniform sampling, but an added backward-movement penalty and the exclusion of some failed runs, with results shown only for successful runs, limit conclusions about stability and the size of the speedup.

## Practical use

The framework offers dynamic sampling for training with an existing discrete set of subtasks, reducing the need to design task ordering, mastery thresholds, and review proportions manually. It also shows how validation accuracy or episode rewards can provide curriculum feedback and why uniform sampling should remain a baseline.

## Evidence and limitations

Subtasks must be specified in advance, continuous task parameters and automatic subtask generation remain untested, and optimizing performance across all tasks assumes that intermediate abilities transfer to the final task. Experimental coverage is limited, and Minecraft tested only one teacher algorithm while excluding failed runs, so the reported speedup cannot be generalized.

[Source](https://arxiv.org/pdf/1707.00183)
