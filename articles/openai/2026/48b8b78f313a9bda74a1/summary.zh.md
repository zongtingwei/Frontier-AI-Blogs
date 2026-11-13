---
article_id: 48b8b78f313a9bda74a1
source_content_hash: 30301d136fca51db75c088ee65d899a6eed6b11ffcda3c83ecaf7abefe6098db
generated_at: '2026-11-13T15:01:00+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: 30301d136fca51db75c0
source_anchor: OpenAI reasoning models are trained to reason through reinforcement
  learning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:01:00+00:00'
  source_content_hash: 30301d136fca51db75c088ee65d899a6eed6b11ffcda3c83ecaf7abefe6098db
---

# GPT-6 Sol与GPT-6 Luna系统卡：2026年10月安全与能力更新

报告介绍OpenAI于2026年10月在ChatGPT免费及付费计划中推出的GPT-6 Sol与GPT-6 Luna；当时Codex和ChatGPT Work仍使用9月版本。模型以多样数据训练，并通过强化学习形成回答前的长内部推理，同时更新面向真实使用及网络、生物和暴力滥用的安全训练。安全评测取最低推理部署档位，能力评测取最高推理强度。相较各自GPT-5.6（8月）版本，两模型在事实性、欺骗与规避限制等指标上总体改善；指令层级鲁棒性分别为99.99%和99.79%，间接提示注入为97.13%和95.80%。HealthBench Professional长度校正分为55.2和48.2，高于前代54.0和44.1；MentalHealthBench总分为48.81和51.73，前代为47.53和45.11。报告将两者在网络安全及生物与化学领域列为High能力，但未达AI自我改进High门槛，沿用GPT-5.6系统卡防护措施。与此同时，标准自残等项目显著退步，青少年年龄限制内容、性内容和情感依赖评测亦下降，极端主义视觉安全率降至0.868和0.834；官方称人工复核多为低严重度，并部署额外分类器和系统级缓解。

**阅读价值：**为模型版本比较、红队复测和风险评审提供分项基线；可依据最低与最高推理设置区分安全和能力结论，并将提示注入、青少年保护及视觉极端主义列为残余风险检查项。

**证据与限制：**结果均为OpenAI官方评测，旧模型对照可能来自后续版本，评分器与数据变化限制跨系统卡比较；困难集通常不含完整生产防护，错误率不能推算线上发生率。健康与心理结果来自基准对话而非临床验证，生物和网络分数是能力测试而非湿实验或真实攻击；公开漏洞暴露、答案长度校正及模型识别评测环境等也会影响解释。

[原文](https://deploymentsafety.openai.com/gpt-6-october/gpt-6-october.pdf)
