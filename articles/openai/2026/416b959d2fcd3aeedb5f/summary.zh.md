---
article_id: 416b959d2fcd3aeedb5f
source_content_hash: d1e05cf9f93b1d2dd729905f48dfd4d71dc4cf2779c32bbdb6d92a2516c0f23a
generated_at: '2026-11-13T14:56:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d1e05cf9f93b1d2dd729
source_anchor: and the combined recall of prompt + image stack catches 658/685 (96.1%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:56:53+00:00'
  source_content_hash: d1e05cf9f93b1d2dd729905f48dfd4d71dc4cf2779c32bbdb6d92a2516c0f23a
---

# ChatGPT Images 2.0 与 Thinking 模式系统卡

报告介绍 ChatGPT Images 2.0 图像生成模型及配套 thinking 模式，后者在生成过程中加入推理与工具调用，可结合网页搜索、一次生成多张图。安全栈沿用 Images 1.5 基础并针对更逼真的深伪风险加强，分为三层：上游安全文本分类器拦截违规请求、安全推理模型监视并拦截违规输入与输出图像、展示前最终审查。自动化对抗评测中，instant 模式 3112 次生成里 685 张（22.0%）被判违规，图像层检出 87.3%，prompt 层 77.2%，合并召回 96.1%，安全输出率 99.1%；thinking 模式 6944 次生成中仅 6.7% 违规，合并召回 87.5%，安全输出率 99.2%。生物化学风险评估中，专家认定少量图像可对新手产生危险物质制作增益，因此按高生物能力设定缓解，包括图像专用生物安全政策、772 张图像评测集验证的安全监控器、离线会话审查与封号。出处工具包括 C2PA 元数据与不可感知水印。

**阅读价值：**了解 OpenAI 图像生成模型的安全分层架构（prompt 层与图像层拦截的定义与分工）、对抗评测指标（IT/PT/CT/RU/SO）的构建方式、thinking 模式通过 Safe Completions 减少违规生成的机制，以及图像模型生物风险评估流程和 C2PA/水印出处方案，可作为设计多模态安全栈与评测体系的参考。

**证据与限制：**评测使用专门设计的对抗性提示，不代表真实用户流量分布；violate 判定与召回依赖评估 grader 的共识，存在评判误差；thinking 模式因违规样本少而重跑多次采集数据，统计设置与 instant 模式不完全对称；生物风险结论基于个别专家判断的有限案例；报告为 2026 年 4 月的部署时点文档，未覆盖长期线上效果。

[原文](https://deploymentsafety.openai.com/chatgpt-images-2-0/chatgpt-images-2-0.pdf)
