---
article_id: a0db77b024e6281c55a1
source_content_hash: 6aff0b43a02ab855fb72bfaebdbfa4fca5f342bd8f76bfab8bc5e47b2c111469
generated_at: '2026-11-16T06:33:43+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6aff0b43a02ab855fb72
source_anchor: we ran a series of quantitative experiments, where we modified certain
  features and tracked
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T06:33:43+00:00'
  source_content_hash: 6aff0b43a02ab855fb72bfaebdbfa4fca5f342bd8f76bfab8bc5e47b2c111469
  reading_scope: full_text
---

# 评估 Claude 3 Sonnet 的特征转向：缓解社会偏见的案例研究

Anthropic 在 Claude 3 Sonnet 上对 29 个社会偏见相关特征做了定量特征转向实验，使用 BBQ、model-written evals、MMLU 和 PubMedQA 进行评测。结果显示转向因子在 (-5,5) 的“甜蜜区间”内不显著损害模型能力，但存在“off-target effects”（如“性别偏见意识”特征同时影响年龄偏见），并发现“中立性”和“多元视角”特征可在九个社会维度上降低偏见分数且能力损失较小。

**阅读价值：**帮助理解特征转向作为模型行为干预手段的定量效果、适用范围与风险，为可解释性研究和模型安全评估方法设计提供实证参考；文中的经验教训与未来方向（如 SAE 规模、电路研究、乘性/条件转向）对后续实验设计有借鉴意义。

**证据与限制：**结论基于 34M 参数 SAE、静态选择题评测和每题 10 次采样的噪声估计，特征仅覆盖数百万中的 29 个；特征标签由自动化方法生成，可能不准确；与提示工程对比仅是初步实验，发现属参考价值，不能直接外推到其他模型或部署场景。

[原文](https://www.anthropic.com/research/evaluating-feature-steering)
