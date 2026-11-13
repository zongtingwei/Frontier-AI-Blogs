---
article_id: 05da11cc5948ac57b3c4
source_content_hash: 4bc87edf1aed72a1a210191ea0e55756e3f166c49449d6c46873246912ad3943
generated_at: '2026-11-13T15:11:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4bc87edf1aed72a1a210
source_anchor: an active learning pipeline to capture rare events
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:11:16+00:00'
  source_content_hash: 4bc87edf1aed72a1a210191ea0e55756e3f166c49449d6c46873246912ad3943
---

# OpenAIundesired内容检测系统技术报告：真实世界内容审核的整体方法

报告介绍OpenAI构建真实世界内容审核分类系统的整体方法，覆盖性内容、仇恨、暴力、自残和骚扰五大类及严重子类（如S3、H2、V2），共8个预测类别。方法包括设计分类taxonomy与标注指令、按类别计算F-1的审计质量控制、三阶段主动学习流程（随机采样、阈值采样、不确定性采样），以及基于GPT-3零样本/少样本提示生成合成数据。模型为轻量级transformer decoder，替换输出层为8个独立MLP头，在预训练GPT上以学习率0.05、batch size 256微调。实验显示主动学习比随机采样多捕获约10倍以上不合格样本（如H2达22.3倍），有类别性能提升可达10倍；加入69k精选合成样例后仇恨内容AUPRC从0.417升至0.551；WDAT域对抗训练在仅有公开数据时将SH的AUPRC从0.063提升至0.281。模型对比Perspective API在多数测试集上表现更好，报告同时讨论标注者分歧、人口属性偏差、非英语支持不足等限制。

**阅读价值：**为构建生产环境内容审核分类器提供可复用的工程蓝图：分类taxonomy设计、分类别数据审计指标、主动学习采样策略、合成数据冷启动与偏差修补、WDAT域适配方法均可直接借鉴；报告还公开了带taxonomy标注的数据集与模型端点。

**证据与限制：**性能评测因隐私原因未在真实生产测试集上报告，而使用公开数据测试集，且与Perspective API对比基于近似taxonomy映射并非完全公平；训练集仅约5%为非英语样本，非英语性能未经严格评估；taxonomy偏美国语境，模型存在人口属性偏差且未能完全消除；合成噪声数据在高质量数据充足时会降低性能，分类器输出主观性强的判断需结合使用场景审慎评估。

[原文](https://arxiv.org/pdf/2208.03274)
