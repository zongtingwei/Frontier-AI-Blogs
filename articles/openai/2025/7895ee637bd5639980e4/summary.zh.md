---
article_id: 7895ee637bd5639980e4
source_content_hash: 765a0bd1a60bd8f82c5ca447880bbb7f1ad853d7962cc72bf1e0b57f9b63c26d
generated_at: '2026-11-13T15:01:41+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: 765a0bd1a60bd8f82c5c
source_anchor: trained to reason from a provided policy in order to label content
  under that policy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:01:41+00:00'
  source_content_hash: 765a0bd1a60bd8f82c5ca447880bbb7f1ad853d7962cc72bf1e0b57f9b63c26d
---

# gpt-oss-safeguard 模型性能与基线评测报告

报告介绍 gpt-oss-safeguard-120b 与 20b：二者由 gpt-oss 对应模型后训练，依据输入政策推理并标注内容，属于纯文本开放权重模型，支持完整 CoT、低/中/高推理强度和结构化输出；训练未加入额外生物或网络安全数据。内部多政策分类要求所有标签与金标准完全一致，120b/20b 准确率分别为46.3%/43.6%，高于 gpt-5-thinking 的43.2%和 gpt-oss 的32.5%/32.1%，低于内部 Safety Reasoner 的52.2%。在2022 OpenAI审核集上两者F1均为82.9%，ToxicChat上为79.3%/79.9%，后者略逊于 Safety Reasoner 和 gpt-5-thinking。14语种 MMMLU 聊天测试显示其与基础模型总体相当，但不代表政策分类能力。直接聊天安全测试整体接近 gpt-oss，部分生产场景及指令层级指标退化；BBQ两项准确率提升，事实问答幻觉表现大致相近。

**阅读价值：**为按自定义政策开展内容分类、选择120b或20b及设计审核流水线提供量化基线；也可用于比较通用推理模型与专用审核方案，并识别推理成本、越狱、指令层级、幻觉和偏差等部署风险。

**证据与限制：**结果由 OpenAI 报告，内部测试集与政策细节无法仅从表中复核；多政策任务绝对准确率不高，专用标注分类器仍可能更优，推理耗时和算力也限制全量扩展。多语言、聊天安全、幻觉与偏差评测不直接衡量政策分类表现，聊天并非报告推荐用途；未受约束的 CoT 可能包含幻觉，部分指令层级结果退化且原因尚不明确。

[原文](https://cdn.openai.com/pdf/08b7dee4-8bc6-4955-a219-7793fb69090c/Technical_report__Research_Preview_of_gpt_oss_safeguard.pdf)
