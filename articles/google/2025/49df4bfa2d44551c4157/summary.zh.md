---
article_id: 49df4bfa2d44551c4157
source_content_hash: de875c40aae49dc6bc197ce4731770e56b338ada77f52dcb039a785bf229ce4a
generated_at: '2026-11-16T15:43:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: de875c40aae49dc6bc19
source_anchor: The Framework is exploratory and based on early research. We may change
  our approach
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:00+00:00'
  source_content_hash: de875c40aae49dc6bc197ce4731770e56b338ada77f52dcb039a785bf229ce4a
  reading_scope: full_text
---

# Google DeepMind《前沿安全框架》2.0版技术报告：关键能力级别与缓解协议

报告介绍Google DeepMind于2025年2月4日发布的Frontier Safety Framework 2.0，这是针对前沿模型可能带来严重风险的协议体系。框架围绕“关键能力级别（CCL）”构建：为滥用风险在CBRN（化学、生物、放射、核）、网络攻击、机器学习研发三类领域定义CCL，例如“可显著加速AI研发（相对2020-2024速率约2倍）”对应RAND SL 3安全级别，“能以竞争成本完全自动化AI研发流程”对应RAND SL 4；对欺骗性对齐风险定义两个工具性推理级别，第一级以对模型显式推理（如思维链）的自动监控为缓解手段。缓解分为两类：防止模型权重被窃取的安全缓解和部署缓解（安全微调、滥用过滤检测、安全案例审查流程），并设有预警评估与警报阈值机制，治理由AGI Safety Council等机构审查。

**阅读价值：**可用于了解前沿AI实验室如何系统化定义能力阈值、设计评估触发机制和分级安全缓解方案，为对比各机构安全框架（如Anthropic RSP、OpenAI Preparedness）、研究安全案例与控制评估实践、或制定企业AI风险管理政策提供具体参考。

**证据与限制：**报告明确说明框架是探索性的、基于早期研究，CCL是否对应真实世界伤害并不确定，且缓解措施需全行业共同采用才有效，单一组织采用的社会价值有限。第二级工具性推理CCL的缓解方法仍在研究中；欺骗性对齐的评估依赖思维链可监控等假设。文中安全级别与缓解方案为推荐性基线，可能随经验调整，不构成实证验证的风险量化结论。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf)
