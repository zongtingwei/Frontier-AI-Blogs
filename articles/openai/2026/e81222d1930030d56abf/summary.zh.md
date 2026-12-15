---
article_id: e81222d1930030d56abf
source_content_hash: 9c89c57da117d9c013b0b1db45d8cca0b015aa587422c140e76d53fd81536ff5
generated_at: '2026-12-15T03:53:08+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9c89c57da117d9c013b0
source_anchor: found 146 Firefox bugs in about three weeks, including 17 high-severity
  issues
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:53:08+00:00'
  source_content_hash: 9c89c57da117d9c013b0b1db45d8cca0b015aa587422c140e76d53fd81536ff5
  reading_scope: full_text
---

# Mozilla 用 GPT-6 Cyber 三周发现 146 个 Firefox 漏洞

博客介绍 Mozilla 围绕 GPT-6 Cyber 构建了代理化漏洞挖掘流程：结合提交扫描、已知漏洞模式搜索与文件级风险因子选取目标，每个目标在独立虚拟机中由代理提出假设并用 Mozilla 模糊测试工具验证，发现须通过确定性检查（如可复现崩溃）并由第二代理复核有效性。官方报告约三周发现 146 个 bug，其中 17 个高危；2026 年发现与修复数量约为 2025 年的 8 倍。变体扫描一次基于 2023 年高危漏洞的 198 个目标发现 14 个新 bug。

**阅读价值：**展示企业级 LLM 漏洞挖掘流程的具体设计：目标选择、双门验证降低误报、工程师终审补丁，以及如何用 Bugzilla 与代码评审反馈迭代代理指令，可为构建类似安全工作流提供参考。

**证据与限制：**数据来自 Mozilla 与 OpenAI 的客户案例自述，发表于博客；8 倍提升、误报率等为官方报告口径，未提供独立第三方验证；Pwn2Own 无攻击成功是赛事结果，不能直接归因于该流程。

[原文](https://openai.com/business/customer-stories/mozilla-firefox-security)
