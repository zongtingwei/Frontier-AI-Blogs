---
article_id: 2e7eba5bb4dd0cee90d6
source_content_hash: f9e39e32c06afcbff587cad51a885cf5b2726636cd9fdb4f0dcc5ab63a7a43e1
generated_at: '2026-11-13T15:07:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f9e39e32c06afcbff587
source_anchor: prompting and mechanistic editing techniques fail to implant knowledge
  deeply
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:39+00:00'
  source_content_hash: f9e39e32c06afcbff587cad51a885cf5b2726636cd9fdb4f0dcc5ab63a7a43e1
---

# Believe It or Not：LLM 被植入事实的信念深度评估报告

报告提出“信念深度”框架，从三个维度衡量知识编辑植入 LLM 的事实是否像真实知识：泛化性（下游任务、因果推断、Fermi 估算）、鲁棒性（对抗系统提示、自我批判、多轮辩论、推理时算力扩展）和内部表征（线性探针与对抗性探针、SAE 分析）。实验以 Llama 3.3 70B Instruct 为主，植入 24 个分四类可信度（AKC、BKC、Subtle、Egregious）的合成事实，比较 prompting、AlphaEdit 机械编辑和 Synthetic Document Finetuning（SDF，40k 合成文档加 40k C4 网页文本做 LoRA 微调）。结果显示 prompting 和机械编辑无法深度植入：提示的信念在压力下崩溃，机械编辑难以形成连贯整合的信念；SDF 通常能植入可泛化、抗审查的信念，且对推理时算力扩展（最多 1200 思考 token）基本免疫。但 SDF 并非万能：与基础世界知识明显矛盾的事实（Egregious）脆弱，且对抗性探针可区分多数植入事实，仅最可信类别（全部 AKC 和 3/5 BKC）与真实知识线性不可分。附录还发现 SDF 会提高植入信息显著性，可用文档前缀掩码加预训练数据混合缓解；文档多样性和事实先验合理性是 SDF 成败的关键因素。

**阅读价值：**为知识编辑和 AI 安全研究提供可操作的信念深度评测方法（下游任务、Fermi 估算、多轮辩论、对抗性探针等），可用于检验知识编辑是否产生“真实”信念而非表面复述；附录中的 SDF 成败因素（文档多样性、事实可信度、显著性缓解策略）对设计和审计信念植入实验有直接参考价值。

**证据与限制：**结果基于 Llama 3.3 70B、Llama 3.1 8B、Qwen 等特定模型和 24 个合成事实，聚焦孤立事实信念，未覆盖大规模互联信念系统或规范性信念；LLM 判官评分存在主观性，探针可区分性不等于模型不信任该事实；报告自身指出 SDF 在未来更强模型上的效果仍需持续评估。

[原文](https://arxiv.org/pdf/2510.17941)
