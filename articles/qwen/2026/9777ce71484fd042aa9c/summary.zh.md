---
article_id: 9777ce71484fd042aa9c
source_content_hash: d2fa214824e4a6133a2a16542c0d031d0564423dcb2f0c08a4b217779d37e176
generated_at: '2026-12-16T16:47:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d2fa214824e4a6133a2a
source_anchor: Trained on over 5 million hours of speech data, Qwen3-TTS achieves
  impressive performance across
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T16:47:34+00:00'
  source_content_hash: d2fa214824e4a6133a2a16542c0d031d0564423dcb2f0c08a4b217779d37e176
  reading_scope: full_text
---

# Qwen3-TTS 技术报告：多语言可控流式语音合成模型

报告介绍 Qwen3-TTS 系列流式文本转语音模型，包含 Qwen-TTS-Tokenizer-25Hz（基于 Qwen2-Audio 的单码本语义-声学混合分词器，配块状 DiT 流式解码）与 Qwen-TTS-Tokenizer-12Hz（12.5 Hz 多码本设计，第一层语义、后 15 层 RVQ 声学，配因果 ConvNet 解码）。模型采用文本与声学 token 通道拼接的双轨自回归架构，12Hz 变体用 Multi-Token Prediction 模块生成残余码本，首包延迟低至 97 ms（0.6B）/101 ms（1.7B）。模型在超过 500 万小时、10 种语言的语音数据上预训练，经过通用、高质量、长上下文三阶段及 DPO、规则奖励（GSPO）与说话人微调的后训练。评测上，Qwen3-TTS-12Hz-1.7B 在 Seed-TTS test-en 达 WER 1.24，优于 CosyVoice 3 与 Seed-TTS；跨语种 zh-to-ko 错误率 4.82，较 CosyVoice3（14.4）降低约 66%；说话人相似度在全部 10 种语言上高于 MiniMax 与 ElevenLabs；长语音生成（内部 200–2000 词中英文数据集）中 25Hz-1.7B WER 1.517（zh）/1.225（en），可稳定生成 10 分钟以上语音。分词器 12Hz 在 LibriSpeech test-clean 重建上 PESQ_WB 3.21、SIM 0.95，优于 Mimi 等基线。

**阅读价值：**可用于了解低延迟流式 TTS 的双分词器与双轨架构设计、多阶段训练与对齐策略；报告附有分词器重建、零样本克隆、多语种、跨语种、指令控制（InstructTTSEval）、目标说话人与长语音六类评测数据，便于对比选型；模型与分词器以 Apache 2.0 许可发布，可复现相关实验。

**证据与限制：**评测以 WER、说话人相似度、APS/DSD/RP 等客观与基准指标为主，主观评测依赖其报告设定的基准；长语音数据集为内部构建；指令控制上 Gemini 系列仍为其报告中的上限；0.6B 与 1.7B、12Hz 与 25Hz 各变体在不同任务上表现不一（如日语、法语部分语言 WER 相对较高）；效率数据在特定 vLLM 配置和单一硬件上测得，不代表通用环境。

[原文](https://raw.githubusercontent.com/QwenLM/Qwen3-TTS/main/assets/Qwen3_TTS.pdf)
