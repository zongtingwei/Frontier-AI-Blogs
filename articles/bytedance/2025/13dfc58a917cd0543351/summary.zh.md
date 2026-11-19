---
article_id: 13dfc58a917cd0543351
source_content_hash: df397a078e1cb476402f6819bfdc3926d3da5f399a0932348e7e22c354153dba
generated_at: '2026-11-19T05:50:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: df397a078e1cb476402f
source_anchor: "we evaluate a series of state-of-the-art models using three represen-\n\
  \                                        tative methods (Agentless, SWE-agent, and\
  \ OpenHands)"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:50:15+00:00'
  source_content_hash: df397a078e1cb476402f6819bfdc3926d3da5f399a0932348e7e22c354153dba
  reading_scope: full_text
---

# Multi-SWE-bench：面向多语言 issue 解决任务的技术报告

报告介绍字节跳动 Seed 团队构建的多语言 issue 解决评测基准 Multi-SWE-bench，覆盖 Java、TypeScript、JavaScript、Go、Rust、C 和 C++ 七种语言，共 1,632 个高质量实例，从 2,456 个候选实例中由 68 名标注者经双标注交叉审核筛选而来。构建流程分五阶段：仓库筛选（500 星以上且持续维护）、PR 爬取、Docker 环境构建、基于三种补丁配置下完整测试套件日志的过滤、人工校验。报告用三种方法（MagentLess、MSWE-agent、MopenHands）评测 9 个前沿模型，主要指标为 Resolved Rate。结果显示现有模型在 Python 上表现最强（如 Claude-3.7-Sonnet 在 MopenHands 下达 52.2%），但跨语言泛化明显不足，TS/JS 最差；问题难度、补丁长度（超过 600 token 后解决率大幅下降）和涉及文件数（多文件修改显著降低解决率）是关键影响因素。报告还发布 Multi-SWE-RL 社区的初始数据集 4,723 个容器化实例用于强化学习训练。

**阅读价值：**可用于了解多语言代码仓库级 issue 解决任务的真实难度分布和当前 LLM agent 的能力边界，为选择评测基准、设计跨语言 agent 方法或构建 RL 训练数据提供参考；数据构建流水线开源，含常见工程问题的排查记录（如测试日志不一致、二进制产物阻塞 git apply 等）。

**证据与限制：**评测基于 2025 年 4 月前的 9 个模型和三种经多语言适配的方法，适配本身可能引入性能偏差；Multi-SWE-RL 数据集未经人工校验；Multi-SWE-bench 中 77.1% 为中等及以上难度，与 SWE-bench Verified 不可直接比较；结果为基准评测而非生产环境表现。

[原文](https://arxiv.org/pdf/2504.02605)
