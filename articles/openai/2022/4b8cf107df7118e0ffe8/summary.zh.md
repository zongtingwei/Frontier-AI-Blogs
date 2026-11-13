---
article_id: 4b8cf107df7118e0ffe8
source_content_hash: fd6498271feb7055bde7fab011d3f9b983b8fb509fee89adff4a7a22e329051e
generated_at: '2026-11-13T15:42:53+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: fd6498271feb7055bde7
source_anchor: outputs from the 1.3B parameter InstructGPT model are preferred to
  outputs from the 175B GPT-3,
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:42:53+00:00'
  source_content_hash: fd6498271feb7055bde7fab011d3f9b983b8fb509fee89adff4a7a22e329051e
---

# InstructGPT：用人类反馈训练语言模型遵循指令

报告介绍 InstructGPT 的三阶段训练：先用人工示范对 GPT-3 进行监督微调，再用回答排序训练奖励模型，最后通过带 KL 惩罚的 PPO 优化回答，并在 PPO-ptx 中混入预训练梯度以缓解能力退化；三个阶段分别使用约1.3万、3.3万和3.1万条训练提示，奖励模型为60亿参数，评估结合未参与训练客户的提示、人工偏好判断和公开语言任务基准。官方报告，在所测提示分布上，13亿参数 InstructGPT 的回答比1750亿参数 GPT-3 更受偏好，1750亿参数版本相对原始及少样本提示 GPT-3 的偏好胜率分别为85±3%和71±4%（95%置信区间），封闭域任务的幻觉率从41%降至21%，TruthfulQA 人工评估也显示真实性与信息性改善。混入预训练梯度缓解但未完全消除阅读理解、翻译等任务的退化；毒性改善依赖尊重性提示，偏见基准未显示显著改善，模型仍会编造事实、接受错误前提或遵循有害指令，因此这些结果证明的是特定评估条件下的行为改善。

**阅读价值：**可作为设计指令微调流程的研究参考，具体借鉴人工示范、回答排序、奖励建模与预训练梯度混合的组合，并用用户分离的测试集同时检查偏好、幻觉、毒性和原有任务能力，避免仅凭单一基准判断改进。

**证据与限制：**数据几乎全为英语，约40名标注员及研究者的偏好不代表普遍人类价值，留出标注员也来自相同供应商；多数比较仅由一人标注。训练优先帮助用户，最终评估却优先真实性与无害性；跨语言和代码泛化主要由定性示例支持，毒性与偏见指标只是代理测量，不能据此认定真实部署安全。

[原文](https://arxiv.org/pdf/2203.02155)
