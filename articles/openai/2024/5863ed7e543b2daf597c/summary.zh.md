---
article_id: 5863ed7e543b2daf597c
source_content_hash: 36e1b514592cc2bf3f2c9b6550caded49b992f6a5f3d0a5759cc36bc8fc48fac
generated_at: '2026-11-13T07:34:25+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ddbfdad3331ee0
source_anchor: Starting with a baseline accuracy of 67%, the model improved to 80%
  after two rounds of fine-tuning
validation: schema, Chinese text, exact source anchor, source version
---

# Grab 利用视觉微调改进东南亚地图

文章介绍 Grab 将司机采集的街景与地图瓦片结合，使用 GPT‑4o 视觉微调改进交通标志定位和车道识别，以应对东南亚复杂道路环境。官方案例称，团队以 100 个样例开展限速标志与道路匹配实验，两轮微调后准确率由 67% 提升至 80%，即提高 13 个百分点。Grab 同时报告人工干预和运营成本减少，并介绍当时仍在开发的语音助手与客服机器人。

**阅读价值：**为街景理解项目提供小样本视觉微调、结合地图上下文及针对遮挡和高架道路进行评估的应用思路。

**证据与限制：**结果来自企业案例，未披露测试集规模、划分或独立验证；车道计数准确率提高 20% 的口径不清，成本节约也未量化，不能推断对所有地区均有效。

[原文](https://openai.com/index/grab)
