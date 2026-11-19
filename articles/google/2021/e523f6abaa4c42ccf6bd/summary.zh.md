---
article_id: e523f6abaa4c42ccf6bd
source_content_hash: e6d34854cfe938aff97cc2e48e5b21f29b89ad544530c979cd3c2dc9ccf88df7
generated_at: '2026-11-19T05:32:08+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e6d34854cfe938aff97c
source_anchor: Measuring and Improving Model-Moderator Collaboration using
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:32:08+00:00'
  source_content_hash: e6d34854cfe938aff97cc2e48e5b21f29b89ad544530c979cd3c2dc9ccf88df7
  reading_scope: full_text
---

# CoToMoD报告：用不确定性估计衡量与改进模型-审核员协作式内容审核

报告研究人机协作的毒性评论内容审核，提出Oracle-Model Collaborative Accuracy与AUC（OC-Acc/OC-AUC）等外参指标及Review Efficiency内参指标，量化在人工审核容量受限时协作系统的表现。报告构建CoToMoD基准：训练/测试环境为Wikipedia Talk语料（毒性比例约9.6%），部署环境为新闻网站评论语料CivilComments（毒性比例约2.5%），存在分布偏移与类别不平衡。以BERT为基座，比较Deterministic、MC Dropout、Deep Ensemble、SNGP、SNGP Ensemble五种方法，并结合交叉熵与focal loss训练。结果显示，基于不确定性分数的审核策略在多种模型和审核容量范围（0.1%–20%）下一致优于基于毒性分数的策略，模型利用人工审核的效率绝对提升超过30%，协作系统AUROC和AUPRC分别约提升0.01和0.05。测试到部署环境存在明显性能下降（预测AUROC约降0.28，校准AUPRC约降0.05）。

**阅读价值：**可为设计人机协作审核系统提供指标与策略参考：OC-Acc/OC-AUC和Review Efficiency可直接用于评估模型在有容量限制下的人工审核协作表现，不确定性排序策略可作为替代按毒性分数排序的审核优先级方法；代码实现开源在uncertainty-baselines仓库的toxic_comments目录。

**证据与限制：**实验为模拟计算评测，人工审核员被假设为能正确标注的oracle，未验证真实审核员的效果；数据限于Wikipedia Talk与CivilComments两个英文语料，分布偏移设置由时间与主题差异模拟；报告也指出数据集偏差、focal loss在校准上的副作用以及向审核员传达不确定性等问题需进一步研究。

[原文](https://aclanthology.org/2021.woah-1.5.pdf)
