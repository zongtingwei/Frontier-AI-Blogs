# SL2T 1.0 手语转文本模型联合影响报告（Google DeepMind 与 AISLAC）

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/9a7a76fec30ac38d1ff62292af69fa65e4e855ea61534a4a80cea5409986c2f0.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-08-12

报告介绍 Google DeepMind 的 SL2T 1.0 手语转文本模型，将美国手语（ASL）翻译为英文文本，部署于 Gboard 和 Live Transcribe 两个 Android 产品。模型为 transformer 结构，输入是经 MediaPipe Holistic 从视频逐帧提取的 130 个 2D 关键点（覆盖脸、身体、手），训练时使用单手遮蔽、左右镜像等几何数据增强。部署时视频在客户端处理并立即丢弃，仅上传关键点表示，Google 侧不留存输入输出日志（除非用户授权参与评测）。基准成绩：FLEURS-ASL zero-shot BLEU 25 / BLEURT 70，单手版 32/74，PRESTO-ASL 67/85，FSboard 64% 精确匹配。测试流程包括与内部听障员工、外部听障参与者日记研究及 AISLAC 委员会实际试用，覆盖搜索、社交、短消息、面对面低风险交流等场景。委员会反馈整体积极：短任务高效、减少打字疲劳、Live Transcribe 双界面利于轮流交流，并支持 ASL、PSE、SEE 及单双手变化。主要限制包括非手部标记（表情、点头）敏感度不足、多义词和地区手语误识、幻觉“幽灵文本”、多位数数字失真（如 207 被转成 2007）、单签者追踪、60 秒上下文上限、不支持标点/编辑指令、未训练或评测 18 岁以下签者。报告列出 P0/P1 问题及缓解措施，并明确禁止在医疗、法律、教育、就业裁决等高风险场景使用，强调不得替代持证人工手语翻译以满足 ADA 等无障碍法律义务。

### 用途

了解 SL2T 1.0 的输入表示、基准指标、部署隐私设计和明确的使用边界；听障用户、无障碍产品团队与政策制定者可据此判断该功能适用场景及不可替代人工翻译的法律依据；工程团队可参考其 P0/P1 问题分类与社区咨询（AISLAC）治理模式。

### 证据与限制

本报告是 Google DeepMind 与 AISLAC 对该次发布的官方自述，评测基准由开发团队自选自报，产品与改进承诺（如幻觉减少、后续发布功能）以官方陈述为准，未经独立验证。模型未针对高风险场景设计或评测，正式效力评估（如人口学分组、运动障碍签者、Black ASL）仍在进行中。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/putting-sign-language-ai-into-users-hands/aislac-joint-impact-report-for-sl2t-1-0.pdf)
