---
article_id: 486eae78d3210b80dd6c
source_content_hash: d50152380aefcda61bc4454eb3e20737efa24e9fb0c81a3b9cf870e46266019a
generated_at: '2026-11-13T08:38:19+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d4ae59e32f232b
source_anchor: Sora can generate videos up to a minute long while maintaining visual
  quality
validation: schema, Chinese text, exact source anchor, source version
---

# Sora：从文本生成视频

文章介绍当时的 Sora 文生视频模型，可生成最长一分钟的视频，也可让静态图像动起来、延长视频或补齐缺失帧。其采用扩散与 Transformer 架构，以数据块统一表示图像和视频，并借助详细训练字幕改善指令遵循；页面同时展示了物理交互、因果关系及空间细节上的失败案例。文章说明了红队测试和内容检测等安全工作，页面另注明 Sora 产品自2026年4月26日起不再提供。

**阅读价值：**可用于理解视频生成的基本技术路线，并结合失败案例设计物理一致性、主体连续性和提示遵循的检查项目。

**证据与限制：**展示样例和官方能力描述不构成系统性性能评测；真实世界模拟是研究方向，不能据此认定模型可靠掌握物理规律，部分安全措施在文中仍属部署计划。

[原文](https://openai.com/index/sora)
