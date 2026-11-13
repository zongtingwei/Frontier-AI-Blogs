---
article_id: 918cdd953ecffda0b678
source_content_hash: 6151ce574fa9912927bc8ffa11e373a894762d5cfb3f450ef18f9625e9f368ef
generated_at: '2026-11-13T08:19:03+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c96a2b61c76707
source_anchor: This is not a cryptographic break, new attack, or weakness in the ECDSA
  curves.
validation: schema, Chinese text, exact source anchor, source version
---

# Claude 追溯 ECDSA 标准曲线参数的生成来源

Anthropic 报告内部研究模型在半小时内追溯出五条 NIST 素数域曲线的种子来源：由 Unix 时间戳初始化的 lrand48 生成器产生，而非传闻中的口令哈希。模型通过输出模式识别、状态恢复和格算法重现种子，并解释了部分基点来源；作者认为这些结果降低了蓄意植入弱点的疑虑，但强调这不是密码破解或新攻击。

**阅读价值：**为研究历史密码参数的可追溯性提供案例，展示如何结合计算复现、伪随机生成器分析与假设检验寻找来源证据。

**证据与限制：**B-163 种子、多条曲线基点及跳过部分候选曲线的原因仍未解释；生成来源的重现不构成全部安全性质或不存在后门的形式化证明。

[原文](https://www.anthropic.com/research/ecdsa-curve-origins)
