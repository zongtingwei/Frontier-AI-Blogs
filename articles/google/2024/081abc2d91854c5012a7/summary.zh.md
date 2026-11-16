---
article_id: 081abc2d91854c5012a7
source_content_hash: ed794265e9198fdeaecba661cf3d43ca82c9618aa5d8c6793b4ff1017b984c4e
generated_at: '2026-11-16T15:43:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ed794265e9198fdeaecb
source_anchor: trained on a large dataset of 313 million two-second long audio clips
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:46+00:00'
  source_content_hash: ed794265e9198fdeaecba661cf3d43ca82c9618aa5d8c6793b4ff1017b984c4e
  reading_scope: full_text
---

# HeAR：基于掩码自编码器的健康声学自监督表征报告

该报告介绍 HeAR（Health Acoustic Representations），一个用于健康声学的自监督深度学习系统。系统包含三部分：识别咳嗽、婴儿咳嗽、呼吸、清嗓、笑声和说话六类事件的多标签 CNN 检测器；以及用掩码自编码器（MAE）训练的 ViT-L 音频编码器，掩码 75% 的 16x16 频谱图块并以 8 层 transformer 解码器重建。训练数据 YT-NS 从约 30 亿公共 YouTube 视频中筛得 3.133 亿段两秒音频片段（约 17.4 万小时），训练 950k 步、批大小 4096。评测采用冻结嵌入上的线性探针，覆盖 6 个数据集（FSD50K、FluSense、CoughVID、Coswara、CIDRZ 结核队列、SpiroSmart）共 33 项任务：13 项声学事件检测、14 项咳嗽推理（COVID、结核、胸片异常、性别、吸烟、年龄、BMI）和 6 项肺功能推理。HeAR 平均倒数排名（MRR）0.708 居首，在 17 项任务上排名第一，其中咳嗽推理 MRR 0.812、肺功能任务 MRR 0.833；声学检测任务上 CLAP 最佳（MRR 0.846），HeAR 次之（0.538）。报告还显示 HeAR 在未见过的录音设备上表现稳定（OOD 设备 MRR 0.743，次优 CLAP 为 0.497），且在仅用 6.25% 训练数据时仍保持较高排名。

**阅读价值：**了解如何将 MAE 自监督学习应用于非语义健康声学（咳嗽、呼吸音）以获得可迁移的音频嵌入；线性探针基准设置、跨设备泛化实验和数据效率分析可为设计健康音频模型与低标签数据场景下的下游任务提供参考。

**证据与限制：**评测基于线性探针而非全模型微调，可能低估各任务最佳性能；多数任务样本量小、类别不平衡导致置信区间很宽，难以得出统计显著结论；CIDRZ 和 SpiroSmart 人群疾病患病率高，结果未必推广到一般健康人群；HeAR 只处理两秒片段，对长音频检测任务受限，FSD50K 上性能随序列长度下降；FluSense 部分视频与 YT-NS 训练数据重叠可能虚高性能；结核、COVID 等分类属研究性评测，报告明确指出需进一步验证才能用于临床工具；嵌入包含性别信息，后续模型需按性别分层评估偏差。

[原文](https://arxiv.org/pdf/2403.02522)
