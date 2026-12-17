# Seedream 4.0：统一图像生成、编辑与推理创作

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-09-09

Seedream 4.0 将文生图和通用编辑置于统一架构，支持多图参考与输出、视觉信号控制、上下文推理、文字渲染及自适应比例，最高生成4K图像。其 DiT、高压缩 VAE 和微调 SeedVLM 配合全后训练阶段联合训练；官方称训练与推理速度较 Seedream 3.0 均提高逾十倍，并以对抗蒸馏、分布匹配、量化和投机解码加速，少步采样可接近常规多步结果。

### 用途

可覆盖广告修图、角色衍生设计、户型图可视化、品牌物料和信息图等任务；联合生成编辑及多级推理优化的说明，也可为多模态创作系统的训练与部署提供参考。

### 证据与限制

功能与速度均为发布时官方表述，正文评价图未提供可核对的数值和完整测试设置，示例不能证明所有提示下的一致性。文中“10步等同50步”等结果限其所述实验，4K与数秒2K生成也依赖具体推理配置。

[原文](https://seed.bytedance.com/en/blog/seedream-4-0-officially-released-beyond-drawing-into-imagination)
