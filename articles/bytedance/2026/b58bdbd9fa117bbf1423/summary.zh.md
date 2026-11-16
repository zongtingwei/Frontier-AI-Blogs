---
article_id: b58bdbd9fa117bbf1423
source_content_hash: 4967bc8fef38b64285f62517ec5287ae233153f6313d8eb94e98fdb46768536a
generated_at: '2026-11-16T15:42:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4967bc8fef38b64285f6
source_anchor: roughly 38,000 hours of agent interaction with the environment across
  134 real world tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:37+00:00'
  source_content_hash: 4967bc8fef38b64285f62517ec5287ae233153f6313d8eb94e98fdb46768536a
  reading_scope: full_text
---

# EdgeBench技术报告：测量智能体从真实环境学习的扩展律

报告介绍ByteDance Seed提出的EdgeBench，一个包含134个真实世界超长时程任务（覆盖科学/ML、软件工程、组合优化、专业知识工作、形式化数学、交互式游戏六大类）的评测套件，每个任务支持智能体至少12小时连续运行，并采用“工作容器+隐藏评判容器”的双循环反馈架构。基于约38,000小时的智能体交互（评测Claude Opus 4.8、GPT-5.5、GPT-5.4、GLM-5.1、DeepSeek-V4-Pro五个前沿模型），报告发现聚合学习曲线服从对数-sigmoid扩展律S(t)=Smax/(1+(tmid/t)^β)，全基准平均拟合R²达0.998；该形式在任务族、28小时/72小时更长时程下均稳定，且用前6.5小时可预测后续12小时表现。报告还提出前沿扩展理论解释该定律，并测得智能体环境学习速度大约每三个月翻倍。控制实验显示连续积累经验优于同等预算的独立重启（12小时43.0对36.1），1M上下文较200k带来持续多点优势。

**阅读价值：**可用于了解如何系统评测智能体在长时程环境中的“运行中学习”能力、构建隐藏评测+提交门控的双循环基准，以及借鉴其经验积累、上下文长度和harness续接机制（/goal、Ralph loop）的消融设计；公开的51个任务和评测框架可直接用于复现环境学习研究。

**证据与限制：**报告由ByteDance Seed自评，仅覆盖五个前沿模型和134个任务，长时程实验中28小时仅覆盖80任务、72小时仅18任务；GPT-5.4在实验后半段受API服务中断影响，部分任务单元有效运行少于三次；对数-sigmoid理论是充分机制而非普适定律，在任务图有瓶颈、中点分散或速度异质时可能失效；学习速度每三个月翻倍的结论基于2025年9月以来的模型发布窗口和固定18任务切片。

[原文](https://edge-bench.org/paper.pdf)
