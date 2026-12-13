---
article_id: b71fcb6a0f8678ed7ee7
source_content_hash: 9ab2aad396227dcd817061400b77616623a1bdfce773333e52235dfd5db9dbde
generated_at: '2026-12-13T12:34:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9ab2aad396227dcd8170
source_anchor: individual developers at Anthropic migrated 10 code packages consisting
  of tens to hundreds
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:39+00:00'
  source_content_hash: 9ab2aad396227dcd817061400b77616623a1bdfce773333e52235dfd5db9dbde
  reading_scope: full_text
---

# 用 Claude Code 执行大规模代码迁移：六步流程与案例

博客介绍 Anthropic 近一个月内用 Claude Fable 5、Claude Opus 4.8 和动态工作流迁移了 10 个代码包。两个案例：Bun 联合创始人 Jarred Sumner 用不到两周将约百万行 Zig 代码迁到 Rust，合并前 100% 测试通过，合并后出现 19 个回归并已修复；Mike Krieger 在一个周末将 Python 迁为 165,000 行 TypeScript，编译时间从每平台约 8 分钟降到约 2 秒。文章总结了先建判据（judge）、写规则书、压测规则、批量翻译、编译、跑测试、行为对齐的六步流程，核心思路是修复产生代码的流程循环而非逐个修代码。

**阅读价值：**可直接参考多智能体迁移的具体做法：机械可恢复的工作队列、对抗式审查、按根因修规则而非逐文件补丁、大模型用于审查和小模型用于批量实现以控制 token 成本；Bun 案例给出成本参考（约 59 亿输入 token、6.9 亿输出 token，按 API 定价约 $165,000）。

**证据与限制：**数据来自 Anthropic 自报的两个成功案例，属官方博客叙述，未经独立验证；Bun 迁移结果如内存从 6,745 MB 降至 609 MB、二进制缩小 19% 为官方报告的基准结果，且迁移仍有权衡（约 4% Rust 代码位于 unsafe 块）。文中模型与时间线均为当时情况。

[原文](https://claude.com/resources/articles/ai-code-migration)
