---
article_id: 0b1dcee4cb5d7740eb81
source_content_hash: 0a58d83ecb760956f0a642d7a49d4014602c94205710a9f6ca7d1e2fe11e6ec1
generated_at: '2026-11-16T06:33:04+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 0a58d83ecb760956f0a6
source_anchor: However, it lagged behind the best human teams at the toughest challenges.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:33:04+00:00'
  source_content_hash: 0a58d83ecb760956f0a642d7a49d4014602c94205710a9f6ca7d1e2fe11e6ec1
  reading_scope: full_text
---

# Claude 在部分网络安全竞赛中接近人类表现，但难题与持续防御仍受限

Anthropic 报告了2025年让 Claude 参加七场网络安全竞赛的结果：PicoCTF 解出41题中的32题、排名全球前3%，但在 PlaidCTF 和 DEF CON CTF 资格赛中均未解出题目。并行运行、提供自主读文件与提交答案的工具，以及接入 Kali Linux，有助于快速完成较简单任务。持续防御则暴露了上下文与记忆问题，包括终端动画填满上下文、递归摘要后偏离任务。

**阅读价值：**为设计安全智能体评测提供参考：同时考察工具配置、并行执行、解题速度和长期任务稳定性；也可用于识别适合辅助自动化渗透测试的简单任务及需要人工接管的环节。

**证据与限制：**结果来自官方竞赛实践，不代表真实网络环境中的全面能力。部分防御比赛条件不对等：初赛中 Claude 受到的攻击较少，区域决赛无需防御人类团队承担的部分物理设备；工具配置也影响表现。对攻防平衡的影响属于作者推断，尚非实际攻击或防御效果的因果验证。

[原文](https://www.anthropic.com/research/cyber-competitions)
