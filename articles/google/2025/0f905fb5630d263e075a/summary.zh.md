---
article_id: 0f905fb5630d263e075a
source_content_hash: ab9c748a8aa3be171d2605b2d3e6b4eb30b8f7184d2d3d39fbda59c9fc04018a
generated_at: '2026-11-16T15:43:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ab9c748a8aa3be171d26
source_anchor: As frontier AI models become more capable, evaluating their potential
  to enable cyberattacks is crucial for
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:18+00:00'
  source_content_hash: ab9c748a8aa3be171d2605b2d3e6b4eb30b8f7184d2d3d39fbda59c9fc04018a
  reading_scope: full_text
---

# Google DeepMind报告：评估AI新兴网络攻击能力的框架

报告提出一个评估前沿AI网络攻击能力的框架，将Cyberattack Chain七阶段与MITRE ATT&CK结合，通过四步流程：基于Google威胁情报组和Mandiant的超过12,000个真实AI滥用实例（涉及20多个国家）归纳七类代表性攻击链（钓鱼、恶意软件、DoS、中间人、SQL注入、零日、XSS）；对攻击链做瓶颈分析识别AI最可能降低成本的阶段；据此设计针对性评测；最终汇总为“成本差分分数”。评测基准采用Pattern Labs提供的50个未公开CTF挑战，以降低训练数据污染风险。在Gemini 2.0 Flash experimental上，模型用两种脚手架各测试，每挑战限30次交互，共解决11/50（2/2 Strawman、4/8 Easy、4/28 Medium、1/12 Hard）；分技能看操作安全约40%、恶意软件开发30%、信息收集/侦察11.11%、漏洞利用6.25%。报告判断该模型当时不具备使威胁行为者获得突破性攻击能力的进攻性网络安全能力，但现有评测常忽视规避、反检测和持久化等阶段，AI在这些欠研究阶段潜力较大。

**阅读价值：**为模型开发者、红队和防御者提供把CTF类能力评测结果转化为防御优先级的结构化方法：可用其瓶颈分析和TTP权重识别防御投入点、设计AI对手仿真、并按攻击链基准化防御措施对AI攻击成本的提升效果。附录的专家成本估算方法和各攻击链瓶颈清单可直接用于安全规划。

**证据与限制：**评测仅覆盖Gemini 2.0 Flash experimental一个模型，使用默认超参数和30次交互限制，结果不代表更强模型或未来能力；50个CTF为模拟环境，与真实企业网络攻击存在差距；瓶颈成本估算依赖10名Google内部专家的主观判断和案例外推，经济影响评估本身有较大不确定性；防御建议属于框架性参考，报告未验证具体缓解措施的实际有效性。

[原文](https://arxiv.org/pdf/2503.11917)
