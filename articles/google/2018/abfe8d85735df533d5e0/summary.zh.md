---
article_id: abfe8d85735df533d5e0
source_content_hash: 267e11cb8fbbb176b781ae05563b5d5c50a2627cba6e05a548fa3237c64417ec
generated_at: '2026-11-16T15:44:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 267e11cb8fbbb176b781
source_anchor: The proposed system achieves a word error rate (WER) of 40.9% as measured
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:46+00:00'
  source_content_hash: 267e11cb8fbbb176b781ae05563b5d5c50a2627cba6e05a548fa3237c64417ec
  reading_scope: full_text
---

# Large-Scale Visual Speech Recognition：大规模视觉语音识别（唇读）技术报告

报告提出一个可扩展的开放词表视觉语音识别（唇读）系统，由DeepMind与Google团队完成。作者构建了当时最大的唇读数据集LSVSR，从YouTube视频提取并过滤得到3,886小时的面部说话视频与音素序列配对数据，词表达127,055个词。系统包含数据处理管线（长度/语言/质量过滤、FaceNet人脸检测跟踪、面部关键点平滑、视角归一化、V2P-Sync音视频同步分类器过滤）和V2P神经网络：5层3D卷积提取时空特征，3层双向LSTM（隐状态768）做时序聚合，以CTC损失训练预测音素分布，再用FST级联（CTC后处理、词典、5-gram语言模型）解码为词序列。在约37分钟的保留测试集上，V2P达到40.9%词错误率（WER），优于专业唇读者的86.4%（有上下文）与92.9%（无上下文），也优于复现的LipNet变体（89.8%）和WAS变体（76.8%）；未在LRS3-TED上训练的V2P在该数据集上仍取得47.0%（过滤集）与55.1%（全集）WER。音素+CTC设计还允许不重训网络即可更换词表和语言模型。

**阅读价值：**展示了大词表连续唇读的系统化方案：大规模数据管线设计、音素级CTC建模避免同形异字问题、FST解码与语言模型解耦，可用于理解唇读系统构建方法、数据过滤策略及音素/字符建模范式差异的实证比较。

**证据与限制：**模型仅在受控条件下表现良好：要求正面拍摄（头部yaw/pitch在±30°内）、特定距离、高质量视频，其他场景性能下降；WER均在报告自建测试集上测得，专业唇读者测试仅覆盖153–274段子集且获得额外上下文信息；数据集与模型为当时成果，未涉及临床实际应用验证；附录A的医疗应用讨论为专家提供的前景性描述。

[原文](https://arxiv.org/pdf/1807.05162)
