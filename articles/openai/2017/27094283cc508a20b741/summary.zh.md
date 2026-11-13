---
article_id: 27094283cc508a20b741
source_content_hash: 542771e423b475daf84ff0f6ecca984b2cb750c01277681c94cc73be571a4bd0
generated_at: '2026-11-13T08:37:00+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b06c17c4dbc6a7
source_anchor: the Teacher algorithms address the problem of forgetting by also choosing
  tasks where the Student's performance is getting
validation: schema, Chinese text, exact source anchor, source version
---

# 教师—学生课程学习

文章摘要提出教师—学生课程学习框架 TSCL，由教师从给定子任务集合中自动选择训练内容，帮助学生学习复杂任务。教师优先安排学习曲线上进步最快的任务，也重新选择表现下降的任务以缓解遗忘。作者报告，该方法在 LSTM 十进制加法和 Minecraft 导航中达到或超过人工课程表现，并解决了直接训练无法解决的迷宫，学习速度较均匀采样子任务快一个数量级。

**阅读价值：**为依据学习进度与遗忘情况动态分配训练任务提供参考，可用于设计自动课程选择策略及其对照实验。

**证据与限制：**结果限于文中两类任务，数量级加速对应所述 Minecraft 实验；摘要未提供具体计算预算或更广泛任务上的结果。

[原文](https://openai.com/index/teacher-student-curriculum-learning)
