---
article_id: 0dba8f1d9a0c46ae96b7
source_content_hash: 2274d5d922850eb6e81b15a5c5d93b6c2487959378454e5c0f0021af9de90989
generated_at: '2026-11-16T11:12:29+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 2274d5d922850eb6e81b
source_anchor: Psychlab recreates the set-up typically used in human psychology experiments
  inside the virtual DeepMind Lab environment.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:29+00:00'
  source_content_hash: 2274d5d922850eb6e81b15a5c5d93b6c2487959378454e5c0f0021af9de90989
  reading_scope: full_text
---

# 开源Psychlab：用心理学实验分析智能体

Psychlab建立在DeepMind Lab上，让虚拟被试在虚拟显示器前用注视方向作答，使人类与人工智能体尽量完成相同测试。平台当时随开源版本提供视觉搜索、连续识别、变化检测、多目标跟踪等八类经典任务及可扩展API；人类结果据称复现了心理学文献，而测试智能体虽能完成视觉搜索，三种条件下反应时间却相同，未呈现人类模式。

**阅读价值：**适合把复杂智能体行为拆分为注意、记忆、知觉等可测能力，并对照人类实验找出设计差异；API也可用于自建受控任务。

**证据与限制：**任务的人类验证和智能体结果均为博客报告；单个先进智能体的视觉搜索表现不能代表所有智能体，也不证明其只有并行注意机制。

[原文](https://deepmind.google/blog/open-sourcing-psychlab)
