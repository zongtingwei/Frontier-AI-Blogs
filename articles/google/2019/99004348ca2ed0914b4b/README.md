# Sample Efficient Adaptive TTS：基于 WaveNet 的少样本说话人自适应语音合成报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/5500de11004c73c24c3f0872d7bfe5200eb76f6b9e3c4800108face7a045ffea.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2019-01-16

该 ICLR 2019 报告提出三种少样本自适应 TTS 策略，训练多说话人条件 WaveNet（200 维说话人嵌入）作为可快速适配的先验模型：(i) SEA-Emb 固定 WaveNet 核心仅学习新说话人嵌入，(ii) SEA-All 用 SGD 微调全部参数，(iii) SEA-Enc 用辅助编码器网络从演示音频预测嵌入。模型在 LibriSpeech（约500小时、2302说话人）与约300小时私有语料上训练，并在 LibriSpeech 测试集（39人）和未参与训练的 VCTK 子集（21人）上评测。仅用10秒至几分钟音频适配即可获得高自然度：LibriSpeech 上 SEA-All 用不超过5分钟数据 MOS 达 4.13（真实语音 4.38），VCTK 声音相似度 MOS 达 3.97（真实语音 4.59）；说话人验证评测中 SEA-All 在 VCTK 上的真实/合成判别 ROC AUC 仅 0.56，接近无法区分。SEA-Enc 无需适配时间但相似度最差；SEA-Emb 需 5~10k 步优化嵌入，SEA-All 另需 100~200 步微调。

### 用途

了解 WaveNet 时代少样本语音克隆的元学习方法与评测设计；报告中 SEA-Emb/SEA-All/SEA-Enc 三种策略的对比（自然度 MOS、声音相似度 MOS、说话人验证 EER 与真实/合成判别 AUC）可作为低数据量说话人自适应方法的参考基线，其训练-适配-推理三阶段框架与 embedding 先微调再全模型微调的做法可供类似任务借鉴。

### 证据与限制

结果基于16 kHz、受控环境录制的高质量干净语音，含噪数据的少样本适配被报告明确排除在外；与同期系统（Jia et al.、Arik et al. 等）的训练数据和评测划分不同，比较仅为近似；即使最优模型与真实语音在相似度上仍有人可辨差距；报告同时指出低数据需求会加剧语音合成被滥用于伪造媒体的风险。

[原文](https://arxiv.org/pdf/1809.10460)
