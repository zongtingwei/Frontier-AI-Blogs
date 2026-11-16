---
article_id: 644947bc39658025497c
source_content_hash: 085f4124cfac903742900ea60cce512e302db51ab3ccb805d1dccf3c4bf71b7a
generated_at: '2026-11-16T08:44:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 085f4124cfac90374290
source_anchor: while current LLMs perform well in Python bug-fixing, their average
  success rate for other languages
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:44:09+00:00'
  source_content_hash: 085f4124cfac903742900ea60cce512e302db51ab3ccb805d1dccf3c4bf71b7a
  reading_scope: full_text
---

# Multi-SWE-bench：字节跳动豆包（Seed）团队开源首个多语言代码修复评测基准

字节跳动豆包（Seed）团队于 2025 年 4 月开源 Multi-SWE-bench，在 SWE-bench 基础上首次覆盖 Java、TypeScript、JavaScript、Go、Rust、C、C++ 七种语言，包含 1,632 个来自真实 GitHub issue 的修复任务，分为 Easy、Medium、Hard 三级难度。数据经仓库筛选、PR 采集、Docker 环境构建、三阶段测试流水线及 68 名标注者双人交叉审核构建。团队实验显示，主流模型在 Python 之外语言的平均修复成功率普遍低于 10%，随任务难度上升修复率下降。

**阅读价值：**可用于评测大模型在 Python 以外主流语言的自动修复与跨语言泛化能力；其五阶段数据构建流程和 Multi-SWE-RL 的 4,723 个可复现实例可作为搭建代码 RL 训练环境的参考；论文、代码、榜单和数据集均已公开。

**证据与限制：**评测结果来自团队自报实验，反映当时模型能力；实例仅覆盖七种语言的开源仓库场景，不能代表全部开发任务；数据构建与评测基于当时的模型和工具链。

[原文](https://seed.bytedance.com/en/blog/multi-swe-bench-first-multilingual-code-fix-benchmark-open-source)
