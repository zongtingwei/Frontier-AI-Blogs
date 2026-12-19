---
article_id: 295354ff422b0d4db922
source_content_hash: da96d26cec81946ab45b544b9eb8d2f9908c7f887cb95132de48d72244999721
generated_at: '2026-12-19T06:30:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: da96d26cec81946ab45b
source_anchor: Images 2.6 generates images 50% faster than before
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:30:38+00:00'
  source_content_hash: da96d26cec81946ab45b544b9eb8d2f9908c7f887cb95132de48d72244999721
  reading_scope: full_text
---

# Images 2.6 发布：支持 GIF 动画与 API 编辑控制

博客介绍 Images 2.6 上线 ChatGPT、Codex 和 API，可为图像生成 GIF 动画（如品牌吉祥物、表情包、动画分镜），并支持用简单草图生成动画角色。生成速度提升 50%，API 提供 Flare（低质量下最快 6 秒）和 Sunburst（中高质量下细节与一致性更好）两个模型；API 还新增图像标记定位编辑、SVG 导出和 complexity 参数，多数编辑任务建议低 complexity 配合所需画质。

**阅读价值：**帮助用户了解新模型的选择方式：快速出图选 Flare，高细节与跨编辑一致性选 Sunburst；开发者可按场景调节 complexity 参数并使用图像标记和 SVG 导出。文中两条完整 GIF 提示词示例可直接参考用于生成循环动画精灵图。

**证据与限制：**速度、画质与一致性数据为官方自述，未附第三方评测；安全评估信息在单独的 system card 中，本文未展开。早期客户案例（如 Town）为单例展示。

[原文](https://openai.com/index/introducing-images-2-6)
