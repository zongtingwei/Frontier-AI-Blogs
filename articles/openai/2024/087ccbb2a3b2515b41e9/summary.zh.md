---
article_id: 087ccbb2a3b2515b41e9
source_content_hash: a5067e0b5bd5e0301daeabb392785ca4f7ce1a6cad2b3268105ce204fc6f9571
generated_at: '2026-11-13T15:35:08+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: a5067e0b5bd5e0301dae
source_anchor: They are trained or prompted to accept a (question, answer) pair as
  input.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:35:08+00:00'
  source_content_hash: a5067e0b5bd5e0301daeabb392785ca4f7ce1a6cad2b3268105ce204fc6f9571
---

# CriticGPT：用大语言模型辅助人工发现代码错误

报告研究如何提高人类对模型输出的评估能力：基于 GPT-4 系列模型训练 CriticGPT，输入问题与回答，输出引用具体代码片段的批评意见；训练主要使用承包评审员人为植入隐蔽错误的数据，通过人工偏好训练奖励模型并进行 PPO 优化，再以强制采样束搜索（FSBS）调节问题覆盖度与虚构错误之间的权衡。评估区分人为植入错误和自然产生、已被人工发现的错误，并盲评错误检出、全面性、幻觉、吹毛求疵及总体帮助程度；在后一类数据上，CriticGPT 相对人工批评的偏好胜率为62.8%，人机协作比单独人工更全面，且比单独模型更少虚构问题。对于原先被标为“无瑕疵”、随后被模型批评指出问题的通用回答，人工复核中24%被明显下调评分，另一次不提供批评的复核实验对应比例为6%；这些结果支持辅助审核的潜力，但报告没有直接验证采用该流程训练出的最终模型是否更好或更安全。

**阅读价值：**为代码审核和 RLHF 标注设计提供方法参考：用明确的参考错误提高评审一致性，分别衡量检出能力与虚构问题，并通过推理时搜索和人工复核选择合适的权衡。

**证据与限制：**评估主要涉及较短的 Python 代码片段，不支持多文件或仓库导航；人为植入错误与自然错误的分布不同，人工基线也不代表最强专家。模型仍有较高误报率，早期模型在竞赛代码正确性判断实验中未显著帮助人工；数据未公开，最终 RLHF 收益尚未验证。

[原文](https://arxiv.org/pdf/2407.00215)
