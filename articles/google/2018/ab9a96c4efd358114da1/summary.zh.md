---
article_id: ab9a96c4efd358114da1
source_content_hash: 35fd618815be79b249091cc346b29dd515202dd0783031756096897f852e8ac9
generated_at: '2026-11-16T11:12:51+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 35fd618815be79b24909
source_anchor: Rather than combining or blending the sounds, NSynth synthesizes an
  entirely
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:51+00:00'
  source_content_hash: 35fd618815be79b249091cc346b29dd515202dd0783031756096897f852e8ac9
  reading_scope: full_text
---

# NSynth Super用机器学习生成新音色

Magenta的NSynth以深度神经网络学习声音特征，再利用原声的声学特质合成新声音，而非简单混合。Google Creative Lab与Magenta据此制作开源实验乐器NSynth Super：将16个原始声音、各15个音高输入算法，预计算逾10万个新声音；用户可用旋钮、触摸屏选择并探索音色，通过MIDI设备演奏。

**阅读价值：**文章给出从声音样本、批量合成到硬件交互的完整原型流程；当时公开的代码、原理图和设计模板可供制作者复现或改造乐器。

**证据与限制：**NSynth Super是当时发布的实验原型，文章没有声音质量、延迟或音乐创作成效的对照评测；对新风格和艺术创造力的影响只是展望。

[原文](https://blog.google/innovation-and-ai/products/making-music-using-new-sounds-generated-machine-learning)
