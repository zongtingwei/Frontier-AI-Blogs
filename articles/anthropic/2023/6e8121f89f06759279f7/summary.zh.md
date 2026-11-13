---
article_id: 6e8121f89f06759279f7
source_content_hash: 54726e666d22f7d499b39c671959589a97c8d2ec44fb045ae91f04849017889a
generated_at: '2026-11-13T15:08:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 54726e666d22f7d499b3
source_anchor: Claude 2 was developed by Anthropic and released in July 2023.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:38+00:00'
  source_content_hash: 54726e666d22f7d499b39c671959589a97c8d2ec44fb045ae91f04849017889a
---

# Anthropic Claude 模型卡与评测技术报告（Claude 2 及 Claude 2.1 附录）

报告是 Anthropic 发布的 Claude 模型卡，重点介绍 Claude 2（2023年7月发布），并在2023年11月21日的更新中附上 Claude 2.1 附录。模型采用 transformer 架构，经无监督学习、RLHF 和 Constitutional AI（含监督与强化学习阶段）训练，训练数据截至2023年初，约10%为非英语。对齐评测包括：基于人类偏好的分任务 Elo 评分（Claude 2 在有帮助性与诚实性上优于 1.3，无害性相近）、BBQ 偏见基准（偏见低于 Claude 1）、TruthfulQA、328个保留提示的有害性测试（Claude 2 仅4例被判比固定拒答更有害，人工检查后3例实际无害）和438题 HHH 评测。能力评测方面：Flores 200 翻译覆盖43种语言；上下文窗口训练至200K token（发布时支持100K），每 token 损失随位置呈幂律加常数趋势；标准基准成绩包括 Codex 71.2%、GSM8k 88.0%、MMLU 78.5%、ARC-Challenge 91.0% 等；标准化测试为 GRE 语文165分（约95百分位）、MBE 76.5%、USMLE 三步分别 68.9%/63.3%/67.2%。附录报告 Claude 2.1 将上下文支持扩展至200K，长文档忠实性内部评测中错误答案减少30%、误判文档支持某主张的比率降低3-4倍。报告承认模型仍会产生虚构内容、存在偏见且可被越狱。

**阅读价值：**可了解 Claude 2 当时的训练方法、评测体系（对齐与能力两方面）和具体基准成绩，以及官方对安全风险、训练数据截止时间与使用限制（如不能联网、不宜单独用于高风险场景）的官方表述，为对比后续模型或撰写模型评测综述提供一手数据。

**证据与限制：**训练数据与评测细节由 Anthropic 自行报告，模型规模未公开；标准化测试成绩为选择题部分（USMLE Step 3 非选择题部分未测，含图片题被移除或转写）；长文档忠实性评测自称处于早期阶段；有害性判断依赖自动偏好模型加人工抽检，样本仅328个提示；数据与评测反映2023年发布时状态，不代表当前模型。

[原文](https://assets.claude.com/5c49cc247484cecf107c699baf29250302e5da70.pdf)
