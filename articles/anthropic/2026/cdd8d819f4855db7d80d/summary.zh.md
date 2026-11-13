---
article_id: cdd8d819f4855db7d80d
source_content_hash: 6caf233da4eb39ea1ea8a30d123be13e3bca4715447bffda0d1ef17fae53895a
generated_at: '2026-11-13T06:15:58+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 80cdafb98b3990
source_anchor: Fable still falls back to Opus 5 for requests we consider dual-use
validation: schema, Chinese text, exact source anchor, source version
---

# 改进 Fable 5 的生物学安全防护

文章介绍 Fable 5 生物学安全分类器的更新：通过重写判定规则、征求专家意见并重新训练，减少正常健康、教育和临床问题触发降级到 Opus 5 的情况。官方测试称，更新使各产品界面的生物学相关降级约减少 85%；但病毒学、毒理学和分子设计等被认定具有双重用途的请求仍会降级，当时模型仍不能用于专业生物研究及药物开发。

**阅读价值：**帮助用户理解模型降级与安全分类器的关系，也为研究访问治理提供参考：细化良性任务边界，同时为高风险能力探索可信访问渠道。

**证据与限制：**85% 衡量的是生物学相关降级减少幅度，不代表准确率或安全性提高同等幅度；文中未给出详细测试样本和漏检指标，并承认误报仍会存在。

[原文](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards)
