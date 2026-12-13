---
article_id: 8243dc3d3ead4c1cf3e3
source_content_hash: 25634e63f04f021cebb148be7ddd62c32219b11029dcb108bada99397aaad70d
generated_at: '2026-12-13T12:37:55+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 25634e63f04f021cebb1
source_anchor: Using the equivalent compute of 256 independent samples, a learned
  scoring model, and a maximum 64k-token thinking budget
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:55+00:00'
  source_content_hash: 25634e63f04f021cebb148be7ddd62c32219b11029dcb108bada99397aaad70d
  reading_scope: full_text
---

# Claude 3.7 Sonnet 扩展思考模式与可视化思维链介绍

博客介绍 Claude 3.7 Sonnet 的扩展思考模式：用户可开关该模式或设置思考预算，让同一模型对复杂问题投入更多计算。官方展示了可视化思维过程用于信任、对齐研究和观察推理，并在 OSWorld 计算机操作评测和 Pokémon Red 游戏任务中报告了相对前代模型的能力提升。在 GPQA 评测上，使用 256 独立样本、学习型评分模型和最多 64k 思考 token 的并行测试时计算扩展达到 84.8%（物理子项 96.5%）。安全方面，红队评估确认维持 ASL-2 标准，CBRN 相关受控研究中模型辅助参与者有性能提升但所有尝试均出现关键性失败；提示注入攻击防御率从 74% 提升至 88%。

**阅读价值：**了解扩展思考模式与思考预算的实际用法、可视化思维链在信任核查与对齐研究中的作用，以及并行测试时计算扩展在 GPQA 等评测上的量化效果；对构建代理型应用和评估思考型模型有具体参考价值。

**证据与限制：**数据为 Anthropic 官方自报评测结果，GPQA 并行扩展方法尚未在已部署模型中提供。官方明确指出思维过程的忠实性有限——模型常基于未在思考中明说的因素做决策，因此不能仅凭监控思维链判断模型安全性；可视化思维链仅为研究预览，未来版本可能不再展示。Pokémon 和 OSWorld 表现不直接等同于真实任务能力。

[原文](https://www.anthropic.com/news/visible-extended-thinking)
