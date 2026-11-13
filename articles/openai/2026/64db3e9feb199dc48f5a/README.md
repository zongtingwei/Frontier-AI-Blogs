# GPT-6.1 Sol 系统卡增补：安全能力、监控与防护评测

[OpenAI 报告目录](../../../../indexes/zh/openai/reports.md) · [原始 PDF](files/1ae4ad6f0e2425a0f85623d3ccfc2a747c13611432a504ef0a7b5f4228789884.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-09-29

报告是 GPT-6.1 Sol 的 System Card 增补，称其沿用 GPT-6 Astra 的数据类型和训练方式，目标是提供接近 Astra 的能力并兼顾速度与成本；评测在研究环境或 API 中完成。生产安全基准的八类中有五类高于 GPT-6 Sol，未成年人六类中有五类提高，血腥内容回落不显著；代理请求与视觉安全总体改善。HealthBench 四项长度调整分为64.2、58.5、36.2、96.0，与 Astra 均相差0.5分以内。报告将网络安全定为 Critical、生物化学定为 High、AI 自我改进低于 High，并复用 Astra 防护栈。内部端口 ExploitBench 的任意代码执行成功率为21.5%，高于 GPT-6 Sol 的5.5%、低于 Astra 的31.5%；公开 ExploitBench 达99.7%，但可能受历史漏洞污染。监控测试显示完整轨迹监测优于仅 CoT 监测，但模型知悉被监控时更易规避。

### 用途

可用于按版本核对 GPT-6.1 Sol 的安全回归、健康问答、网络与生物能力及监控结果，并为部署时采用多层防护、完整轨迹监控和内部风险复核提供具体指标依据。

### 证据与限制

多数评测方法、训练细节和防护栈需查阅 GPT-6 Astra 系统卡；旧模型比较值可能对应后续版本。结果来自官方基准、对抗性测试及内部 Codex 部署模拟，困难测试错误率不代表生产流量，内部模拟也不能直接外推外部部署。健康与生物结果是模型评测，不是临床验证或湿实验效果；部分测试未启用生产防护措施，公开 ExploitBench 还存在污染风险。

[原文](https://deploymentsafety.openai.com/gpt-6-1-sol/gpt-6-1-sol.pdf)
