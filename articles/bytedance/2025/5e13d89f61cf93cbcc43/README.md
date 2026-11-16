# 字节跳动发布图像编辑模型 SeedEdit 3.0：提升一致性与可用率

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-06

字节跳动 Seed 团队于 2025 年 6 月 6 日发布基于 Seedream 3.0 的图像编辑模型 SeedEdit 3.0，采用增强的数据合并策略与专用奖励模型联合训练，并集成蒸馏、CFG 蒸馏、量化等加速方法，推理在 10 秒内。官方人类评测显示图像一致性 4.07/5 分、可用率 56.1%，较 SeedEdit 1.6 提升 17.46%。模型已在即梦网页端开放测试，技术报告同步公开。

### 用途

了解指令式图像编辑的模型架构、数据构建（合成对、专业编辑、视频帧采样）与推理加速的具体做法；评测维度设计和数字可作为对比其他编辑模型的参考；有即梦入口与 arXiv 技术报告可供实测和查阅。

### 证据与限制

评测基准由字节团队自建并自评，机器评测依赖 CLIP 与第三方 VLM 判断；对比模型版本与指标来自官方报告，属厂商自报结果；博客承认指令遵循能力仍需改进，可用率 56.1% 说明约半数产出仍不可用。

[原文](https://seed.bytedance.com/en/blog/bytedance-released-image-editing-model-seededit-3-0-enhanced-image-consistency-and-usability-rate)
