# OpenAI 推出 Safety Bug Bounty 悬赏计划

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-25

OpenAI 官方宣布推出公开的 Safety Bug Bounty 计划，聚焦识别其产品中的 AI 滥用与安全风险，作为原有 Security Bug Bounty 计划的补充。计划覆盖三大类场景：代理（Agent）相关风险包括第三方提示注入和数据外泄（需至少 50% 可复现）、代理产品在 OpenAI 网站上大规模执行被禁止操作、以及 MCP 测试须遵守第三方服务条款；模型生成泄露与推理相关的 OpenAI 专有信息；账户与平台完整性漏洞，如绕过反自动化控制、操纵账户信任信号、规避限制或封禁等。提交由 OpenAI 的 Safety 和 Security Bug Bounty 团队分诊，并可能根据范围在两个计划间转派。越狱（jailbreaks）不在此计划范围内，官方会不定期针对特定危害类型（如 ChatGPT Agent 和 GPT-5 的 Biorisk 内容）开展私下悬赏活动；未产生可证明安全或滥用影响的一般内容策略绕过（如粗鲁语言或搜索引擎易查到的信息）也不在范围内。

### 用途

帮助安全研究者了解该悬赏计划的受理范围、可提交的具体场景（如提示注入、数据外泄、账户完整性绕过）以及明确的排除项（如越狱、无实质影响的内容策略绕过），从而判断哪些发现值得提交、应提交到哪个计划。

### 证据与限制

该计划聚焦博客列出的 AI 特定安全场景；超出范围的发现仅在造成直接用户伤害且有可行修复步骤时个案考虑；越狱类问题和一般内容策略绕过明确不在受理范围内；特定危害类型（如 Biorisk）通过另行申请的私下活动进行。

[原文](https://openai.com/index/safety-bug-bounty)
