---
article_id: 6f24038c7d204f76b494
source_content_hash: 36be62c46249852b2fbde6b32f5373de66558f1939028e689644dceb4af29e2b
generated_at: '2026-11-16T11:12:03+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 36be62c46249852b2fbd
source_anchor: RT-2 retained the performance on the original tasks seen in robot data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:03+00:00'
  source_content_hash: 36be62c46249852b2fbde6b32f5373de66558f1939028e689644dceb4af29e2b
  reading_scope: full_text
---

# RT-2把视觉语言知识转化为机器人动作

RT-2将PaLI-X或PaLM-E视觉语言模型与网页和RT-1机器人数据共同微调，把离散动作表示成文本式token，直接由相机图像输出动作；RT-1数据由13台机器人在办公厨房环境17个月采集。官方报告6000多次试验中，未见场景表现由RT-1的32%升至62%，涌现技能泛化较基线提高逾3倍，Language Table模拟成功率达90%。加入“Plan”和“Action”的思维链变体可用自然语言说明中间步骤，再输出动作。

**阅读价值：**为把视觉语言预训练迁移到机器人控制提供动作token化、共同微调和视觉接地规划范式，并给出符号理解、推理、人物识别及分布外任务的评测思路。

**证据与限制：**结果限于特定模型、任务、办公厨房数据及仿真和真实机器人评测，不能证明开放环境通用性、安全性或长期可靠性；90%是Language Table模拟结果，思维链能力也来自专门微调的变体。

[原文](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action)
