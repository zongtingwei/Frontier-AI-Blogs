---
article_id: dca57538549a057d1147
source_content_hash: b24c44697418f240f428ce546e735db4797193331c78c0193dffe05dfe238cec
generated_at: '2026-11-16T15:42:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b24c44697418f240f428
source_anchor: We present a collection of case studies demonstrating how researchers
  have successfully collaborated with advanced AI models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:45+00:00'
  source_content_hash: b24c44697418f240f428ce546e735db4797193331c78c0193dffe05dfe238cec
  reading_scope: full_text
---

# Gemini 加速科学研究案例研究报告

该报告收录了多个人机协作案例，展示研究人员利用 Google 内部版本的 Gemini Deep Think（一种引入并行思考的增强推理模型）在理论计算机科学、信息论、密码学、物理、经济学等领域解决开放问题。报告列举的关键结果包括：模型自主构造反例推翻 Korula 等人 2015 年关于在线次模福利最大化的猜想；通过迭代自纠错提示发现 SNARGs（LWE 构造）预印本中“完美一致性”定义与“统计一致性”构造之间的致命缺陷，并经密码学专家 Aayush Jain 与 Zhengzhong Jin 独立确认；借助 Kirszbraun 延拓定理解决“单纯形最优”Steiner 树猜想；用状态相关阈值将对抗注入流模型下树算法的近似比从约 0.55067 提升至 √2−2≈0.58579；在 Courtade-Kumar 猜想上推广定理并改进高噪声区阈值；将稳健 coreset 尺寸上界 O(Tm/ε·log(Tm/ε)) 改进为 O(Tm/ε)+Q。报告还总结了迭代提示、跨领域知识迁移、反例搜索、对抗性审稿、神经符号代码验证循环（如宇宙弦谱积分求解中自动剪枝约 600 个候选分支中的 80% 以上）等通用协作技术，并指出确认偏误、自信的技术性幻觉等失败模式。

**阅读价值：**可用于了解前沿推理模型在数学证明、算法改进与论文审稿中的实际能力边界，报告第 2 节提炼的“AI 辅助研究手册”（迭代细化、问题分解、外部定理验证、上下文去标识化等）可作为研究人员设计人机协作工作流的参考；密码学漏洞发现与神经符号验证循环案例对构建 AI 辅助同行评审有直接借鉴意义。

**证据与限制：**所有结果均来自报告自述的人机协作案例，多数依赖人工指导与事后验证（如局部搜索下界证明中曾出现循环论证），不能视为模型可完全自主完成这些工作；部分改进仅为边际性结果（如正则二部图完美匹配下界）；报告承认模型存在确认偏误、自信的错误和拒答“开放问题”等失败模式，案例结果需经专家验证后才成立。

[原文](https://arxiv.org/pdf/2602.03837)
