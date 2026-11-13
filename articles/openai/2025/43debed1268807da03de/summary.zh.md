---
article_id: 43debed1268807da03de
source_content_hash: f7e1aad35ea14ec25eca2fd2068c0216a213489de5c154e196d78b1c26d9673b
generated_at: '2026-11-13T15:08:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f7e1aad35ea14ec25eca
source_anchor: combines GPT-4o’s vision capabilities with advanced reasoning through
  reinforcement learning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:10+00:00'
  source_content_hash: f7e1aad35ea14ec25eca2fd2068c0216a213489de5c154e196d78b1c26d9673b
---

# Operator System Card：CUA 计算机操作智能体的安全评测与多层缓解措施报告

报告介绍 Operator，即基于 GPT-4o 加强化学习训练的 Computer-Using Agent（CUA）研究预览版，通过读取屏幕截图、模拟光标和键盘操作图形界面完成浏览器任务（如订餐、订票、购物）。训练采用监督学习掌握屏幕感知与点击控制，再用强化学习获得推理、纠错与适应能力。风险识别涵盖内部与外部红队测试（20国、24种语言）及 Preparedness Framework 前沿风险评估：biorisk 工具化评测成功率仅 1%，自主复制评测各主任务成功率不超过 10%，均为“Low”风险。缓解措施分多层：对有害任务拒绝率达 97%（内部评测集），高风险操作前确认的平均召回率为 92%（607 个任务），主动拒绝高风险任务召回率 94%，对 31 个提示注入场景的易感率从未缓解的 62% 降至 23%，提示注入监视器在 77 次攻击上达到 99% 召回和 90% 精度。未缓解模型在 100 条任务上出现 13 个错误，确认机制可降低约 90% 风险；敏感网站启用 watch mode 要求用户在场监督。2025年3月11日更新：CUA 以 computer-use-preview 名称向 Tier 3-5 开发者开放 API，OSWorld 成绩为 38.1%，报告建议人工监督和沙箱隔离。

**阅读价值：**了解具备界面操作能力智能体的系统化风险评估方法：前沿风险评测（biorisk、模型自主性）的具体任务设计与结果、提示注入监视器的构建与指标、确认/拒绝/监督等多层缓解机制，以及 API 版本发布时的增量风险分析与开发者安全实践建议，可作 AI 智能体安全部署的参考案例。

**证据与限制：**CUA 当时处于研究预览阶段，主要适用于浏览器环境的短小重复任务，在幻灯片、日历等复杂环境和非浏览器场景表现较弱；OCR 对 DNA 序列、API 密钥等随机字符串易出错。红队测试因避免真实世界危害而使用模拟环境，可能未覆盖最坏情况；评测中的高拒绝率不保证实际部署中的同等表现。对提示注入的对抗防御仍是开放研究问题。

[原文](https://cdn.openai.com/operator_system_card.pdf)
