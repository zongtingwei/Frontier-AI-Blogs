# SeedRealtime原生视听全双工交互模型

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-05

博客发布 SeedRealtime，以统一端到端架构融合音频、视频和文本，让感知、理解、决策与表达在连续视听流上并行运行。官方演示包括多人身份与声线匹配、菜单语境翻译、展品出现时主动提醒、咖啡操作纠错，以及在噪声中判断插话时机并调用工具。端到端人工评测称，相较级联模型，其视听对话节奏问题减少一半，单次对话顺利完整完成的可能性也显著提高。

### 用途

可用于理解不依赖外部 VAD 轮流判定的全双工交互设计，以及联合视觉消歧、持续场景观察和主动响应在导览、教学及实时协助中的应用方式。

### 证据与限制

“减少一半”等指标来自官方人工评测，正文未披露样本量、基线细节或统计区间。七个场景均为官方示例，不能证明复杂多人环境中的普遍可靠性；全面上线是发布时表述。

[原文](https://seed.bytedance.com/en/blog/seedrealtime-audio-visual-full-duplex-llm-released-toward-omni-modal-natural-interaction)
