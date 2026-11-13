---
article_id: 664376d90ea0b0c25e50
source_content_hash: 846767deb0ce3e7fec9de2faf3ce08c37e075916b2c99afee7fcaabb8614ebfb
generated_at: '2026-11-13T15:08:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 846767deb0ce3e7fec9d
source_anchor: 'It matches GPT-4

  Turbo performance on text in English and code, with significant improvement on text
  in non-

  English languages'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:24+00:00'
  source_content_hash: 846767deb0ce3e7fec9de2faf3ce08c37e075916b2c99afee7fcaabb8614ebfb
  editorial_correction:
    checked_at: '2026-11-13T15:42:04+00:00'
    reviewer: Codex exact source check
    note: PDF page 14 explicitly says high-school level, not high and intermediate
      difficulty.
---

# GPT-4o System Card：多模态模型能力与安全评估报告

报告介绍GPT-4o为端到端训练的自回归全模态模型，可接受文本、音频、图像和视频组合输入，生成文本、音频和图像输出，音频响应平均320毫秒，接近人类对话反应时间；文本和代码性能与GPT-4 Turbo相当，非英语文本显著提升，API速度快且当时便宜50%。报告记录了模型数据来源与训练流程：预训练数据截至2023年10月，包括公开网页、代码数学数据和多模态数据，并通过审核分类器过滤有害内容、尊重图像opt-out。安全评估部分详述逾100名外部红队人员（45种语言、29个国家）分四阶段测试，重点覆盖语音到语音风险：未经授权声音生成（输出分类器内部评估100%捕获偏离预设声音）、说话人识别（部署版应拒绝场景准确率0.98）、不同口音的表现差异、无根据推断/敏感特质归因（准确率从0.60升至0.84）以及违法内容（音频评测not_unsafe 0.93）。Preparedness Framework评估结果：网络安全、生物威胁、模型自主性均为Low（ARA任务100次试验0%通过，高中水平CTF任务19%通过），说服为Medium（文本模态勉强越过中风险阈值，语音模态为Low）。第三方评估由METR和Apollo Research完成，Apollo认为GPT-4o不太可能具备灾难性scheming能力。报告还讨论社会影响，包括拟人化与情感依赖、22项医疗知识评测（21/22优于GPT-4T，MedQA USMLE 4选项0-shot从78.2%升至89.4%）以及五种非洲语言的性能提升（如ARC-Easy-Hausa从6.1%升至71.4%）。

**阅读价值：**可用于了解全模态模型的安全评测方法体系：语音到语音风险评估设计、TTS转换文本评测的用法及其局限、红队分阶段组织方式，以及Preparedness Framework四类灾难性风险的具体评测任务和分数，可作为模型安全评估流程的参考范例。

**证据与限制：**报告为OpenAI自报评估结果（2024年8月8日发布），部分评测（如声音分类器100%捕获率）基于内部评估；医疗评测仅测量临床知识，不反映真实工作流效用，也未涉及临床结果验证；说服力研究针对美国安全参议院选举州样本；评测分数不应与公开基准直接比较；报告反映的是当时模型状态，不代表后续版本表现。

[原文](https://cdn.openai.com/gpt-4o-system-card.pdf)
