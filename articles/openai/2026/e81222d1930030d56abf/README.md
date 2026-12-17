# Mozilla 用 GPT‑6 Cyber 三周发现 146 个 Firefox 漏洞

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-11

博客介绍 Mozilla 用 GPT‑6 Cyber 搭建 agentic 工作流，在约三周的现网代码测试中发现 146 个 Firefox 漏洞，其中 17 个高危。流程以 Python 封装 Codex SDK 编排，每个目标在独立虚拟机中运行，发现必须通过确定性检查（如崩溃测试用例），再由第二个 agent 校验有效性并按 Mozilla 威胁模型评级，最终由工程师复核并提交修复。Mozilla 还用 GPT‑6 Cyber 做变体扫描，一次以 2023 年已修复高危漏洞衍生的 198 个目标发现 14 个新漏洞，其中 3 个高危。

### 用途

可了解如何将 LLM agent 与现有 fuzzing 工具、威胁模型文档和双环节校验结合，降低误报率并产出可复现测试用例与补丁建议；也可参考其用工程师反馈（Bugzilla、Slack、代码评审）持续改进 agent 指令的闭环做法。

### 证据与限制

数据来自 Mozilla 与 OpenAI 的客户案例自报，包括 2026 年发现和修复数量约为 2025 年八倍等说法，未经第三方验证；漏洞发现依赖 Mozilla 的工具链与威胁模型，结论不必然适用于其他代码库；修复效果与 Pwn2Own 2026 结果均为官方报告。

[原文](https://openai.com/business/customer-stories/mozilla-firefox-security)
