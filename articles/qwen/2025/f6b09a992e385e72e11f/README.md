# Qwen3-TTS 新增音色设计与音色克隆模型

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-23

Qwen3-TTS 家族推出两款新模型：Qwen3-TTS-VD-Flash 通过自然语言描述创建自定义音色，可控制音色、韵律、情感和人设；Qwen3-TTS-VC-Flash 支持约 3 秒参考音频的音色克隆，并能以克隆音色生成中、英、日、法等 10 种语言语音。博客介绍，VD-Flash 在 InstructTTS-Eval 上总体优于 GPT-4o-mini-tts 和 Mimo-audio-7b-instruct，在角色扮演测试中超过 Gemini-2.5-pro-preview-tts；VC-Flash 在 MiniMax TTS 多语言测试集上平均词错误率（WER）低于 MiniMax、ElevenLabs 和 GPT-4o-Audio-Preview。两款模型均可通过 Qwen API 调用，博客附完整 Python 调用示例。

### 用途

了解两款模型的能力边界、评测结果与调用方式；示例代码可直接用于创建自定义音色、克隆音色及实时流式合成语音，适合评估 TTS 方案或集成到语音生成应用中。

### 证据与限制

评测结果来自 Qwen 团队自报，未提供第三方复现；WER 仅基于 MiniMax TTS 多语言测试集，InstructTTS-Eval 结果也未披露具体数值与评测细节。博客展示的动物音色克隆等为趣味演示，实际效果以用户自测为准。

[原文](https://qwen.ai/blog?id=qwen3-tts-vc-voicedesign)
