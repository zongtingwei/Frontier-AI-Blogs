---
article_id: 4108575ec872080ed1d7
source_content_hash: 2b232bf088708e0233a1aa4187b6d9c5141cdf3e5bc5ffcf39cf25c896cdd6d4
generated_at: '2026-11-13T15:10:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2b232bf088708e0233a1
source_anchor: we have found that red teaming helps achieve four goals
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:32+00:00'
  source_content_hash: 2b232bf088708e0233a1aa4187b6d9c5141cdf3e5bc5ffcf39cf25c896cdd6d4
---

# OpenAI外部红队测试方法白皮书：设计流程与实践经验

报告系统描述OpenAI自2022年DALL-E 2发布以来开展外部红队测试的设计与实践。外部红队测试有四个目标：发现新风险（如GPT-4o语音会无意模仿用户声音）、压力测试缓解措施（如DALL-E中被发现的“视觉同义词”绕过防御）、引入领域专家知识（如科学家评估o1在生物实验协议与实验室安全方面的能力）以及提供独立评估。报告阐述红队活动的关键步骤：依威胁建模确定测试领域与红队人员构成（不同领域可含自然科学、网络安全、偏见与公平、CBRN风险等）、决定红队者可访问的模型版本（从无缓解措施的部署前模型到部署后系统各有优劣）、提供说明与接口（API、产品界面或专用反馈平台）、规范结果文档格式。红队发现可转化为自动化评估：如DALL-E 3以红队提示为种子、用GPT-4生成合成数据并训练分类器检验提示改写行为；GPT-4的Base64加密发现促成了相关量化评估。报告同时列出红队测试的局限：模型持续演进使发现可能过时、流程耗费资源、参与者心理伤害、信息危害、早期接触模型带来的不公平优势，以及人类判断模型风险所需知识门槛不断提高。

**阅读价值：**为计划开展AI红队测试的团队、评估设计者和政策制定者提供可操作参考：如何按威胁模型选择测试领域与人员构成、权衡不同模型访问级别的收益与风险、设计接口与文档规范，以及将人工红队发现转化为可复用自动化评估的具体路径（种子提示加规则或模型分类器）。附录A给出各测试领域的动机问题清单，可直接用于制定测试计划。

**证据与限制：**内容基于OpenAI自身实践与System Card披露，作者自述方法是演进的、并非风险评估的万能方案；红队发现针对特定时间点的模型版本，不一定反映更新后系统的状况；报告亦指出红队需配合外部设定的阈值与问责机制，不能替代基准、第三方评估或公共意见征询。

[原文](https://cdn.openai.com/papers/openais-approach-to-external-red-teaming.pdf)
