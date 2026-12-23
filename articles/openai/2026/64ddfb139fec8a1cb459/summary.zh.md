---
article_id: 64ddfb139fec8a1cb459
source_content_hash: 9396bf2be8bf64faa6c0e1c088f3f02b247797e3f0842adef5b38b799edfdde7
generated_at: '2026-12-23T01:39:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9396bf2be8bf64faa6c0
source_anchor: In blinded comparisons, human experts preferred distributed-agent reports
  over single-agent reports 75% of the time.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:49+00:00'
  source_content_hash: 9396bf2be8bf64faa6c0e1c088f3f02b247797e3f0842adef5b38b799edfdde7
  reading_scope: full_text
---

# OpenAI、PerturbAI 与 Scripps 用数千个 AI 代理并行分析小鼠全脑 CRISPR 数据

博客介绍 OpenAI、PerturbAI 和 Scripps Research 将分析任务分配给数千个由 GPT‑Rosalind 驱动的 AI 代理，在 32 分钟内分析数百万小鼠脑细胞的全脑 CRISPR 图谱数据。每个代理负责一个基因扰动，结合文献搜索生成报告，汇总为连接基因、细胞效应与文献的 reasoning atlas，已在 GitHub 公开。团队估计同等人工分析需数月至一年；代理复现了人类分析结果，并发现 Tsc1 与 Tsc2 在小脑中的差异效应、以及 Dctn1 扰动与胆固醇合成基因上调之间的潜在联系等线索。

**阅读价值：**研究人员可访问公开的 reasoning atlas，比较相关基因、查看代理提出的可检验假设（如 DCTN1 与神经元内胆固醇分布的问题），为后续湿实验选择优先方向；也可参考分布式多代理相对于单代理的文献覆盖差异（最大负载下引用超过 700 篇对 11 篇）来设计类似的大规模数据分析流程。

**证据与限制：**结论基于小鼠全脑 CRISPR 图谱数据与代理对文献的解读，发现的生物学联系（如胆固醇调节与神经退行性变）仅为待验证假设，尚无湿实验或临床验证；时间节省为研究团队的估计；专家偏好评估基于盲法对比，75% 的偏好数据来自博客自报结果。

[原文](https://openai.com/index/scaling-ai-research-for-complex-biological-data)
