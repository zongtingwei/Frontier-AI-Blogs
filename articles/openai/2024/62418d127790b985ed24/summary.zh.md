---
article_id: 62418d127790b985ed24
source_content_hash: adc1c70b5dcdf48629b91099a4ce0b6388cc0f1378bab0942b68a7923a35d606
generated_at: '2026-12-03T02:37:33+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: adc1c70b5dcdf48629b9
source_anchor: It matches GPT-4 Turbo performance on text in English and code, with
  significant improvement
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T02:37:33+00:00'
  source_content_hash: adc1c70b5dcdf48629b91099a4ce0b6388cc0f1378bab0942b68a7923a35d606
  reading_scope: full_text
---

# GPT-4o System Card：多模态模型能力与安全评测报告

报告介绍GPT-4o为端到端训练的自回归全模态模型，可接受文本、音频、图像、视频输入并生成文本、音频、图像输出，音频响应最快232毫秒、平均320毫秒，文本和代码能力与GPT-4 Turbo相当，非英语文本显著提升，API价格降低50%。预训练数据截至2023年10月，包括公开网页、代码数学、多模态数据及合作方专有数据。安全方面，OpenAI组织100余名外部红队人员（45种语言、29个国家）分四阶段测试，采用Voice Engine将文本评测转为音频评测，并针对未经授权的语音生成、说话人识别、无依据推断与敏感特质归因、违规内容等风险进行后训练缓解；语音输出分类器精确率约0.95-0.96、召回率1.0，说话人识别应拒绝行为准确率从0.83升至0.98，UGI/STA准确率从0.60升至0.84。Preparedness Framework评测将GPT-4o整体风险定为中等，其中说服（persuasion）为边缘中等风险，网络安全、CBRN、模型自主均为低风险；CTF任务完成率19%（高中组），ARA自主复制任务100次试验得分0%。METR与Apollo Research第三方评估未发现显著自主能力提升或灾难性图谋风险。

**阅读价值：**了解全模态模型的安全评测方法（TTS转换音频评测、红队流程、分类器缓解）及Preparedness Framework四类风险评分依据；音频风险的具体评测数据可用于安全研究对标。

**证据与限制：**所有结果为OpenAI自报评测，时间为2024年8月发布版本；说服研究样本限于美国安全参议院州约3800名参与者，一周后效应量接近0；医学评测仅测临床知识、不反映真实工作流，且部分评测已饱和；语音评测依赖TTS，可能无法覆盖真实口音、噪声等输入分布。

[原文](https://arxiv.org/pdf/2410.21276)
