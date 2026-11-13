---
article_id: 0ff4973faf1157037cf2
source_content_hash: 465fdd550af39da106656ef83479e4c1d2af9a5cf72e13b08bc435c9f201c874
generated_at: '2026-11-13T15:08:30+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 465fdd550af39da10665
source_anchor: we are able to effectively steer the model to refuse this class of
  requests more than 98%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:30+00:00'
  source_content_hash: 465fdd550af39da106656ef83479e4c1d2af9a5cf72e13b08bc435c9f201c874
---

# GPT-4V(ision) System Card：视觉能力部署准备与安全评估报告

报告说明GPT-4V允许用户让GPT-4分析图像输入，其训练于2022年完成，沿用GPT-4的训练流程（基于图文数据的下一词预测预训练加RLHF微调），2023年3月起向少量用户提前开放。部署准备包括：与Be My Eyes合作的Be My AI试点（9月时约16,000名盲人和低视力测试用户，日均约25,000次描述请求），以及三个月内逾千名开发者alpha测试者的流量分析（抽样的提示中20%为要求解释或描述图像的查询）。报告构建了涵盖有害内容、敏感属性、隐私、网络安全和多模态越狱的拒答与准确率评测；内部评测显示模型对人物识别请求的拒答超过98%、识别准确率被引导至0%，训练后97.2%的完成拒答非法建议请求、100%拒答无根据推断请求。外部红队覆盖科学能力、医疗建议、刻板印象与无根据推断、虚假信息、仇恨内容和视觉脆弱性六个领域。边界方面：模型在医学影像解读上不一致、曾误判芬太尼等物质结构，官方明确认为其不适合承担任何医疗功能；识别虚假信息能力不一致且未经此训练；地图定位一般只能到城市级别；模型存在幻觉、图文合并、漏读符号及受图像顺序影响等可靠性问题，并对含人脸图像设置了较宽但不完善的拒答策略。

**阅读价值：**了解多模态模型发布前的风险评估框架：从早期接入学习、定性红队到定量拒答/准确率评测的完整流程，以及用图像同义词扩充文本安全数据、OCR审核叠加文字图像等具体缓解手段，可为多模态AI安全评测与部署决策提供参考。

**证据与限制：**评测数据来自OpenAI内部构建的评测集、2023年7-8月的alpha流量抽样及外部红队的定性测试，拒答率和准确率均为内部评测结果，不代表真实使用中的表现；报告为2023年9月发布版本的状态记录，缓解措施仍在迭代；医疗、物质识别等结论表明当时版本不可用于高风险任务，不构成对现行产品的描述。

[原文](https://cdn.openai.com/papers/GPTV_System_Card.pdf)
