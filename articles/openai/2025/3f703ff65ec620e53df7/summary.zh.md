---
article_id: 3f703ff65ec620e53df7
source_content_hash: d5a24afc659fa1be1feb0081825ead10b9093ac3a5ec8ece0ea29d7da141ce6b
generated_at: '2026-12-23T01:39:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d5a24afc659fa1be1feb
source_anchor: GPT‑5 optimized the cloning procedure to improve the efficiency by
  over 79x
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:46+00:00'
  source_content_hash: d5a24afc659fa1be1feb0081825ead10b9093ac3a5ec8ece0ea29d7da141ce6b
  reading_scope: full_text
---

# GPT-5 在湿实验室优化分子克隆协议，效率提升79倍

OpenAI 与 Red Queen Bio 合作，在受控的分子克隆实验系统中评估 GPT-5 提出并迭代湿实验室方案的能力。GPT-5 在固定提示、无人工干预的多轮实验中优化基于 HiFi/Gibson 的克隆流程，提出新机制 RAPF-HiFi（加入 E. coli RecA 与噬菌体 T4 gp32 蛋白，酶组装环节提升2.6倍）和转化方案 T7（4°C 下离心浓缩细胞，最终验证提升超30倍），端到端效率合计提升79倍，均经测序确认。配套机器人系统用自然语言协议执行克隆实验，R8 协议的相对改进幅度与人工接近（2.13倍对2.39倍），但绝对克隆数约为人工的十分之一。

**阅读价值：**了解前沿模型在真实湿实验室中提出新实验方案的能力边界与评估方法；RAPF-HiFi 机制描述和 T7 转化步骤可为克隆方案优化提供参考；文中的评估框架设计（良性系统、任务限定、固定提示）可供类似 AI 能力评估借鉴。

**证据与限制：**博客介绍的结果来自 OpenAI 官方报告，改进仅在其特定克隆体系（GFP 基因与 pUC19 质粒、NEB 10-beta 感受态细胞）中验证，不具普适性；RAPF-HiFi 对 competent 细胞状态和 DNA 处理敏感，作者不预期其取代 HiFi/Gibson 的简单稳健性；实验仍需人工完成操作并上传数据；博客同时提示此类能力具有生物安全含义，属其 Preparedness Framework 评估范围。机制解释部分为作者假设。

[原文](https://openai.com/index/accelerating-biological-research-in-the-wet-lab)
