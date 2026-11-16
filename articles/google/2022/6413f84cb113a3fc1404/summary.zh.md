---
article_id: 6413f84cb113a3fc1404
source_content_hash: 20c7d798c244b96a992b7174d9292bc6e62ed5cb1f664a7816ad7857c7d0b80f
generated_at: '2026-11-16T11:12:35+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 20c7d798c244b96a992b
source_anchor: On the 16 tasks we studied, Flamingo beats all previous few-shot
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:35+00:00'
  source_content_hash: 20c7d798c244b96a992b7174d9292bc6e62ed5cb1f664a7816ad7857c7d0b80f
  reading_scope: full_text
---

# Flamingo：用单一视觉语言模型少样本处理多模态任务

DeepMind 在预印本中介绍 800 亿参数视觉语言模型 Flamingo：输入交错的图像、视频和文本提示，输出语言，仅凭少量任务示例即可适应新任务，无需额外训练。其在分别预训练并冻结的语言与视觉模型之间加入新组件，以仅来自网络的大规模多模态数据训练，并从 700 亿参数的 Chinchilla 出发；在研究的 16 项任务上，每任务少至 4 个示例时超过此前少样本方法，部分情况下还超过独立微调且使用更多任务数据的方法。模型还展示图像描述和多模态对话，但部署前仍需评估伦理风险。

**阅读价值：**为少样本图像与视频理解、视觉问答和多模态对话提供统一模型设计参考，并说明冻结预训练组件、提示式适配及无需任务专用标注数据的训练路径。

**证据与限制：**结论来自官方报告的 16 项基准和额外定性测试，不等于所有新任务均有效；性别、肤色描述及 Perspective API 毒性检查只是初步结果，作者明确呼吁现实部署前谨慎评估多模态伦理风险。

[原文](https://deepmind.google/blog/tackling-multiple-tasks-with-a-single-visual-language-model)
