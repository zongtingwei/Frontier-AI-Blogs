---
article_id: c530ccf1893932c2fbed
source_content_hash: abc5ce9450c2fa40d5cfeb20674710d37e8cf45afc9ea353cf5fd5286887c49e
generated_at: '2026-12-12T02:42:11+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: abc5ce9450c2fa40d5cf
source_anchor: scores higher than both Gemini 4 Neon and Claude Fable 5.2, at one-tenth
  of Fable’s cost
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:42:11+00:00'
  source_content_hash: abc5ce9450c2fa40d5cfeb20674710d37e8cf45afc9ea353cf5fd5286887c49e
  reading_scope: full_text
---

# GPT-6.3 Astra 发布：音视频原生理解与持续模式

博客介绍 OpenAI 旗舰模型 GPT-6.3 Astra，首次直接以 token 方式处理音频与视频，可感知语气、背景音和细微动作，并支持可独立工作数小时甚至超过一天的 persistent mode。基准方面，官方报告其在 Terminal-Bench 4.1 得 67.3%、Vals Code Migration v1.1 得 89.6%，并称成本低于部分竞品；API 价格与 GPT-6.2 Astra 相同（每百万 token 输入 $8、输出 $40）。持久模式在内部数学研究题上从 67.3% 升至 78.5%，KernelGen 1P 从 60.8% 升至 76.5%。

**阅读价值：**可用于了解该模型在代理编程、音视频分析、法律与金融任务上的官方评测数据与价格；开发者可参考 persistent mode 和 Responses API 的音视频接入方式，安全研究人员可关注 Daybreak Blue alpha 申请渠道。

**证据与限制：**成绩与成本对比均为 OpenAI 自报，基准集合和任务设置由官方选定；模型输出属参考价值，实际效果需用户自行验证；部分内部评测（数学研究题、KernelGen、数据科学）未公开外部可复现细节。

[原文](https://openai.com/index/introducing-gpt-6-3-astra)
