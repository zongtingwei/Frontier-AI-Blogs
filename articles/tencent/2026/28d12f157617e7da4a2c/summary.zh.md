---
article_id: 28d12f157617e7da4a2c
source_content_hash: 6a971971689424bf4fec94ef4768834144c79a6e78a0e51ffb87a09cedba6832
generated_at: '2026-11-16T07:18:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6a971971689424bf4fec
source_anchor: we gathered feedback from 50+ products and scaled up post-training
  with higher quality data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:18:02+00:00'
  source_content_hash: 6a971971689424bf4fec94ef4768834144c79a6e78a0e51ffb87a09cedba6832
  reading_scope: full_text
---

# 腾讯混元发布 Hy3：代理能力增强与可靠性改进

博客介绍 Hy3 在 4 月底预览版基础上，扩大高质量后训练数据并加强 RL 训练，官方称其表现可比 2-5 倍参数量的旗舰开源模型。盲测中 270 名专家用真实工作任务评分，Hy3 得 2.67/4，高于 GLM-5.1 的 2.51/4。博客还报告多项内部产品改进，如幻觉率从 12.5% 降至 5.4%、多轮测试问题率从 17.4% 降至 7.9%、WorkBuddy 任务成功率从 72% 升至 90% 且平均完成时间降 34%。模型以 Apache 2.0 开源，API 价格为输入 1 元/百万 tokens、输出 4 元、缓存输入 0.25 元。

**阅读价值：**了解 Hy3 官方声称的能力范围、具体评测数字与定价，便于选型对比或在代码生成、办公自动化、客服等场景试用；开源权重可在 GitHub、HuggingFace、ModelScope、AtomGit 获取。

**证据与限制：**数据均为腾讯自报的内部评测与产品统计，未经第三方复核；基准图为图片无法核验具体数值；对比对象 GLM-5.1/GLM-5.2 与 scaffolding 细节、模型参数规模未完整说明。

[原文](https://hunyuan.tencent.com/hy3)
