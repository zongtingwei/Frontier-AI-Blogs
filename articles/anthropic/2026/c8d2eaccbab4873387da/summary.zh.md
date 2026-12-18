---
article_id: c8d2eaccbab4873387da
source_content_hash: f53d69accc55df5df7ba1ff71055bcfd26f0a5ebb28e270de5f3782e44be27f8
generated_at: '2026-12-18T01:54:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f53d69accc55df5df7ba
source_anchor: build evals from real work, run every effort setting, score speed,
  cost, and consistency
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:54:57+00:00'
  source_content_hash: f53d69accc55df5df7ba1ff71055bcfd26f0a5ebb28e270de5f3782e44be27f8
  reading_scope: full_text
---

# 六个团队评估新模型的四项最佳实践

博客汇总 Optiver、Rogo、Deloitte、Walleye Capital、Factory 和 Box 六个团队评估新模型的方法：用真实工作任务构建评测、新模型上线时重新测试各 effort 档位、除通过率外还计成本延迟与一致性、并持续更新评测本身。文中给出具体数字，如 Optiver 测得 Opus 5.5 在 medium 档以 75.7% 匹配 Opus 5 extra-high 档的 75.0% 且少用 53% 输出 token，Deloitte 代码审查中 Opus 5.5 低档捕获 72% 已知 bug 而 Opus 5 高档为 56%。

**阅读价值：**可为企业和团队设计自己的模型评测提供可操作清单：从真实工作输入与标准出发、遍历 effort 档位并随新模型重设默认值、记录延迟成本与方差、任务接近饱和时淘汰旧题并加难度。文中数据可用于对比不同 effort 档位在质量与 token 成本上的权衡。

**证据与限制：**所有数据均为各企业自报的内部评测结果，任务类型限于金融、代码审查、业务分析和内容管理等其特定场景，未必适用于其他工作负载；文中数字反映博客发布时的模型表现，不构成对未来模型的预测；博客为 Anthropic 官方资源，模型对比限于其自家模型。

[原文](https://claude.com/resources/articles/how-teams-evaluate-new-models)
