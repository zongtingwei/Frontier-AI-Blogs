---
article_id: 21e96d4f9b19988eb59b
source_content_hash: 976ce86d1df99c46083553a596b19544ff10d86a81137016d29cfa2f63fb3c79
generated_at: '2026-12-13T12:35:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 976ce86d1df99c460835
source_anchor: 832 accounts associated with malicious cyber activity over the course
  of one year
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:09+00:00'
  source_content_hash: 976ce86d1df99c46083553a596b19544ff10d86a81137016d29cfa2f63fb3c79
  reading_scope: full_text
---

# Anthropic LLM ATT&CK Navigator：AI 辅助网络威胁的实测地图分析

Anthropic 将 2025 年 3 月至 2026 年 3 月间因违反使用政策封禁的 832 个恶意账号的 13,873 条行为观察映射到 MITRE ATT&CK 框架（V18），覆盖全部 14 个战术和 482 项子技术，并提出 ARiES 风险评分（0–100）。研究发现中高风险行为者占比从半年内的 33% 升至 56%；最常见用途是恶意软件开发（T1587，69%）与规避检测，而横向移动等实战阶段技术仅占少数，却与最高风险评分强相关。博客还以 GTG-1002 间谍活动为例，指出区分最高风险者的关键不是技术数量而是用 Claude Code 和 MCP 服务器构建的自主编排脚手架，且现有 ATT&CK 框架尚未覆盖此类自主行为。

**阅读价值：**安全团队可参考 ARiES 三维评分（威胁、脆弱性、影响）思路和“横向移动是高风险标志”等发现，评估 AI 使能威胁行为者的风险；报告提供交互式 Navigator，可用于威胁情报映射和检测规则设计，并推动 ATT&CK 框架补充自主编排类别的讨论。

**证据与限制：**数据仅来自 Anthropic 平台封禁账号的内部总结，经匿名化处理，无法独立验证；样本是同期封禁账号的子集，不代表全部滥用行为。风险评分、技术复杂度相关系数（r=0.28、0.27）与风险占比变化均为 Anthropic 自建方法的自报结果；对攻击趋势的推断属观察性分析，受检测能力变化等混杂因素影响。

[原文](https://www.anthropic.com/research/attack-navigator)
