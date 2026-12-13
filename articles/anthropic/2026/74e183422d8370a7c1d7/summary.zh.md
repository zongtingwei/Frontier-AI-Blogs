---
article_id: 74e183422d8370a7c1d7
source_content_hash: 0efcc89055d68e6f0f941c8ad1d9871bb7b4d0bf8a46c7db5b13e228d3eb96fe
generated_at: '2026-12-13T12:34:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0efcc89055d68e6f0f94
source_anchor: Agent sessions run a median of 16 minutes, but routinely stretch to
  an hour and beyond
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:34+00:00'
  source_content_hash: 0efcc89055d68e6f0f941c8ad1d9871bb7b4d0bf8a46c7db5b13e228d3eb96fe
  reading_scope: full_text
---

# Outtake 基于 Claude 构建自主网络调查代理 Recon Agent 的实践

博客介绍网络安全公司 Outtake 如何用 Claude Code 和 Agent SDK 构建自主调查攻击网络的 Recon Agent。团队分四阶段开发：先亲自执行真实调查定义质量标准，在 Claude Code 中原型验证，再迁移到 Agent SDK 获得对内存、上下文和会话的底层控制，并从早期就建立自动化 eval 迭代。代理会话中位数时长 16 分钟，最长约 2 小时；官方称 2025 年扫描了超过 2000 万次潜在网络攻击，ARR 增长 6 倍。

**阅读价值：**为构建长时间自主运行的 agent 提供具体工程经验：用文件系统和 bash 赋予代理应对故障的 improvised 能力、将必须执行的规则从提示词移入 harness、把人工复盘转成可自动评分的 eval 以加快开发循环，以及通过沙箱和出口处信任评估防护 prompt injection。

**证据与限制：**数据（会话时长、扫描量、收入增长）为 Outtake 自报，博客未提供独立验证。案例针对其特定网络调查场景，做法不必然适用于其他类型 agent。文中产品链接和评估入口为官方自述，效果需实际验证。

[原文](https://claude.com/resources/articles/how-outtake-built-a-cyber-investigator-on-claude)
