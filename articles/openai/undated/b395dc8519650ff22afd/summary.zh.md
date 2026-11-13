---
article_id: b395dc8519650ff22afd
source_content_hash: 0ed1827c3da7028c322df0686e57060d5038f93827d8af46bb8b5b3a1010942f
generated_at: '2026-11-13T15:09:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0ed1827c3da7028c322d
source_anchor: achieve a 40% reduction in the specific cost ($/g protein) of CFPS
  relative to the state of the art
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:32+00:00'
  source_content_hash: 0ed1827c3da7028c322df0686e57060d5038f93827d8af46bb8b5b3a1010942f
---

# GPT-5驱动的自主实验室优化无细胞蛋白合成成本与产量技术报告

该技术报告介绍Ginkgo Bioworks与OpenAI合作的自主实验室系统：GPT-5负责实验设计、数据分析、解释和新假设生成，实验在Ginkgo基于RAC自动化平台的云实验室执行，人类干预主要限于试剂耗材准备与装卸。系统用Pydantic schema校验GPT-5设计的实验方案，并通过Catalyst软件转换为多仪器工作流。目标是最小化大肠杆菌无细胞蛋白合成（CFPS）生产sfGFP的比成本（$/g蛋白）。六个月内完成六轮迭代，共480块384孔板、29,527个独特反应组合（总计逾36,000个反应、近150,000个数据点），最终在2 mL管中实现sfGFP比成本$422/g，较Olsen等（2025）的SOTA $698/g降低40%，同时滴度从2.39 g/L提升27%至3.04 g/L；在384孔板中滴度提升188%。报告还记录了关键发现：HEPES缓冲防pH塌陷、磷酸钾需维持5-10 mM最适浓度、NMP优于NTP、亚精胺与滴度提升相关等（作者注明需进一步验证）。480块板中仅2块存在基本设计缺陷，显示幻觉极少。

**阅读价值：**展示了LLM驱动自主实验室完成真实湿实验闭环的完整架构与量化结果，Pydantic校验schema已开源；报告的CFPS配方优化结论（缓冲、磷酸盐、NMP、亚精胺等）可作为无细胞蛋白合成成本优化的实验参考；六步迭代设计与评分方法（启发式/随机/量规）的比较对设计AI实验室工作流有直接借鉴意义。

**证据与限制：**结果限于大肠杆菌裂解液体系、sfGFP基准蛋白和20 µL反应规模，滴度强烈依赖反应几何（384孔板、96孔板与2 mL管因氧合差异滴度不同）；比成本比较采用与Olsen等一致的试剂单价假设。十二种其他蛋白测试中仅6种SDS-PAGE可见、9种HiBiT可检测，表明配方对其他蛋白需进一步优化。GPT-5提出的中长期观察（HEPES、亚精胺等）作者自述为合理但需实验验证；_heuristic_评分与优效设计的相关性未被确证。Catalyst协议由人工编写，GPT-5仅在预设操作范围内设计实验；作者均为两家公司员工，属企业自报结果。

[原文](https://cdn.openai.com/pdf/5a12a3bc-96b7-4e07-9386-db6ee5bb2ed9/using-a-gpt-5-driven-autonomous-lab-to-optimize-the-cost-and-titer-of-cell-free-protein-synthesis.pdf)
