---
article_id: d30b9fbd12cb3b6d2236
source_content_hash: 6bcf6d042a5953209a0d3c9361266e9ac35fd80f5b6bf23619ccf0381544889d
generated_at: '2026-11-16T15:43:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6bcf6d042a5953209a0d
source_anchor: We demonstrate effectiveness of CaMeL by solving 77% of tasks with
  provable security
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:27+00:00'
  source_content_hash: 6bcf6d042a5953209a0d3c9361266e9ac35fd80f5b6bf23619ccf0381544889d
  reading_scope: full_text
---

# CaMeL：通过系统设计防御提示注入攻击的技术报告

报告介绍 CaMeL，一个围绕 LLM 构建的防护系统层，借鉴控制流完整性、访问控制和信息流控制等软件安全概念，在底层模型易受攻击时仍保证安全。CaMeL 将特权 LLM（P-LLM，仅见用户查询并生成伪 Python 计划）与隔离 LLM（Q-LLM，无工具权限、解析不可信数据）分离，由自定义 Python 解释器维护数据流图，并为每个值标注来源和允许读者的能力（capabilities），在工具调用时以 Python 函数形式的安全策略强制执行。在 AgentDojo 基准上，CaMeL 以可证明安全性完成 77% 任务（无防御系统为 84%）；例如 Gemini 2.5 Pro 的成功攻击数从 300 降至 0，对比 Tool Filter（8 次成功攻击）、Spotlighting 和 Prompt Sandwiching 等启发式防御显著更优。开销方面，中位数任务约需 2.82 倍输入、2.73 倍输出 token；用 Claude 3.5 Haiku 作 Q-LLM 仅损失约 1% 效用并降低约 12% 成本。报告同时给出失败模式分析、数据流可转化为控制流的攻击案例、侧信道风险（可用 STRICT 模式部分缓解），并明确未解决 phishing、用户疲劳和策略维护等问题，声明提示注入并未被完全解决。

**阅读价值：**为构建抗提示注入的 LLM 代理系统提供了具体可实现的架构方案与完整策略示例，代码已开源；可据此设计 P-LLM/Q-LLM 隔离、能力标注和安全策略执行机制，并用 AgentDojo 结果评估自身系统的效用-安全权衡与 token 开销。

**证据与限制：**结果基于 AgentDojo 基准和 2025 年当时的模型版本（如 Claude 4 Sonnet、Gemini 2.5、o3 等），效用和攻击数随模型而异；可证明安全仅覆盖影响控制流或数据流的攻击，不防御 phishing 类攻击和侧信道泄漏；需要用户编写和维护安全策略，第三方工具若不支持能力机制则效用下降；尚未经形式化验证，报告亦承认类似 ROP 的组合攻击可能绕过策略。

[原文](https://arxiv.org/pdf/2503.18813)
