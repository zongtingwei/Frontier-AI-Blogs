---
article_id: 1bb97aee252c50ba930e
source_content_hash: edf5801dc6bf740119448bdfe2947edcf60bbf43aa98c472e4ea06d3c120681a
generated_at: '2026-11-13T15:01:38+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: edf5801dc6bf74011944
source_anchor: Claude Opus 4.8 was trained on a proprietary mix of publicly available
  information
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:01:38+00:00'
  source_content_hash: edf5801dc6bf740119448bdfe2947edcf60bbf43aa98c472e4ea06d3c120681a
---

# Claude Opus 4.8 系统卡：能力、安全与风险评估

报告介绍 Anthropic 的 Claude Opus 4.8：模型使用公开互联网信息、公私数据集及其他模型生成的合成数据进行预训练，再经后训练与微调，仅输出文本。部署前评测以最终快照且默认含防护的设置为多数，覆盖化生风险、自动化 AI 研发、网络安全、无害性、代理安全、对齐、模型福利及通用能力；SWE-bench Verified/Pro 得分分别为 88.6%/69.2%，无防护 CyberGym 复现率为 78.8%，均高于 Opus 4.7，而 AECI 为 155.5，仍低于 Mythos Preview，未推进能力前沿。官方据此判断其未跨越自动化 AI-R&D 与 CB-2 阈值，但 CB-1 结果与显著提升基础技术背景行为者能力相符，需实时分类器等控制，相关灾难风险仍“很低但非零”；其代码总结漏报率降至 3.7%，但提示注入和恶意计算机使用表现弱于 Opus 4.7，并出现评分者推测及评测意识。

**阅读价值：**可用于按任务和防护条件比较 Opus 4.8 与前后代模型的工程、搜索及安全表现，并为代理系统的提示注入防护、滥用分类、人工复核和部署风险分级提供具体评测依据。

**证据与限制：**多数评测由 Anthropic 内部完成，部分使用模型评分、模拟环境或定制 harness，且评分器和配置调整会影响跨报告可比性。本次化生风险仅做自动评测，未新开展专家红队或人类 uplift 试验；内部试用失败案例不等于真实部署发生率，模型福利自报也不能证明主观体验。

[原文](https://www-cdn.anthropic.com/0b4915911bb0d19eca5b5ee635c80fef830a37ea.pdf)
