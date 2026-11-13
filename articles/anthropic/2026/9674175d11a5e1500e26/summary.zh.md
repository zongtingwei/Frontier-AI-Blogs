---
article_id: 9674175d11a5e1500e26
source_content_hash: a0dfbe18ce155ccd95689df62a7167701f1b0c4135ce624ca01f978d3560cc6a
generated_at: '2026-11-13T07:02:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: e07aa2bc168dae
source_anchor: The final result was a three-agent architecture—planner, generator,
  and evaluator—that produced rich full-stack applications
validation: schema, Chinese text, exact source anchor, source version
---

# 面向长时间应用开发的智能体运行框架设计

文章探索将生成与评估分离，以明确评分标准和浏览器实测改善前端设计，再扩展为规划、生成、评估三智能体协作的全栈开发框架。早期方案通过迭代阶段约定验收标准，后续针对 Opus 4.6 移除阶段拆分，并将评估移至构建末尾。作者展示游戏制作器和浏览器音乐工作站案例，后者约耗时四小时、花费 124 美元 token 成本，评估反馈帮助发现并修复核心交互缺口。

**阅读价值：**为长任务开发提供可借鉴的验收约定、独立 QA、真实界面测试与逐项简化框架的方法，强调随模型能力变化重新验证各组件价值。

**证据与限制：**主要依据作者案例与主观质量判断，不能推导普遍收益；多智能体方案成本较高，仍遗漏深层缺陷，音乐工作站也未达到专业产品水平。

[原文](https://www.anthropic.com/research/harness-design-long-running-apps)
