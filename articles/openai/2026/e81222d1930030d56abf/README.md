# Mozilla 使用 GPT-6 Cyber 三周发现 146 个 Firefox 漏洞的客户案例

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-11

博客介绍 Mozilla 围绕 GPT-6 Cyber 构建多智能体安全测试流程：用 Python 封装 Codex SDK 做编排，每个目标由独立虚拟机中的 agent 提出漏洞假设并用 Mozilla 自有 fuzzing 工具验证，再由第二个 agent 复核真实性（如是否人为改代码制造崩溃）和严重性。约三周测试报告发现 146 个漏洞，其中 17 个高危； Mozilla 还报告 2026 年安全项目发现与修复的漏洞数约为 2025 年的 8 倍。变体扫描基于 2023 年修复的 198 个高危漏洞目标，另发现 14 个新漏洞，其中 3 个高危。

### 用途

了解如何在既有安全工具（fuzzing、威胁模型、Bugzilla 等反馈）之上搭建 agent 化漏洞发现流程，包括双道验证门降低误报、确定性崩溃测试、工程师复核补丁，以及用评审反馈迭代 agent 指令的实践方法。

### 证据与限制

漏洞数量、8 倍提升和 Pwn2Own 表现均为 Mozilla 在 2026 年 10 月前后自报的数据与说法，博客未附独立审计；漏洞发现、修复速度与实际安全改善之间的因果关系未经验证。

[原文](https://openai.com/business/customer-stories/mozilla-firefox-security)
