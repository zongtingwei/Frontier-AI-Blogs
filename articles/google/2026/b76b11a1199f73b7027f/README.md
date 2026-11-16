# Google DeepMind 与新加坡政府合作开发端侧微调诈骗检测模型

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-14

博客介绍 Google DeepMind 与新加坡科技局（GovTech Singapore）在国家 AI 合作框架下，基于轻量 Gemma 模型用本地诈骗对话数据微调出保护隐私的端侧诈骗检测模型。该模型在设备上处理对话，检测到操纵性话术时实时提醒用户；采用两阶段流水线：轻量分类器初筛消息，再用微调 Gemma 分析更大对话片段确认或排除威胁。微调在 GovTech 管理的 GCP 环境中进行，使用匿名化诈骗报告数据，不含公民个人信息；模型仅在用户同意下访问设备端对话，政府与 Google 均无法借此获取对话内容。

### 用途

了解端侧 AI 反诈的技术方案与治理实践：两阶段流水线的能耗权衡设计、端侧部署相对云端扫描的隐私优势、Sovereign Sandbox 与合成对话压力测试等开发规范，可用于参考政府与模型提供商在公共安全领域的合作模式。

### 证据与限制

博客介绍为官方自述，部署仍在分阶段推进，效果数据与误报率未披露；Anti-Scam Pango 应用当时处于 Android 开放测试阶段，实际拦截效果需以测试结果为准。

[原文](https://deepmind.google/blog/on-device-ai-scam-detection-mddi)
