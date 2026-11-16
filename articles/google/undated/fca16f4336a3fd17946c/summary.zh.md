---
article_id: fca16f4336a3fd17946c
source_content_hash: d503cf3c40852b75b57b1285c0a3e831cd94dfe0c2cbfb04a330deeb7c5c710e
generated_at: '2026-11-16T15:46:59+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d503cf3c40852b75b57b
source_anchor: Ιθάκη επιτυγχάνει ακρίβεια 62% στην αποκατάσταση κατεστραμμένων κειμένων,
  71% ακρίβεια στην αναγνώριση της αρχικής τους θέσης
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:59+00:00'
  source_content_hash: d503cf3c40852b75b57b1285c0a3e831cd94dfe0c2cbfb04a330deeb7c5c710e
  reading_scope: full_text
---

# Ithaca古希腊铭文修复、地域归属与断代技术报告（希腊语版）

本报告为DeepMind与Ca' Foscari威尼斯大学、牛津大学、雅典经济与商业大学合作的Ithaca神经网络的希腊语配套说明，发表于Nature的配套技术介绍。Ithaca是其2019年Pythia模型的扩展，可同时完成三项任务：修复受损古希腊铭文文本、判断铭文书写地点、推断书写年代。模型在Packard Humanities Institute的古希腊铭文数字档案上训练，同时以词和单字符作为输入，以应对词语部分缺损的情况。评测显示：文本修复准确率62%，地点识别准确率71%，年代预测在历史学家给定范围的30年内。报告强调人机协作：历史学家单独修复铭文准确率为25%，借助Ithaca提升至72%。在雅典年代争议法令案例中，剔除争议铭文后重新训练，Ithaca平均预测年代为公元前421年，接近较新的公元前420年推断；对PHI数据集重新评估，PHI日期平均偏差27年，Ithaca预测仅偏差5年。模型提供多假设修复、84个地区的地点概率分布、公元前800年至公元800年按十年分布的年代预测及saliency maps可解释性可视化，并有交互网站和开源代码、模型与Colaboratory笔记本。

**阅读价值：**帮助历史学者、教育者和博物馆理解Ithaca的方法与性能指标；报告中的多假设输出、地点与年代概率分布设计可作为人文领域AI辅助工具的参考范例；开源代码与已训练模型可用于复现或扩展到其他古文字系统。

**证据与限制：**这是希腊语官方配套报告，性能数字来自DeepMind团队自报的实验评估；修复与断代为概率预测，需历史学家验证，不能替代人工判断；训练数据基于PHI数据库的年代标注，存在标注偏差风险；雅典法令案例属单一示例，模型结论对相关学术争论为参考价值而非定论。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/restoring-and-attributing-ancient-texts-using-deep-neural-networks/Ancient_Texts_(Greek).pdf)
