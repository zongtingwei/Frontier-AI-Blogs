# Third Moment Research 用 OpenAI 模型运行 10,000 个长时间自主代理的案例

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-14

博客介绍 AI 实验室 Third Moment Research 如何用 Codex、GPT‑6 Astra、GPT‑6 Sol、GPT‑6.1 Sol 及 Daybreak 构建自我改进的代理系统，并发运行 10,000 个代理，单次自主研究持续 36–48 小时。文中举例：Codex 配合 GPT‑5.6 分析数千条模拟轨迹，通过缓存优化和内存打包将回测时间从约 3 小时降至约 3–5 分钟，减少 token 浪费和上下文污染。团队还用外层 harness 处理未完成任务的重试或升级人工审查，并用 Daybreak 在模拟启动前自动化渗透测试代理环境的安全性。

### 用途

了解长时自主代理系统的工程实践：如何用记录的模拟轨迹定位瓶颈、用外层 harness 管理未完成任务、按任务选择不同推理强度的模型，以及在大规模代理运行前自动化安全测试的流程设计。

### 证据与限制

回测加速倍数、token 用量及代理效果均为该公司自报数据，基于其量化金融场景，博客未提供第三方验证。GPT‑5.6、GPT‑6 系列等为博客发布时所用模型，扩展到数十万协作代理仅是规划目标。

[原文](https://openai.com/index/third-moment-research)
