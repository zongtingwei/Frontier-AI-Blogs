---
article_id: f6b93302265de7767e51
source_content_hash: 10adb95fe8f8678ad3029d164ecda87e0d0ce0495562ed7449c2613d3aee965f
generated_at: '2026-11-13T07:05:36+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 24fb6b8e276cde
source_anchor: We estimate that we built this in about 1/10th the time it would have
  taken
validation: schema, Chinese text, exact source anchor, source version
---

# 智能体优先开发中的 Codex 工程环境设计

文章复盘一个历时五个月的内部产品实验：团队让 Codex 编写全部代码及配套工程产物，人类负责定义目标、设计环境和验证结果。作者报告仓库规模约百万行、合并约 1,500 个拉取请求，并估计耗时约为手写代码的十分之一。核心经验包括用简短 AGENTS.md 引导访问版本化知识库，将界面和可观测数据开放给智能体，通过架构检查、测试、互审与持续清理控制代码漂移。

**阅读价值：**为建设可长期运行的编码智能体环境提供具体参考，尤其适用于知识组织、机器可执行约束、可观测性和反馈闭环设计。

**证据与限制：**效率数字来自单个内部项目的自报估计，并非受控比较；端到端自治依赖专门工具与仓库结构，多年维护中的架构一致性仍未得到验证。

[原文](https://openai.com/index/harness-engineering)
