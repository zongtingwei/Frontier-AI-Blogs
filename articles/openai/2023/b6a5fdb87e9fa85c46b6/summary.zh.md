---
article_id: b6a5fdb87e9fa85c46b6
source_content_hash: ddca29e5e9d40524d8c8dddc18cbc603a634e85ea4f074ecb886c9e4d2b05b0c
generated_at: '2026-12-18T01:56:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ddca29e5e9d40524d8c8
source_anchor: process supervision leads to significantly better performance, even
  when judged by outcomes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:56:41+00:00'
  source_content_hash: ddca29e5e9d40524d8c8dddc18cbc603a634e85ea4f074ecb886c9e4d2b05b0c
  reading_scope: full_text
---

# 用过程监督提升数学推理能力

OpenAI 介绍其训练的奖励模型在 MATH 数据集上取得当时最优的数学解题表现，方法是对推理链中每一步正确步骤给予奖励（过程监督），而非只奖励最终正确答案（结果监督）。对比实验显示过程监督的奖励模型表现更好，且随着每题候选解数量增加，两者差距扩大。博客认为过程监督在数学领域带来负的对齐税，即更安全的同时性能也更高。

**阅读价值：**了解过程监督与结果监督的实验对比设计、评估方式（按奖励模型排序候选解并统计最终答案正确率），以及可公开获取的过程监督数据集，可用于奖励模型和对齐方向的研究参考。

**证据与限制：**结果仅在 MATH 数学题域内测得，博客明确说明结果能否推广到数学以外领域尚不清楚；对齐优势属于作者观点，且模型评测基于奖励模型排序的候选解正确率，不代表通用能力。

[原文](https://openai.com/index/improving-mathematical-reasoning-with-process-supervision)
