---
article_id: 0a1a9915f1bf1a416043
source_content_hash: d3418934de59497ae1db5d622023212b27b31a8fa10bd1006af1f2359b0c5427
generated_at: '2026-12-13T12:33:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d3418934de59497ae1db
source_anchor: Claude did this effortlessly. I was surprised when it reproduced the
  results from my paper in around 20 minutes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:38+00:00'
  source_content_hash: d3418934de59497ae1db5d622023212b27b31a8fa10bd1006af1f2359b0c5427
  reading_scope: full_text
---

# Claude-shaped science：用 BootLoops 工具链在多学科中寻找并解决适合 AI 的问题

博客介绍一位物理学者将 Claude（文中提及 Claude Opus 4.5 与 2026 年夏发布的 Claude Fable 5）用于科研的实践：构建开源的 BootLoops 工具链作为 LLM 的“挽具”，先在散射振幅的半数值 bootstrap 中复现已知结果并完成 30 个 Feynman 积分（15 个复现、15 个首次计算），随后在生态学、群体遗传学、语言学、经济学等领域寻找“Claude-shaped”问题。作者强调需专家把关与人工纠偏，如与生态学家合作修正中性理论模型、在 1000 Genomes 数据中分析 57 亿对邻近突变找到基因转换证据。

**阅读价值：**为想在科研中使用智能体 AI 的研究者提供具体方法论：按模型优势选题、用开源挽具扩展工具、引入领域专家验证，并总结了六类常见失败模式及应对建议；BootLoops 已开源，可用于各类定量科学问题。

**证据与限制：**结果多为作者自述，多数项目仍在验证与探索中，如文中称各项目“正在进行进一步的探索和验证”；跨领域判断依赖专家反馈；计算与 token 开销高；博客观点属于个人经验，不代表一般性结论，也未涉及湿实验或临床验证。

[原文](https://www.anthropic.com/research/claude-shaped-science)
