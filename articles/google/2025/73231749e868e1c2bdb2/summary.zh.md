---
article_id: 73231749e868e1c2bdb2
source_content_hash: 152dccb4a16f21278d2dd2ef7144d6fd2068a08ecdae78a9493463c63a52754d
generated_at: '2026-11-16T11:07:11+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 152dccb4a16f21278d2d
source_anchor: we have already upstreamed 72 security fixes to open source projects,
  including some as large as 4.5 million lines of code
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:11+00:00'
  source_content_hash: 152dccb4a16f21278d2dd2ef7144d6fd2068a08ecdae78a9493463c63a52754d
  reading_scope: full_text
---

# CodeMender：用于代码安全的AI智能体早期成果

博客介绍CodeMender，一个基于Gemini Deep Think模型的AI智能体，可自动定位漏洞根因并生成安全补丁。过去六个月已向开源项目提交72个安全修复，涉及最大450万行代码的项目；智能体配备静态/动态分析、模糊测试、SMT求解器等工具，并用LLM批判工具验证补丁无回归。文中给出修复XML解析栈管理错误等根因案例，以及为libwebp添加-fbounds-safety注解以消除缓冲区溢出漏洞类别的主动重写示例。

**阅读价值：**说明AI智能体可用于响应式修补和主动重写两类安全任务，展示根因定位、自动修正编译错误与功能等价验证的具体流程，可作为构建代码安全自动化工具的参考。

**证据与限制：**属于早期研究结果，目前所有补丁均经人工研究者审核后才提交上游；72个修复的数量和有效性由官方自报，未来计划逐步扩展但尚未公开发布给所有开发者。

[原文](https://deepmind.google/blog/introducing-codemender-an-ai-agent-for-code-security)
