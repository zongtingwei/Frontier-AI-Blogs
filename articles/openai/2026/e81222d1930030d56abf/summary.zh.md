---
article_id: e81222d1930030d56abf
source_content_hash: 7826ba1851c08fb632c22c666b3c90bd9ad1f25614ebed0120d6a292525bbbf1
generated_at: '2026-12-16T03:45:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7826ba1851c08fb632c2
source_anchor: found 146 Firefox bugs in about three weeks, including 17 high-severity
  issues
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:26+00:00'
  source_content_hash: 7826ba1851c08fb632c22c666b3c90bd9ad1f25614ebed0120d6a292525bbbf1
  reading_scope: full_text
---

# Mozilla 使用 GPT-6 Cyber 三周发现 146 个 Firefox 漏洞的客户案例

博客介绍 Mozilla 围绕 GPT-6 Cyber 构建多智能体安全测试流程：用 Python 封装 Codex SDK 做编排，每个目标由独立虚拟机中的 agent 提出漏洞假设并用 Mozilla 自有 fuzzing 工具验证，再由第二个 agent 复核真实性（如是否人为改代码制造崩溃）和严重性。约三周测试报告发现 146 个漏洞，其中 17 个高危； Mozilla 还报告 2026 年安全项目发现与修复的漏洞数约为 2025 年的 8 倍。变体扫描基于 2023 年修复的 198 个高危漏洞目标，另发现 14 个新漏洞，其中 3 个高危。

**阅读价值：**了解如何在既有安全工具（fuzzing、威胁模型、Bugzilla 等反馈）之上搭建 agent 化漏洞发现流程，包括双道验证门降低误报、确定性崩溃测试、工程师复核补丁，以及用评审反馈迭代 agent 指令的实践方法。

**证据与限制：**漏洞数量、8 倍提升和 Pwn2Own 表现均为 Mozilla 在 2026 年 10 月前后自报的数据与说法，博客未附独立审计；漏洞发现、修复速度与实际安全改善之间的因果关系未经验证。

[原文](https://openai.com/business/customer-stories/mozilla-firefox-security)
