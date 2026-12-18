# gpt-oss-safeguard：开源权重的安全分类推理模型

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-10-29

OpenAI 发布研究预览版 gpt-oss-safeguard，包含 120b 和 20b 两个尺寸，为 gpt-oss 开源模型的安全分类微调版本，采用 Apache 2.0 许可，可从 Hugging Face 下载。模型在推理时直接读取开发者提供的政策文本，对消息、补全和完整对话分类，输出结论及思维链推理过程，便于迭代修改政策而无需重新训练。官方报告其多政策准确率超过 gpt-5-thinking 和 gpt-oss 基础模型，在 2022 年 moderation 数据集上略优于全部测试模型，在 ToxicChat 上略低于内部 Safety Reasoner 和 gpt-5-thinking。

### 用途

适用于需要按自定义政策分类内容的安全场景，如游戏论坛识别作弊讨论、电商平台筛查疑似虚假评论；尤其在风险快速演变、领域细微复杂、标注样本不足、对可解释性要求高于延迟的场合。开发者可据此下载模型并参考官方技术报告了解安全性能。

### 证据与限制

基于用大量高质量标注样本训练的传统分类器在部分任务上仍可优于该模型直接推理；模型时间和计算开销较大，难以覆盖平台全部内容，官方建议用小型快速分类器预筛内容或异步调用。评测结果为官方自报，与 gpt-oss-safeguard 的对比差异部分未达统计显著；此为研究预览版，官方表示将根据社区反馈继续迭代。

[原文](https://openai.com/index/introducing-gpt-oss-safeguard)
