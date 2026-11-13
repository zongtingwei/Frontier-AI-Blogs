---
article_id: 810156873e44dc3ac30e
source_content_hash: 6bff9350b039bcfc971cd11aa0712c2ca2b8890c9ea7f4ca793efe5c3861443c
generated_at: '2026-11-13T15:01:12+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: 6bff9350b039bcfc971c
source_anchor: We find that Privacy Filter achieves strong overall performance on
  PII detection
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:01:12+00:00'
  source_content_hash: 6bff9350b039bcfc971cd11aa0712c2ca2b8890c9ea7f4ca793efe5c3861443c
---

# OpenAI Privacy Filter 模型卡：双向 PII 检测与脱敏

报告介绍 OpenAI Privacy Filter：将自回归预训练检查点改造成双向带状注意力 token 分类器，以监督损失学习8类隐私标签和 BIOES 边界，再用受约束 Viterbi 解码输出连续片段。模型含15亿总参数、5000万激活参数，支持128,000 token 上下文，并可调精确率—召回率工作点；训练混合公开数据与内部合成数据，缺失标注由 GPT-5 系列模型按两种提示和推理设置生成。在 PII-Masking-300k 上，基线与校正数据的 token F1 分别为0.960和0.974；CredData 的 secret token F1 为0.842和0.844，召回率均为0.965，但 span F1 仅0.617和0.624，反映精确边界匹配较弱。SPY 领域数据零微调 token F1 为0.545，使用10%训练分割微调后达0.962。压力测试显示类别线索位置、语言和对抗格式会显著影响结果，长距离别名的一跳推理召回率随线索距离增加而下降。

**阅读价值：**可用于评估小模型在文本入库清洗、训练语料准备、日志脱敏和代码凭据检测中的适用性，并为领域微调、解码阈值校准及人工复核流程提供基准。

**证据与限制：**报告不构成匿名化、合规或安全保证。校正指标部分依赖规则、GPT-5.4裁决及100个片段的人工核验，且未校正模型漏检对应的数据集误报；多项压力测试使用合成数据，不能代表所有真实分布。非英语、非拉丁文字、分布外名称与新型凭据可能漏检或过度脱敏，高风险场景仍需域内验证和人工复核。

[原文](https://cdn.openai.com/pdf/c66281ed-b638-456a-8ce1-97e9f5264a90/OpenAI-Privacy-Filter-Model-Card.pdf)
