---
article_id: e81222d1930030d56abf
source_content_hash: 7826ba1851c08fb632c22c666b3c90bd9ad1f25614ebed0120d6a292525bbbf1
generated_at: '2026-12-12T02:42:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7826ba1851c08fb632c2
source_anchor: an agentic GPT‑6 Cyber workflow that found 146 Firefox bugs in about
  three weeks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:42:10+00:00'
  source_content_hash: 7826ba1851c08fb632c22c666b3c90bd9ad1f25614ebed0120d6a292525bbbf1
  reading_scope: full_text
---

# Mozilla 用 GPT-6 Cyber 三周发现 146 个 Firefox 漏洞

Mozilla 基于 Codex SDK 用 Python 封装构建了 agentic 工作流，让 GPT-6 Cyber 在虚拟机中检查 Firefox 代码并用 Mozilla 自有 fuzzing 工具验证漏洞，输出可复现测试用例与补丁建议。约三周测试发现 146 个 bug，其中 17 个为高危；设双代理验证门槛以降低误报。Mozilla 官方报告 2026 年其安全项目发现与修复的 bug 数约为 2025 年的 8 倍，并在 2026 年 Pwn2Own 前修复了 OpenAI 团队报告的漏洞。

**阅读价值：**了解企业如何把 cyber 模型嵌入现有安全工具链：目标选择依据威胁模型与内存安全等风险因子、确定性验证标准、工程师复核补丁、用 Bugzilla/Slack 反馈迭代 agent 指令，可用于设计自动化漏洞挖掘流程。

**证据与限制：**数据来自 OpenAI 客户案例与 Mozilla 自报，为 2026 年特定时期结果；8 倍增长归因于整个安全项目而非单一模型，漏洞数量与误报率未附独立审计；Pwn2Own 结果受多因素影响。

[原文](https://openai.com/business/customer-stories/mozilla-firefox-security)
