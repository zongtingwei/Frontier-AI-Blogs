# OpenAI 面向医疗团队的 computer-use agent：评测结果与伙伴应用

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-16

博客介绍 OpenAI 面向医疗场景的 computer-use agent，可点击、输入并在 EHR、保险门户等应用间执行多步工作流。官方评测显示，GPT-6 Astra 在 325 项 EHR 收件箱任务中 99% 被评为安全，646 项评估中 93% 被评为 very/extremely helpful；在斯坦福 HealthAdminBench 上得分 94.3%，而成本更低 98% 的 GPT-6 Luna 得分 91.8%。博客还介绍与 CVS Health、Abridge、Cigna Healthcare、Ambience 等机构在授权申请、转诊、出院规划等场景的开发与试点。

### 用途

了解 computer-use agent 在医疗行政与临床工作流中的评测方法、成本数据（如每任务 8.5 美分）和部署方式；开发者可参考 OpenAI API 的 computer use 指南与 CVS 开源的 Agent Kit，机构可了解 HIPAA 合规、审批配置与审计日志等安全控制要点。

### 证据与限制

评测基于官方自报结果与合成患者数据演示；HealthAdminBench 为独立基准但临床安全性评定依赖评审者判断；合作机构案例为开发、试点或特定生产工作流，效果与可用性因机构而异，不能视为普遍临床疗效证据。

[原文](https://openai.com/index/advancing-computer-use-for-healthcare-teams)
