---
article_id: 5249d44c69737ef136b3
source_content_hash: c5e4cfda7e15933638263a3df0451d0a8723230ab6ab1c1ddd0f681f56a7e60d
generated_at: '2026-12-13T12:34:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c5e4cfda7e1593363826
source_anchor: Datadog has an agent write specifications for a deterministic kernel
  to write application code.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:36+00:00'
  source_content_hash: c5e4cfda7e15933638263a3df0451d0a8723230ab6ab1c1ddd0f681f56a7e60d
  reading_scope: full_text
---

# Datadog 如何为 Claude Code 打造“通用机床”Temper

博客介绍 Datadog 全员使用 AI 编码工具且 Claude Code 承担至少三分之二生产代码，用于定点修复、大规模重构、替换组件和从零构建系统等场景。随着代理编写代码超出人工审查能力，Datadog 历经 Courier、BitsEvolve、Helix 三个项目后构建了 Temper：代理不再直接产出应用代码，而是编写规格说明，由确定性内核通过符号推理、穷举状态探索、带故障注入的确定性模拟和随机属性测试四层验证后部署运行，使被验证的产物与运行的产物一致。在 Helix 暗工厂中，Temper 同时充当代理控制面、工具构建层和 Helix 控制 API。

**阅读价值：**为想用 AI 代理构建高保障软件的团队提供架构参考：将控制逻辑从分散的代码中抽离为可热重载的显式状态机数据，把编译与验证放在 LLM 之外，并区分“生成瓶颈”与“验证瓶颈”的工程判断。

**证据与限制：**内容为 Datadog 工程团队的自述经验与官方报告，Helix 的生产化仍在推进中，其 2x 至 5x 成本优势为内部影子运行观察结果，未经独立评测；Temper 的通用性属于作者观点。

[原文](https://claude.com/resources/articles/how-datadog-built-a-universal-machine-tool-for-claude-code)
