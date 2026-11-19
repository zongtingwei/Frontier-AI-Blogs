---
article_id: 296a6f0f5f6046f208ac
source_content_hash: 6a20560c3786685b747a2d61b4350061c9800a964108455d456d38cbcb3954ab
generated_at: '2026-11-19T05:31:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6a20560c3786685b747a
source_anchor: Thinker functions as a large language model tasked with text generation,
  while Talker is a dual-track
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:35+00:00'
  source_content_hash: 6a20560c3786685b747a2d61b4350061c9800a964108455d456d38cbcb3954ab
  reading_scope: full_text
---

# Qwen2.5-Omni 技术报告：端到端多模态模型与 Thinker-Talker 架构

报告介绍 Qwen2.5-Omni，一个端到端统一多模态模型，可感知文本、图像、音频和视频并以流式方式同时生成文本与自然语音。架构上，报告提出 TMRoPE 位置编码，用时间交织方式对齐音视频时间戳（一个时间 ID 对应40ms，每2秒分块交错排列音视频表征）；提出 Thinker-Talker 架构，Thinker（LLM）负责文本生成，Talker（双轨自回归 Transformer）直接利用 Thinker 的隐表征生成语音 token，语音无需与文本做字级或时间戳对齐；音频/视觉编码器采用分块处理支持 chunked prefill，并用滑动窗口 DiT（感受野限制为4块）加 BigVGAN 实现流式 codec 到波形生成。训练分三阶段：先冻结 LLM 训练两个编码器，再解冻全部参数（引入约8000亿图像/视频、3000亿音频、1000亿带音频视频的 token），最后用32k序列长度训练。评测方面，7B 模型文本能力介于 Qwen2-7B 与 Qwen2.5-7B 之间；音频理解与推理（如 MMAU 平均65.60、VoiceBench 平均74.12）超过 Qwen2-Audio 等模型；图像与视频理解与 Qwen2.5-VL-7B 相当；OmniBench 达56.13%为当时报告所列最优；零样本语音生成在 seed-tts-eval test-zh/test-en/test-hard 上 WER 为1.42%/2.33%/6.54%，说话人微调后 NMOS 接近人声。报告指出视频 OCR 与音视频协同理解仍是待解决方向。

**阅读价值：**可用于了解统一多模态模型的工程方案：音视频时间对齐的位置编码设计、文本与语音解耦的 Thinker-Talker 架构、流式推理的低延迟实现（分块编码、滑动窗口 DiT），以及多阶段训练数据配比和 DPO/强化学习稳定语音生成的做法；表格数据可作同规模模型在文本、音频、图像、视频与语音合成基准上的对比参考。

**证据与限制：**所有结果来自该报告官方自评，日期为2025-03-26，模型为7B规模；语音生成评测集中于 SEED 基准的 TTS 式文本到语音，缺少实时对话场景的完整评估；部分基准（如内部语音指令基准）未公开细节；报告未给出在线延迟的量化数值。

[原文](https://raw.githubusercontent.com/QwenLM/Qwen2.5-Omni/main/assets/Qwen2.5_Omni.pdf)
