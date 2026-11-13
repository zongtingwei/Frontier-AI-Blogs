---
article_id: d2bfdc5ad1baaa920b09
source_content_hash: 3ea0f50d5e14101a0fd26bf1e11fefb11669eaf05e62e8af12e5d98e40a9415c
generated_at: '2026-11-13T14:57:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3ea0f50d5e14101a0fd2
source_anchor: in the three months since our last report we’ve been able to
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:26+00:00'
  source_content_hash: 3ea0f50d5e14101a0fd26bf1e11fefb11669eaf05e62e8af12e5d98e40a9415c
---

# OpenAI 报告：Disrupting malicious uses of AI（2025年6月）恶意使用 AI 干预案例汇总

报告介绍 OpenAI 在2025年6月前三个月内检测并切断的10起滥用 ChatGPT 的行动，涵盖欺骗性就业、隐蔽影响力行动、社会工程、网络攻击与诈骗。其中4起可能源自中国，包括批量生成中英文社媒评论的“Sneer Review”、伪装欧洲智库从事情报收集的“VAGue Focus”、利用美国政治分歧双面发帖的“Uncle Spam”，以及被归因于 KEYHOLE PANDA（APT5）和 VIXEN PANDA（APT15）的网络活动，后者涉及端口扫描、密码爆破脚本和针对美国国防与军事网络的公开信息调研。其他案例包括与朝鲜 IT 工人诈骗行为一致的虚假求职（自动化简历生成、远程笔记本电脑配置规避身份验证）、菲律宾营销公司 Comm&Sense Inc 关联的“High Five”亲马科斯评论网络、可能源自俄罗斯的德语影响行动“Helgoland Bite”（内容被 Pravda/Portal Kombat 网络转载）、开发 Go 语言多阶段恶意软件的俄语威胁行为者“ScopeCreep”（通过仿冒 Crosshair-X 工具分发，其代码仓库已被下架）、伊朗关联的 STORM-2035 复发活动（波斯语提示生成英语/西语推文），以及可能源自柬埔寨的“Wrong Number”任务诈骗（“ping-zing-sting”三段式流程，涉及 Hyesung Advertising 和 LSSC 等名义公司）。多数影响力行动的真实互动有限：STORM-2035 被评为 Breakout Scale 第1级，“High Five”和“Uncle Spam”为第2级，“Helgoland Bite”接近第2级上限，“Sneer Review”至多第3级低端。报告未发现模型为网络威胁者提供超出公开资源的新能力，且威胁者对 AI 的依赖反而增加了暴露风险。

**阅读价值：**可用于了解威胁行为者如何在不同阶段滥用大语言模型（简历生成、评论批量生产、恶意软件调试、翻译、基础设施配置），报告给出的 LLM ATT&CK 分类、各行动的 IO impact Breakout Scale 评级和 TTP 表格可帮助安全团队、平台方和研究人员建立检测与归因参照。

**证据与限制：**报告基于 OpenAI 平台内观察与部分平台外核查，多为可能性判断（如“likely China-origin”“behaviors consistent with DPRK”），部分归属无法独立验证；多数行动的实际传播效果和线下影响难以量化，各案例互动数据可能包含虚假互动；封面提到 IT 工诈骗的成功率无法独立评估。

[原文](https://cdn.openai.com/threat-intelligence-reports/5f73af09-a3a3-4a55-992e-069237681620/disrupting-malicious-uses-of-ai-june-2025.pdf)
