# Teacher-Student Curriculum Learning

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-07-01

The abstract proposes the TSCL framework, in which a teacher automatically selects training tasks from a given set of subtasks to help a student learn complex tasks. The teacher prioritizes tasks with the fastest learning-curve progress and also reselects tasks where performance is declining to counter forgetting. The authors report that on LSTM decimal addition and Minecraft navigation the method matched or beat hand-designed curricula, solved mazes that direct training could not, and learned roughly an order of magnitude faster than uniform subtask sampling.

## Practical use

A reference for dynamically allocating training tasks based on learning progress and forgetting, useful for designing automatic curriculum selection strategies and controlled comparisons.

## Evidence and limitations

Results are limited to the two task types in the paper; the order-of-magnitude speedup corresponds to the described Minecraft experiment. The abstract gives no specific compute budgets or results on broader tasks.

[Source](https://openai.com/index/teacher-student-curriculum-learning)
