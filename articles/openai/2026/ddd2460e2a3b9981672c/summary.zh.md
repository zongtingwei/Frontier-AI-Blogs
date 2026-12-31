---
article_id: ddd2460e2a3b9981672c
source_content_hash: 4ce88ac3cc1b770ecf1f69eeb91187741cc5a4b7f124eadccc9c10a9500c0c72
generated_at: '2026-12-31T05:26:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4ce88ac3cc1b770ecf1f
source_anchor: GPT‑5.5 used 30% fewer tokens per agentic coding task than GPT‑5.4
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:26:25+00:00'
  source_content_hash: 4ce88ac3cc1b770ecf1f69eeb91187741cc5a4b7f124eadccc9c10a9500c0c72
  reading_scope: full_text
---

# Warp 使用 GPT-5.5 构建开源智能体开发工作流

博客介绍 Warp 开源其终端客户端，并推出 Open Agentic Development 模式：人类定义目标并监督结果，智能体负责规划、写代码、测试和提交 pull request。Warp 用 GPT-5.5 支撑开源贡献管理智能体，并在内部基准中报告每任务 token 用量比 GPT-5.4 减少 30%，公司内部约 90% 的 pull request 由智能体协同创建。其 Oz 云编排平台用于在本地与云环境间部署和协调智能体，支持共享记忆、上下文压缩和定时循环工作流。

**阅读价值：**了解终端场景下多智能体编排的实际架构与组件（Oz 控制平面、评估管线、LLM-as-a-judge），以及企业采用智能体开发工作流的规模数据，可作为设计长时程智能体系统的参考。

**证据与限制：**30% token 减少和 90% pull request 比例均为 Warp 自报的内部基准或内部统计，未经独立验证；博客也承认相关智能体开发工作流仍处于早期且高度实验性阶段，规模与增长数据为公司自述。

[原文](https://openai.com/index/warp)
