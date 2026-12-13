---
article_id: 45b71470c054570c0487
source_content_hash: d99f1098de53a4771485a6c6a99f3d17656535f11c6828261bf54a5322c8d184
generated_at: '2026-12-13T12:36:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d99f1098de53a4771485
source_anchor: A practical guide for using CLAUDE.md files to optimize your use of
  Claude Code.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:40+00:00'
  source_content_hash: d99f1098de53a4771485a6c6a99f3d17656535f11c6828261bf54a5322c8d184
  reading_scope: full_text
---

# 使用 CLAUDE.md 文件为 Claude Code 定制代码库上下文

博客介绍 CLAUDE.md 配置文件的用法：放在仓库根目录、父目录或用户主目录，为 Claude 提供项目结构、编码规范、常用命令和测试要求等持久上下文。文中说明用 /init 命令自动生成初版配置、通过 # 键积累常用指令、将 CLAUDE.md 内容组织为项目地图、自定义工具说明和标准工作流程，并补充了 /clear 清理上下文、用子代理隔离任务阶段、在 .claude/commands/ 目录创建自定义斜杠命令等技巧。官方建议保持文件简洁、不写入密钥等敏感信息，并随项目演进持续迭代。

**阅读价值：**为使用 Claude Code 的开发者提供可直接照做的配置模板和示例（如项目摘要、目录树、MCP 工具使用规则、工作流指令、性能审查自定义命令），帮助减少重复说明项目背景，改善 AI 辅助编码的一致性。

**证据与限制：**内容基于当时官方博客的建议和示例，实际功能（如 /init、/clear、子代理、自定义命令）以 Claude Code 当前版本文档为准；示例配置（如 Slack MCP 限速、性能分析清单）仅为示意，需按团队实际情况调整；文中未提供量化效果数据。

[原文](https://claude.com/resources/articles/using-claude-md-files)
