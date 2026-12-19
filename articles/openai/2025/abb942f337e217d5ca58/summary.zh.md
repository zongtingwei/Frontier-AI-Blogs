---
article_id: abb942f337e217d5ca58
source_content_hash: b52040bebf64d71341c299ff90aa2af943e8f97a0d0a54f3312ff8adf3eadda4
generated_at: '2026-12-19T06:32:30+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b52040bebf64d71341c2
source_anchor: a cloud-based software engineering agent that can work on many tasks
  in parallel
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:29+00:00'
  source_content_hash: b52040bebf64d71341c299ff90aa2af943e8f97a0d0a54f3312ff8adf3eadda4
  reading_scope: full_text
---

# OpenAI 发布 Codex 云端软件工程代理

博客介绍 Codex 研究预览版：一个可并行处理多任务的云端软件工程代理，由 codex-1（针对软件工程优化的 o3 版本，用强化学习在真实编码任务上训练）驱动，可编写功能、修复 bug、回答代码库问题并提交待审 pull request。每个任务在预载仓库的隔离沙箱中运行，用户可通过 ChatGPT 侧栏的 Code/Ask 入口指派任务，完成通常需 1 至 30 分钟，结果附终端日志和测试输出引用，可再修改、开 GitHub PR 或整合到本地环境；仓库中的 AGENTS.md 文件可指导其导航代码库、运行测试命令和遵循项目规范。上线时面向 Pro、Enterprise 和 Business 用户，执行期间禁用互联网访问，仅限通过 GitHub 仓库和 setup 脚本预装的依赖交互；同时发布 o4-mini 优化版 codex-mini-latest 作为 Codex CLI 默认模型，API 定价为每 100 万输入 token 1.50 美元、输出 6 美元，提示缓存享 75% 折扣。

**阅读价值：**了解当时 Codex 的工作方式、环境配置（AGENTS.md、setup 脚本）、可用范围与定价，以及官方建议：给多个代理同时分配范围明确的任务，并人工审查验证所有生成的代码后再整合执行。

**证据与限制：**这是 2025 年 5 月的发布文，官方已标注内容过时（如 6 月 3 日更新已向 Plus 用户开放并支持联网选项，需查 changelog 和文档）。当时为研究预览版，缺少前端图像输入和任务中途纠偏功能；23 个 SWE-Bench Verified 样本因内部基础设施无法运行被排除；早期用例（Cisco、Temporal、Superhuman、Kodiak）为合作方自述，效果描述属企业自报。

[原文](https://openai.com/index/introducing-codex)
