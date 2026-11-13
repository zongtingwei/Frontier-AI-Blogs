---
article_id: 38f17493608fcccd1445
source_content_hash: 398cdc2d2f5ddf295e45e96f5aba73d09e8222bc741dbfde2d1ca89084b71abf
generated_at: '2026-11-13T08:13:31+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2bde439f15dc26
source_anchor: we have not studied the robustness of any of the classifiers in this
  paper to adaptive adversarial attacks
validation: schema, Chinese text, exact source anchor, source version
---

# 通过复用模型表征降低宪法分类器成本

研究复用主模型内部表征，通过线性探针或仅重训末层来识别试图获取生物武器信息的提示。固定测试集上，末层分类器表现接近参数量约为主模型四分之一的独立分类器，EMA 探针也以很低附加计算获得有竞争力的检测表现；将其作为两阶段系统的首轮筛选，在文中成本假设下可降低十倍以上开销，且性能未明显下降。

**阅读价值：**为安全监控提供低成本架构参考，涵盖逐词元 EMA 评分、共享主干的末层分类器及级联筛选，并说明如何关注低误报率区间的检测表现。

**证据与限制：**未针对这些检测器开展自适应攻击测试，结果主要限于生物武器相关输入分类。成本为基于架构和输入长度假设的示意估计；首阶段漏检可能绕过后续强分类器。

[原文](https://alignment.anthropic.com/2025/cheap-monitors)
