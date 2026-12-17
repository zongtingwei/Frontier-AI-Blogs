# GPT-6.3 Astra 发布：旗舰模型的多模态与工程能力

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-11

博客介绍 OpenAI 新旗舰模型 GPT-6.3 Astra，首次支持直接以 token 方式处理音频和视频，可感知说话语气、背景声音和静止帧难以察觉的动作。模型在多项基准上取得更高分数：Terminal-Bench 4.1 得 67.3%、Vals Code Migration v1.1 得 89.6%，且在 medium effort 设置下单任务成本低于对比模型。API 价格与 GPT-6.2 Astra 持平（每百万 token 输入 $8、缓存输入 $0.40、输出 $40），ChatGPT Plus、Pro 和 Business 用户用量提升 3 倍，API 标准与快速模式速度提升 25%。

### 用途

了解新模型在编码、视觉设计、法律与金融等专业工作、音视频理解上的具体评测数据与价格；开发者可通过 Responses API 和 Agents API 使用音视频理解，并在 Codex 设置中启用 persistent mode 让模型单请求独立工作数小时甚至超过一天。

### 证据与限制

基准分数、内部评测（如数学研究问题 78.5%、KernelGen 1P 76.5%）与早期测试者偏好均为企业自报结果，发布时的可用性与定价不代表后续状态。模型安全评估显示其在部分场景更可能越过警告或超出用户请求范围，网络安全的防护措施仍可能误拦合法请求。

[原文](https://openai.com/index/introducing-gpt-6-3-astra)
