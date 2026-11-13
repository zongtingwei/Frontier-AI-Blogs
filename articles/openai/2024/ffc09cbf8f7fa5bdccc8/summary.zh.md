---
article_id: ffc09cbf8f7fa5bdccc8
source_content_hash: 4b68999f3d99413aea5ecaabf290a9a53b1f7ed0a33cca6377bf326bb7bd1a09
generated_at: '2026-11-13T15:35:08+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 4b68999f3d99413aea5e
source_anchor: Our model trained with the instruction hierarchy has substantially
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:35:08+00:00'
  source_content_hash: 4b68999f3d99413aea5ecaabf290a9a53b1f7ed0a33cca6377bf326bb7bd1a09
---

# 指令层级：训练语言模型优先遵循高权限指令

报告提出指令层级，使模型在指令冲突时优先遵循系统消息，其次是用户消息，并限制第三方内容的指令权限；训练数据通过“上下文合成”把兼容的复合请求拆分到不同层级，通过“上下文忽略”让模型对冲突内容生成如同未见该内容时的回答，再结合通用能力数据，对 GPT-3.5 Turbo 进行监督微调和 RLHF。相较于仅使用能力数据训练的基线，官方评估中系统消息提取防御的稳健率从32.8%升至95.9%，浏览结果间接注入防御从77.5%升至85.0%；对层级训练中刻意排除的攻击类型也出现泛化，其中一组 ChatGPT 越狱测试从37.4%升至71.2%，通用知识和语言能力基准表现则大体相当。代价是部分良性请求遭到过度拒绝：系统消息基本信息询问的遵从率从85.2%降至75.0%，带越狱外观的良性请求从83.1%降至60.4%；报告因此将方法定位为提高可控性的训练方案，尚未证明能够抵御强对抗攻击或保障高风险代理应用。

**阅读价值：**为构建接触网页和工具输出的助手提供训练与评估参考：按来源组织指令，联合构造兼容与冲突样本，并同时测试攻击防御和良性请求遵从率，避免只靠增加拒绝来提高安全指标。

**证据与限制：**实验聚焦文本和 GPT-3.5 Turbo，部分指标依赖 GPT-4 裁判及合成或游戏式攻击数据。该版本训练模型忽略浏览或工具内容中的指令，尚未细化其中合法指令的处理；多模态防御、更强攻击下的可靠性及高风险部署适用性仍待研究。

[原文](https://arxiv.org/pdf/2404.13208)
