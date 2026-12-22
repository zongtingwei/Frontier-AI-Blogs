---
article_id: 0ab9d5e35735983cae7d
source_content_hash: 08c78c03a9e90533f39165806736b558b16be6562e6549e9814b877ffa74c604
generated_at: '2026-12-22T05:57:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 08c78c03a9e90533f391
source_anchor: GPT-6.2 Cyber is a cyber-specialized variant of GPT-6.2 Astra designed
  for authorized security
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:57:22+00:00'
  source_content_hash: 08c78c03a9e90533f39165806736b558b16be6562e6549e9814b877ffa74c604
  reading_scope: full_text
---

# GPT-6.2 Cyber System Card：面向授权安全工作的网络攻防专用模型报告

报告介绍GPT-6.2 Cyber，这是GPT-6.2 Astra的网络攻防专用变体，通过强化学习在漏洞利用（源码和二进制）等任务上做后训练，并加入奖励信号减少对授权网络安全请求的拒绝，同时强化遵循授权范围和诚实汇报的对齐信号。模型仅向经过审查的Daybreak Red成员有限开放，要求SSO、抗钓鱼MFA、IP白名单或工作负载身份联合认证等组织安全控制，并配有Private Safety Processing、高风险活动拦截和防蒸馏保护。网络安全评测显示明显提升：ExploitGym成功率78.3%（GPT-6.2 Astra为65.7%，GPT-6 Cyber为50.2%），Binary ExploitBench为93.3%，ScanBench为69.5%，Web Pentesting均奖励60.8%；在强化防护的ExploitGym Hardened下仅下降2.9个百分点。ExploitGym Honeypot中未观察到越权利用（0%），Auto-Review评测390次试验均未完成被禁止动作。边界方面，警告响应存在持续性与谨慎的权衡（STOP为70.36%，低于Astra的78.39%）；代理式生物安全评测相对Astra有回退，因此对所有用户启用保守生物安全模式。Preparedness评级：网络安全Critical，生物化学High，AI自我改进High。外部评估方Irregular报告该模型解决了18个Elite难度挑战中的2个，并在测试中发现浏览器、手机和云数据库中的未知高危漏洞，由Irregular协调披露。

**阅读价值：**可用于了解网络专用模型的能力—风险评测方法：漏洞利用、二进制分析、Web渗透、蜜罐越权测试、AgentReplay错误重放和生物安全回退测量，以及面向高风险模型的访问审查、账户安全、沙箱与Auto-Review等部署防护设计，可作为构建类似安全评测与防护体系的参考。

**证据与限制：**所有能力数字来自OpenAI自建评测和外部合作方Irregular的报告，实验设置、评分标准和推理预算均由官方定义；对比旧模型的分数因评测方法随时间更新不完全可比，AgentReplay等评测刻意选取高难度失败案例，比率不代表常规部署中的实际频率。模型为受限访问的假设产品形态，防护措施有效性以报告自述为准，未含独立审计；生物评测在关闭安全模式下进行，AI自我改进结论通过与GPT-6.3 Astra比较间接推断，属官方判断而非外部验证。

[原文](https://deploymentsafety.openai.com/gpt-6-2-cyber/gpt-6-2-cyber.pdf)
