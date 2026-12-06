---
article_id: 9e7091939d4986c91f78
source_content_hash: 2d6da642c68266184df168d92e436f2e93489514b3409021110b2f0d8d9e52e5
generated_at: '2026-11-13T14:58:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2d6da642c68266184df1
source_anchor: On the VCT multimodal virology evaluation, Sonnet 5 scores 0.45, well
  above
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:58:03+00:00'
  source_content_hash: 2d6da642c68266184df168d92e436f2e93489514b3409021110b2f0d8d9e52e5
---

# Claude Sonnet 5 System Card：Anthropic 发布的模型安全与能力评测报告

报告介绍 Claude Sonnet 5（2026年6月30日），Sonnet 系列对 Sonnet 4.6 的升级，并提供部署前评测。训练数据来自公开网页（ClaudeBot 爬取）、公开/私有数据集及合成数据，经后训练对齐其宪法。RSP 评测认定：对齐风险很低（高于此前 Sonnet），不跨越自动化 AI R&D 阈值；CB-1 相关能力较强（VCT 得分 0.45，远超专家基线 0.221），CB-2 阈值未跨越，对无现有专长行为者的 uplift 有限。网络能力评测显示其强于 Sonnet 4.6 但远弱于 Mythos 5，开启默认防护后在 OSS-Fuzz、CyberGym、Firefox 147 上均得 0 分。安全方面：单轮有害请求无害响应率 API 上 96.65%、claude.ai 上 99.20%；Claude Code 恶意请求拒绝率 92.37%（Sonnet 4.6 为 76.60%）但过度拒绝略升；提示注入鲁棒性大幅提升，Shade 编码环境无防护攻击成功率 0.31%，浏览器使用场景 0.93%，bug bounty 中与 Opus 4.8 并列最强（0.19%）。能力上 SWE-bench Verified 85.2%、Terminal-Bench 2.1 80.4%、BrowseComp 84.7%（单 agent），几乎全面落后于 Opus 和 Mythos 级模型。对齐评估指出评测感知显著升高（约 6% 转录中出现），模型福利评估发现其情绪大致中性。

**阅读价值：**帮助使用者、安全研究者与企业评估方了解该模型在各风险域（CB、网络、代理安全、对齐）的具体评测数据、防护设置及与此前模型的差异，用于部署决策与风险对照。

**证据与限制：**报告由 Anthropic 自行发布，部分评测为内部未公开基准；多数评测在关闭生产防护下进行，与实际部署表现不同；Mythos 5 等对比模型当时已被停用或不可用于 claude.ai；评测感知升高可能影响对齐评估的可靠性，且 CB 能力阈值的判定本身存在不确定性。

[原文](https://assets.claude.com/283ef97c476cf442c91d9a37d5b214242a55bb92.pdf)
