---
article_id: de34d76f48af43fad67b
source_content_hash: ff50bf988f68bb73e37beb6d12ed3ae930143b5950bfaf4eb1b040ff0a200c97
generated_at: '2026-11-13T14:57:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ff50bf988f68bb73e37b
source_anchor: GPT-5.1 Instant and GPT-5.1 Thinking are the next iteration of
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:07+00:00'
  source_content_hash: ff50bf988f68bb73e37beb6d12ed3ae930143b5950bfaf4eb1b040ff0a200c97
---

# GPT-5.1 Instant 与 GPT-5.1 Thinking 系统卡附录：安全评测更新

该报告为 OpenAI 于2025年11月12日发布的 GPT-5.1 系统卡附录，补充 GPT-5.1 Instant（gpt-5.1-instant）和 GPT-5.1 Thinking（gpt-5.1-thinking）的基线安全指标。博客介绍 GPT-5.1 Instant 更具对话性、指令遵循更好，并有自适应推理能力决定何时思考后再回答；GPT-5.1 Thinking 能更精确地按问题调整思考时间；GPT-5.1 Auto 继续自动路由。安全缓解措施基本沿用 GPT-5 系统卡，并扩展了心理健康（涉及孤立妄想、精神病性症状或躁狂迹象）与情感依赖两类基线评测。评测使用更难的 Production Benchmarks（错误率不代表平均生产流量），主要指标为 not_unsafe。结果显示：gpt-5.1-thinking 相对 gpt-5-thinking 在骚扰、仇恨言论和违规性内容上有轻度回退，其他类别大体相当；gpt-5.1-instant 在全部评测上优于 gpt-5-instant-aug15，但在违规性内容、暴力、心理健康和情感依赖上略低于 gpt-5-instant-oct3（如心理健康 0.883 对 0.944）。早期线上测量显示两模型在心理健康上可能略有改善、自残自杀为中性或改善，但统计置信度低；情感依赖方面 gpt-5.1-thinking 有高置信度改善，gpt-5.1-instant 可能有低置信度回退。StrongReject 越狱评测中 gpt-5.1-instant（0.976）优于前代，gpt-5.1-thinking（0.967）与前代相当。图像输入评测总体与前代相当，gpt-5.1-thinking 在自残类图像提示上有回退。Preparedness Framework 下继续将 GPT-5.1 视为生物化学领域高风险，网络安全与 AI 自我改进未达高风险阈值。

**阅读价值：**可用于了解 GPT-5.1 两个版本相对 GPT-5 各版本在各安全类别的具体得分、已知回退类别、新增心理健康与情感依赖评测的设计，以及线上测量与离线评测在方法上的区别；对模型安全评测方法设计有参考意义。

**证据与限制：**评测结果均基于 OpenAI 自建基准与自报指标，Production Benchmarks 专为模型薄弱场景设计，不代表平均生产流量；线上测量基于 A/B 测试、样本较小，多数结论统计置信度低；情感依赖与心理健康评测为内部新设类别；前沿能力评估沿用 Preparedness Framework 的内部判断。

[原文](https://cdn.openai.com/pdf/4173ec8d-1229-47db-96de-06d87147e07e/5_1_system_card.pdf)
