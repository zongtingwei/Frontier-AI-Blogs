# Gemini 2.5针对间接提示注入的安全防护

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-05-20

博客介绍白皮书《Lessons from Defending Gemini Against Indirect Prompt Injections》，说明检索内容中的恶意指令可能诱导代理泄露数据或滥用权限。团队以自动化红队持续测试，发现Spotlighting、Self-reflection等基线防御对自适应攻击明显变弱；随后用真实场景注入数据微调Gemini进行模型加固。官方报告称攻击成功率下降且正常任务表现未受显著影响，并主张结合输入输出检查和系统护栏实施纵深防御。

### 用途

为代理工具安全测试提供具体经验：不能只用静态攻击评估，应测试会适应防御的攻击，并将模型加固与多层系统防护结合。

### 证据与限制

结果来自Google DeepMind自身测试，正文未给出攻击成功率或性能影响的数值；模型加固不能使模型完全免疫，持续出现的新漏洞仍需适应性评估。

[原文](https://deepmind.google/blog/advancing-geminis-security-safeguards)
