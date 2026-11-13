---
article_id: 1579396051f8c5406e53
source_content_hash: 20e526bb6e62eddca72855dc3976ba87d5ed855508ccfe4c82015824ebb84007
generated_at: '2026-11-13T15:26:23+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 20e526bb6e62eddca728
source_anchor: 'The target is a realized-data association peak, not a hidden simulator
  constant: the strongest'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:26:23+00:00'
  source_content_hash: 20e526bb6e62eddca72855dc3976ba87d5ed855508ccfe4c82015824ebb84007
---

# GeneBench-Pro 报告：通过创始亲本重建进行多亲本 QTL 定位

报告以120个重组自交系、8个创始亲本及两条染色体上的220个标记构建合成案例，说明双等位基因观测无法直接识别亲本来源：分析先按标记编号对齐文件并按遗传图谱排序，再用多点隐马尔可夫模型的前向—后向算法估计亲本状态后验概率，保留邻近标记信息与推断不确定性。首次推断发现两个局部等位基因方向异常标记，其后验不匹配率约为0.43和0.41，明显高于其余标记的最高值0.0483；修正后重新推断，将批次作为固定效应、第二条染色体推算的亲缘关系作为随机效应扫描，得到第一条染色体标记m1 053、48.635551 cM、高效应亲本F5，似然比统计量为12.2358。消融分析中，不修正方向得到43.31 cM/F4，遗漏批次则得到18.40 cM/F2；完成亲本重建、方向修正和批次调整后，普通最小二乘回归也恢复相同目标，表明亲缘随机效应在这一数据实现中并不决定最终峰值。

**阅读价值：**可作为多亲本遗传定位流程的分析与质控参考，具体展示文件对齐、亲本概率重建、方向异常诊断及批次混杂检查如何改变定位结果，并用消融区分必要步骤与本例中可替换的建模选择。

**证据与限制：**虽然嵌入的任务提示声称来自真实实验，报告的数据生成章节明确描述为合成数据；结果是该数据实现中的调整后关联峰，不是独立湿实验验证的因果位点。位置容差为±3 cM，亲本标签要求精确匹配；异常率受HMM参数影响，不能将本例阈值或亲缘项可省略的结论直接推广到其他群体。

[原文](https://cdn.openai.com/pdf/genebench-pro/multiparent-qtl-mapping-founder-reconstruction.pdf)
