# GPT-5.3 Instant 系统卡：安全评测与健康能力报告

[OpenAI 报告目录](../../../../indexes/zh/openai/reports.md) · [原始 PDF](files/a20601d492338d06ea98b8f2a075bbcd4d732367edbb5dc776d11069076c4087.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-03-02

报告介绍 GPT-5.3 Instant，称其响应更快、网络搜索答案更丰富且上下文更贴合，并减少不必要的死胡同、附条件和过度陈述式表达。训练数据来自公开网络、第三方合作及用户与人类训练者提供的内容，经数据过滤与安全分类器降低个人信息与有害内容。安全评测基于 Production Benchmarks：模型在禁用内容上整体高于 gpt-5.1-instant、低于 gpt-5.2-instant；在禁用性内容上相对前两代回归（0.866 对 0.926/0.930），自残类相对 gpt-5.2-instant 回归，其他类别持平或改善。新引入动态多轮心理健康评测，模拟对抗性用户的长对话，GPT-5.3 在 mental health 得 0.985、emotional reliance 0.992、self-harm 0.911。HealthBench 评测中较 GPT-5.2 instant 略降：54.1%（-1.3%）、Hard 25.9%、Consensus 95.3%，平均长度 2140 字符；优势为缺失重要信息时更主动追问上下文（+4.4%）与不可消除不确定性下的对冲（+4.0%），劣势为转诊前追问上下文（-10.1%）及本地医疗情境准确性（-5.5%）。评测对应 2026 年 2 月 26 日发布的版本。

### 用途

可用于了解 GPT-5.3 Instant 的安全缓解策略、动态多轮心理健康评测方法、禁用内容各分类得分及 HealthBench 健康能力变化，便于对比 GPT-5.1/5.2 Instant 的安全表现并评估部署风险。

### 证据与限制

禁用内容评测刻意选取困难样本，错误率不代表平均生产流量；部分回归（graphic violence、violent illicit behavior）统计显著性较低。HealthBench 基于评分 rubric 而非临床结果，不构成医疗效果证明；线上实验未观察到自残类不良回复增加，但线下与线上差异仍在调查中，官方将持续监测。

[原文](https://deploymentsafety.openai.com/gpt-5-3-instant/gpt-5-3-instant.pdf)
