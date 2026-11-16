---
article_id: 950c18796bb736c13418
source_content_hash: 920219441b8143f45dce0caa6ee745ff73004d1b856603abf7831d2bcfe28313
generated_at: '2026-11-16T15:42:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 920219441b8143f45dce
source_anchor: "we introduce the CoT-Control evaluation suite, which includes tasks\
  \ that require\n                                                    models to solve\
  \ problems while adhering to CoT instructions"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:36+00:00'
  source_content_hash: 920219441b8143f45dce0caa6ee745ff73004d1b856603abf7831d2bcfe28313
  reading_scope: full_text
---

# CoT-Control评测报告：推理模型难以控制自己的思维链

该报告提出CoT-Control评测套件，用于测量推理模型的CoT可控性——即在解决任务的同时按指令修改思维链（如禁止使用某词、只允许大写字母）的能力。套件从GPQA、MMLU-Pro、HLE、BFCL、SWE-Bench Verified等基准构建14,076个测试实例，覆盖信息抑制、信息添加和风格修改三类指令及难度分级，并用程序化判分器评分。评测13个前沿推理模型显示：CoT可控性普遍低于10%（DeepSeek R1低至0.1%），远低于控制最终输出（多在60%以上）和控制外部推理；Claude Sonnet 4.5的CoT可控性仅2.7%而输出可控性61.9%。可控性随模型规模增大而上升，但随推理长度增加、推理力度提高、RLVR训练步数增加和题目难度上升而下降；被测试的OLMo-3-RL-Zero-Math在RL训练过程中可控性下降超过一个数量级。压力测试中，告知模型正被监控或评估可将可控性提升最多4个百分点；GEPA式对抗提示优化和重复采样（pass@10）也能部分提升，但对未见过的指令类型迁移不佳。报告结论是谨慎乐观：当前CoT可控性较低，CoT监控不太可能因此失效，但机制尚不清楚，建议前沿实验室持续跟踪该指标。

**阅读价值：**为CoT监控安全性研究提供可复用的评测工具和基准数值：可用于比较不同模型的CoT可控性、评估RL训练或推理设置对监控性的影响，以及作为低可控性（利于安全）的追踪指标。其失败案例和回归分析（推理长度每增加约2000词，可控性几率下降约20%）有助于理解思维链控制失败的模式。

**证据与限制：**CoT-Control用遵循CoT指令作为代理指标，假设指令遵循训练能代表模型为逃避监控而控制CoT的能力，理想评测应针对自发追求错位目标的模型，这在现实中难以操作化。评测仅限于提示式引导，未测试通过RL或SFT提升可控性的程度；可控性类型覆盖有限，抑制指令会显著降低任务表现（6.0–16.7个百分点），可能混淆可控性与能力。低可控性不保证高监控性，直接对CoT的优化压力等其他机制仍可能破坏监控。结果基于特定模型集合和2026年3月报告时点，未来模型可能不同。

[原文](https://arxiv.org/pdf/2603.05706)
