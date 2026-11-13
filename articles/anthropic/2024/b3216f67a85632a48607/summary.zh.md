---
article_id: b3216f67a85632a48607
source_content_hash: 26b230593edd243fff57c3549f546c284c66179d3f50e2f8c3954eb1db1514f0
generated_at: '2026-11-13T15:35:34+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 26b230593edd243fff57
source_anchor: 'We compile 2,556 multiple-choice questions and responses from two
  large cross-national surveys:'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:35:34+00:00'
  source_content_hash: 26b230593edd243fff57c3549f546c284c66179d3f50e2f8c3954eb1db1514f0
---

# 衡量语言模型对全球主观意见的代表性

报告构建了GlobalOpinionQA，汇集Pew全球态度调查的2,203道题和世界价值观调查第七轮的353道题，针对一个经过RLHF与Constitutional AI训练的对话模型，将各题选项预测概率与各国受访者的回答比例比较，以1减去Jensen–Shannon距离衡量相似度，再跨题平均，并测试默认提问、指定国家视角及中文、俄语和土耳其语提问三种条件。默认回答更接近美国、加拿大、澳大利亚及部分欧洲和南美国家；指定国家视角可提高总体相似度，却可能强化刻板印象，例如指定俄罗斯视角后，模型对婚前性行为“道德上不可接受”的回答比例达73.9%，而俄罗斯受访者约为31%；改用目标语言也未必使回答最接近相应人群。选项顺序扰动未明显改变主要结论，翻译另经基准测试和母语者抽样检查，但结果仅来自单一模型，国家层面的汇总掩盖了内部意见差异，不能据此认定模型理解了当地文化或能够替代真实民意调查。

**阅读价值：**提供可复用的数据集、概率分布比较指标和三类提示条件，可用于审计模型在主观判断任务中偏向哪些人群，以及检查国家角色提示是否放大刻板印象；也可作为评估多语言训练与多元反馈方案的研究参考。

**证据与限制：**调查原本面向人类，其用于模型评估的构念效度有限，题目以政治政策及地区国家主题为主，且民意会随时间变化。翻译质量仅经基准及抽样验证；英语训练数据与结果偏向之间未建立因果关系，增加多语言数据或多元反馈等改进建议尚未得到系统验证。

[原文](https://arxiv.org/pdf/2306.16388)
