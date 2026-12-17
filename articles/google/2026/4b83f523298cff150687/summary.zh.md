---
article_id: 4b83f523298cff150687
source_content_hash: febeb5929ea7f346dbfa63d8e246daa7e3fc85bce94c5a4fd12574bb06f34fc0
generated_at: '2026-12-17T05:51:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: febeb5929ea7f346dbfa
source_anchor: LiveAV-Bench contains 861 tapes (16.4 hours) with 1,944 scored moments
  across 13 scenarios.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:51:23+00:00'
  source_content_hash: febeb5929ea7f346dbfa63d8e246daa7e3fc85bce94c5a4fd12574bb06f34fc0
  reading_scope: full_text
---

# LiveAV-Bench 技术报告：实时音视频全双工助手评测基准

报告介绍 Google DeepMind 提出的 LiveAV-Bench，用于评测能同时看、听、说的实时音视频全双工助手。基准包含 861 段真实相机与屏幕录像（共 16.4 小时），在实时流上设置 1,944 个评分时刻，覆盖 13 个场景：视觉问答与不可回答时的拒答、停顿、附和、打断、旁语与背景语音等话轮管理，以及事件呼叫、视觉转向等主动视觉响应。评分由代码计时（基于 200 ms 词级网格和 30 ms 音频帧）与 LLM 评审组成，评审与人类评分者一致性为 78.6%（评分者之间为 79.8%）。结果按 Natural（会话流畅）、Smart（视觉内容与准时主动性）、Fast（响应速度）三轴和 40/40/20 加权几何 LiveAV 指数汇总。对四个在用模型评测显示指数范围 47.1–72.8：Gemini Live Duplex 1 在 Natural（75.2 对 44.9–60.2）与 Fast（93.2，中位 TTFA 0.6 s）领先，但所有系统的主动视觉响应（0.4–29.3）和停顿—响应速度权衡仍是开放难题。

**阅读价值：**了解实时音视频全双工助手的系统评测方法，包括场景设计、代码计时规则、LLM 评审校验流程与具体模型表现对比，可用于设计类似基准或定位自身系统在话轮管理与主动视觉响应上的短板。

**证据与限制：**音频为合成的干净英语语音，不含环境噪声；磁带固定不分支、视频仅 1 FPS；评分依赖转录，转录错误可能影响结果；Live API 存在运行间方差与网络延迟（未扣除 RTT），且 40/40/20 权重等评分设计是作者选择；不覆盖双方社交线索、多方对话等行为。结果基于 2026 年 12 月的模型版本与端点配置。

[原文](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/liveav-bench__evaluating_real-time_audio-visual_full-duplex_assistants.pdf)
