# Seedream 2.0 文生图技术报告：双语对齐、文字渲染与 RLHF

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-03-12

Seedream 2.0 报告披露四层数据架构、分层标注与并行 ETL，并以 Decoder-Only LLM 对齐中英双语语义，融合 LLM 和 ByT5 分别处理文字含义与字形。其 DiT 预训练加入 QK-Norm 和 Scaling RoPE，后训练结合 CT、SFT、提示工程、超分辨率及三类奖励模型的 RLHF。团队自建 Bench-240 测试，报告中文生成文字可用率78%、文字完全正确响应率63%，数据打包速度提升8倍。

### 用途

可供研究中英文语义与文化数据构造、端到端文字渲染、多分辨率 DiT 训练，以及文图对齐、美学和文字奖励模型的联合优化。

### 证据与限制

比较、效率与生成质量多为团队自测，Bench-240 为自建基准且部分图表经过归一化，未证明对所有提示或商业设计任务的优势；模型于2024年12月上线是当时表述。

[原文](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)
