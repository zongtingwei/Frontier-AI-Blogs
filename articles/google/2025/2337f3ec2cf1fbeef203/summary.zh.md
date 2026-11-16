---
article_id: 2337f3ec2cf1fbeef203
source_content_hash: a63f19d17d3b632d5019cfabdafb4f066a32cd1c6767d69289e5b26622844fa0
generated_at: '2026-11-16T11:12:17+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: a63f19d17d3b632d5019
source_anchor: We fine-tuned Gemini on a large dataset of realistic scenarios, where
  ART generates effective indirect prompt injections
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:17+00:00'
  source_content_hash: a63f19d17d3b632d5019cfabdafb4f066a32cd1c6767d69289e5b26622844fa0
  reading_scope: full_text
---

# Gemini 2.5针对间接提示注入的安全防护

博客介绍白皮书《Lessons from Defending Gemini Against Indirect Prompt Injections》，说明检索内容中的恶意指令可能诱导代理泄露数据或滥用权限。团队以自动化红队持续测试，发现Spotlighting、Self-reflection等基线防御对自适应攻击明显变弱；随后用真实场景注入数据微调Gemini进行模型加固。官方报告称攻击成功率下降且正常任务表现未受显著影响，并主张结合输入输出检查和系统护栏实施纵深防御。

**阅读价值：**为代理工具安全测试提供具体经验：不能只用静态攻击评估，应测试会适应防御的攻击，并将模型加固与多层系统防护结合。

**证据与限制：**结果来自Google DeepMind自身测试，正文未给出攻击成功率或性能影响的数值；模型加固不能使模型完全免疫，持续出现的新漏洞仍需适应性评估。

[原文](https://deepmind.google/blog/advancing-geminis-security-safeguards)
