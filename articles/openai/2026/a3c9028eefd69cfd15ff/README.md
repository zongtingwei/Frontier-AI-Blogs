# Clay 客户案例：用 Codex 与 ChatGPT 插件辅助销售团队研究商机

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-24

博客介绍 Clay 通过 Codex 和 ChatGPT 插件让销售团队研究客户与商机、创建并运行 go-to-market 工作流。Clay 使用 GPT-6 Sol 作为主要模型，GPT-6 Astra 处理更难任务，GPT-6 Luna 用于成本敏感工作，经 Responses API 以同一接口调用不同价位的模型。Claygent 的研究、资质审核、数据充实与信号检测均由 OpenAI 模型驱动，官方引用工程师 Jeff 关于 GPT-6 Astra 写代码、跑测试并上传到 PR 的描述。

### 用途

了解销售场景中按任务匹配模型智能与成本的做法，以及如何将客户数据接入销售代表已在使用的 ChatGPT 和 Codex 工作环境；对设计多模型分层调用与研究型代理有参考价值。

### 证据与限制

内容来自 OpenAI 官方客户故事，效果表述（如插件成功、模型直觉好）均为企业自报，无独立评测数据；文中提到的 GPT-Live-1 与 Decisions API 用法属于 Clay 的规划方向，尚未报告实际结果。

[原文](https://openai.com/business/customer-stories/clay-plugins-openai)
