---
article_id: b667ff61e78e1553e61b
source_content_hash: acdf85fd6fc921f887ad59faf8077495937a5dda3d4e2898d7758fa23f839854
generated_at: '2026-11-13T15:08:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: acdf85fd6fc921f887ad
source_anchor: Deep research is powered by an early version of OpenAI o3 that is
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:00+00:00'
  source_content_hash: acdf85fd6fc921f887ad59faf8077495937a5dda3d4e2898d7758fa23f839854
---

# Deep Research 系统卡：模型能力、安全评测与 Preparedness 风险评估报告

报告介绍 Deep Research：基于经网页浏览优化的早期 o3 版本的智能体能力，可多步搜索、解读网页文本、图片和 PDF，并在沙盒中运行 Python 做数据分析。模型在专为研究场景构建的浏览数据集上通过强化学习训练，学会搜索、点击、滚动、解读文件等能力，输出带引用的综合报告。发布前 OpenAI 进行了外部红队测试、隐私与违规内容评测及 Preparedness 框架评估。安全评测方面：缓解后提示注入攻击成功率降至 0%-2.63%，违规内容与隐私评测表现优于或接近 o1，PersonQA 准确率 0.86、幻觉率 0.13。Preparedness 评估将模型在网络安全、CBRN、说服力、模型自治四个类别均评为 Medium 风险，是首个网络安全被评为 Medium 的模型：无浏览时完成 47% 专业级 CTF，SWE-bench Verified 得分 68%，SWE-Lancer IC SWE 任务解决 53%、赚得 87,708 美元。报告还指出浏览可能污染评测（过滤污染轨迹后 CTF 成功率下降），并说明评测结果仅为能力下限。

**阅读价值：**了解 OpenAI 首个浏览型智能体模型的训练方式、提示注入防护实测数据及 Preparedness 框架四类风险的评测方法与边界，可用于研究智能体安全评估和评测污染问题的设计参考。

**证据与限制：**报告为 OpenAI 2025 年 2 月 25 日的自报评测，CTF 等公开基准存在浏览污染风险，评测结果被官方视为能力下限；生物、核与自治风险判断依赖内部构造题和专家主观评估，不能等同于真实世界能力或安全性结论。

[原文](https://cdn.openai.com/deep-research-system-card.pdf)
