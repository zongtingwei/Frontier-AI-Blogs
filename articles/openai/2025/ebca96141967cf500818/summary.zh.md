---
article_id: ebca96141967cf500818
source_content_hash: a51abb0768d0168a08d8ad9b0fbbcac292635cf073cb7bef61c691fe77aaedf6
generated_at: '2026-11-13T15:07:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a51abb0768d0168a08d8
source_anchor: GPT-5 produced new, concrete steps in ongoing research across mathematics,
  physics, astronomy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:26+00:00'
  source_content_hash: a51abb0768d0168a08d8ad9b0fbbcac292635cf073cb7bef61c691fe77aaedf6
---

# GPT-5早期科学加速实验技术报告

该报告（2025年11月20日）汇集OpenAI内外研究者在数学、物理、天文、计算机科学、生物学和材料科学中使用GPT-5及GPT-5 Pro的案例研究，分四章：独立重新发现已知前沿结果（如凸优化步长条件从1/L改进到1.5/L、Kerr黑洞PDE的SL(2,R)李对称性重新推导）、深度文献检索（为10个Erdős问题定位已有解，包括识别Szemerédi、Pommerenke等旧文献）、人机协同（宇宙弦引力辐射功率谱解析积分、ICF热核燃烧传播的降阶模型与数值优化）、以及获得新结果（求解Erdős问题#848、在线算法竞争比下界提升至约1.11√d、树子图计数不等式、COLT开放问题的可辨识性证明），其中数学新结果均经人类作者仔细验证。报告同时记录模型的失败案例：冷启动时对黑洞对称性给出错误答案、在clique-avoiding codes问题上坚持错误论证并产生幻觉引用、需人工介入纠正数值设计错误。

**阅读价值：**为科研工作者提供与LLM协作的具体范式：如何通过热身提示（scaffolding）引导模型解决难题、用模型做跨学科文献检索、以及如何验证AI生成的证明和结果。各案例附对话链接，可直接参考提示写法和人机分工方式；生物案例展示了从流式细胞数据提取机制假设并设计后续湿实验的流程。

**证据与限制：**所有案例为精选的小规模实验，效果依赖专家高质量提示和人工验证，结果对提示措辞敏感、可复现性有限；模型会自信地犯错并幻觉引用来源（clique-avoiding codes案例中未标注Alon的既有证明，险些导致误判新颖性）。生物学部分为体外实验的机制解释和假设，免疫学结论未经正式同行评审发表验证；ICF案例为简化静态模型而非真实内爆模拟，作者自报的效率提升（如约1000倍压缩）属个人估计；Erdős问题的解决依赖论坛上van Doorn、Cambie等人的既有思路，AI贡献为其中关键一步。

[原文](https://cdn.openai.com/pdf/4a25f921-e4e0-479a-9b38-5367b47e8fd0/early-science-acceleration-experiments-with-gpt-5.pdf)
