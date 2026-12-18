---
article_id: a8e215d1c3fca63aee0f
source_content_hash: 1bff88391fa307f4a4df0c1c770b38bab6a6a386afd3f0cdc9cc7a56a4d08240
generated_at: '2026-12-18T01:55:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1bff88391fa307f4a4df
source_anchor: the team put data in a database and connected the models to it
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:55:29+00:00'
  source_content_hash: 1bff88391fa307f4a4df0c1c770b38bab6a6a386afd3f0cdc9cc7a56a4d08240
  reading_scope: full_text
---

# Franklin Templeton 介绍用 OpenAI 工具支持投资研究的实践

博客介绍 Franklin Templeton 以股票研究为起点，用 Codex 等工具为基金经理开发工作流，用于比较不同研究观点并审视投资想法背后的风险。团队发现仅把模型连到数据库效果不佳，加入代理和语义层后才形成其所称的“互联智能层”，把研究、风险、合规与交易等多视角输入汇总给基金经理。其设计还刻意避免个性化推荐造成观点收窄，并要求 AI 突出投资风险分析。

**阅读价值：**可了解资产管理机构构建投资研究 AI 工作流的具体做法：先建语义层与代理、按角色定制工作流、通过黑客松和实操实验室推广工具、以安全审查与数据管控推进到生产级，这些流程经验可为类似团队参考。

**证据与限制：**内容为 Franklin Templeton 对其工作流程的官方自述，属企业应用介绍，未给出量化效果数据或独立验证；所述功能为当时在建设中的设想与经验，不代表工具今天仍然可用。

[原文](https://openai.com/index/franklin-templeton)
