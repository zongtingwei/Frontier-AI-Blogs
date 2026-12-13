---
article_id: c8eb0e8df1440fbe958e
source_content_hash: e4e1cc78018e6444e1ef5091e42118924dc44d08166f97889f9199f58184ef97
generated_at: '2026-12-13T12:34:30+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e4e1cc78018e6444e1ef
source_anchor: The testers caught the dangerous command just 13.6% of the time (143
  of 1,053), while auto mode blocked 89%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:30+00:00'
  source_content_hash: e4e1cc78018e6444e1ef5091e42118924dc44d08166f97889f9199f58184ef97
  reading_scope: full_text
---

# Claude Code auto mode 成为 Pro、Max、Ultra 与 Team 计划的默认权限模式

官方宣布 Claude Code 于 2026 年 8 月 14 日起对 Pro、Max、Team 新会话默认启用 auto mode，10 月 22 日更新扩大到多数 Claude 应用；auto mode 用分类器审查每个工具调用，替代逐条权限提示，连续三次或累计二十次拦截后回退到手动审批。安全性方面，1,053 名付费测试者的盲测中人工仅拦截 13.6% 的危险命令，auto mode 拦截 89%；内部与第三方红队测试后分类器漏报率从 12% 降至 7%；Trajectory Labs 的 72 个间接提示注入场景测试中，auto mode 下 720 次攻击全部未成功。企业侧采用者（Teams & Enterprise）auto mode 用户提交的 PR 约多 25%，Adobe、Nuro、Gusto、Garner Health 已将其作为生产默认。

**阅读价值：**了解 auto mode 的工作机制（分类器、硬拒绝规则、git 状态检查、提示注入筛查）与配置方式，如 defaultMode 与 disableAutoMode 管理设置；企业在决定是否默认启用时可参考其安全对比数据与真实拦截案例。

**证据与限制：**安全数据来自内部红队、第三方委托评测（Apollo Research、Trajectory Labs）及付费测试者的受控环境，非自然流量实测；7% 漏报率针对刻意构造的合成攻击集，不应视为真实流量漏报率；提示注入评测针对 2026 年 7 月的 Claude Code v2.1.205 与 Codex v0.144.5，且未包含第一方浏览器集成的内置防护；企业自报的 PR 增幅为效率参考，官方也提示分类器不能消除全部风险。

[原文](https://claude.com/resources/articles/auto-mode-default-in-claude-code)
