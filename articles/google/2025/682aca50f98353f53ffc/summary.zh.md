---
article_id: 682aca50f98353f53ffc
source_content_hash: 668c7840f2312361b2791cb0024f3776a342b7b0d909d3698ddb855800d8ddef
generated_at: '2026-11-16T07:18:38+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 668c7840f2312361b279
source_anchor: AlphaEvolve verifies, runs and scores the proposed programs using automated
  evaluation metrics.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:18:38+00:00'
  source_content_hash: 668c7840f2312361b2791cb0024f3776a342b7b0d909d3698ddb855800d8ddef
  reading_scope: full_text
---

# AlphaEvolve：结合 Gemini 与自动评估的算法进化智能体

博客介绍了 AlphaEvolve：由 Gemini 模型提出程序，自动评估器验证、运行并评分，再通过进化框架持续改进算法。官方报告，其数据中心调度方案平均回收谷歌全球算力资源的0.7%，一项矩阵乘法内核优化提速23%，使 Gemini 训练时间减少1%。数学探索中，系统发现了用48次标量乘法完成4×4复数矩阵乘法的算法，并在超过50个开放问题的测试中，约20%的案例改进了此前最佳已知解。

**阅读价值：**可为具备自动验证和量化评分条件的算法搜索、计算内核优化及调度优化提供方法参考，展示如何将代码生成、评估反馈与进化搜索组成迭代流程。

**证据与限制：**效率收益属于谷歌特定系统中的官方报告，不能直接外推至其他硬件或工作负载；数学结果中的最佳已知解改进不等于完整解决开放问题。材料科学和药物发现仅为展望，文中未提供湿实验或临床验证；当时学术用户早期访问计划仍在筹备。

[原文](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms)
