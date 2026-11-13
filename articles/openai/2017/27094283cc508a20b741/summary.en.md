---
article_id: 27094283cc508a20b741
source_content_hash: 542771e423b475daf84ff0f6ecca984b2cb750c01277681c94cc73be571a4bd0
source_summary_hash: 6077f478ba535935257a53a7b73c8adaf808f4ef8d0a724ff753ae7d47ee4f7a
generated_at: '2026-11-13T10:54:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the Teacher algorithms address the problem of forgetting by also choosing
  tasks where the Student's performance is getting
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 28973008bf1bc64c2a619743da5599fb9d7c584dffd30e7018609d231f40c6f0
---

# Teacher-Student Curriculum Learning

The abstract proposes the TSCL framework, in which a teacher automatically selects training tasks from a given set of subtasks to help a student learn complex tasks. The teacher prioritizes tasks with the fastest learning-curve progress and also reselects tasks where performance is declining to counter forgetting. The authors report that on LSTM decimal addition and Minecraft navigation the method matched or beat hand-designed curricula, solved mazes that direct training could not, and learned roughly an order of magnitude faster than uniform subtask sampling.

## Practical use

A reference for dynamically allocating training tasks based on learning progress and forgetting, useful for designing automatic curriculum selection strategies and controlled comparisons.

## Evidence and limitations

Results are limited to the two task types in the paper; the order-of-magnitude speedup corresponds to the described Minecraft experiment. The abstract gives no specific compute budgets or results on broader tasks.

[Source](https://openai.com/index/teacher-student-curriculum-learning)
