---
article_id: 87a94bee88335bca7cda
source_content_hash: 2448da4a31370013b8dafc3636dab2afafb5b3134fe24a7e44a9bc93f522a1e1
generated_at: '2026-12-16T04:23:49+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2448da4a31370013b8da
source_anchor: we experimentally identified three liquid electrolytes with both high
  ionic conductivity and anion-concentrated solvation structure
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:49+00:00'
  source_content_hash: 2448da4a31370013b8dafc3636dab2afafb5b3134fe24a7e44a9bc93f522a1e1
  reading_scope: full_text
---

# 液态电解液配方统一预测与生成框架技术报告

报告提出一个统一框架，整合正向预测模型与逆向生成模型用于液态电解液配方设计。预测部分分三阶段：基于超过24万条单分子数据（涵盖熔点、粘度等11种性质）预训练GNN（基于改进EGT架构）学习分子嵌入；用10万余次OPLS力场全原子MD模拟数据（104,657个配方）预训练置换不变的电解质级聚合模型；再用10,407条实验电导率数据（62种溶剂、17种锂盐）微调，并嵌入经验方程以物理约束电导率对温度与盐浓度的依赖（含Walden规则粘度先验）。微调后电导率预测R²=0.985，阴离子配位比（anion ratio）预测R²=0.953。生成部分用基于预测模型合成数据训练的条件DDPM扩散模型，按目标电导率与阴离子比生成电解质嵌入，经解码器还原为分子及其摩尔比（BoM向量），并用分类器引导扩散（CGD）施加基础配方约束——EC>20%约束下成功率提升约30倍，EC/DMC/EMC各>20%约束下提升至少三个数量级。实验验证中，11个生成配方里10个电导率落在目标范围，三个约15 mS/cm的配方Raman光谱FSI⁻峰右移，显示阴离子富集溶剂化结构，如MA/DEC/EA/EMC/LiFSI。

**阅读价值：**可用于了解分子混合物性质预测与生成的完整工作流设计：物理先验（置换不变性、经验温度-浓度方程）如何嵌入模型架构，MD模拟数据如何用于预训练以扩展化学空间覆盖，以及扩散模型在多目标、多约束配方设计中的落地方式。数据与模型权重在HuggingFace公开，代码在Github公开，可复现或迁移到其他多组分化学体系。

**证据与限制：**阴离子比只是界面稳定性的间接代理指标，库仑效率数据仅数百条，报告未直接测量电池循环性能；Raman峰移仅为溶剂化结构的定性证据，未量化阴离子配位比。生成模型在固定分子空间内运作（62溶剂、LiPF6与LiFSI两种盐），训练数据固定于10 mol%盐浓度与25°C；目标性质处于数据分布尾部（如30 mS/cm）时生成精度与多样性下降。模型未考虑化学稳定性、反应性与溶解度——实验中DOL/LiFSI体系及10个生成配方因聚合或结晶被判为不可靠数据。MD电导率计算方法（NE与Mistry法）本身有简化假设。实验验证由外部公司（HEFEI FANGTIYA LLC）进行，验证规模较小（18个配方）。ByteDance Inc.持有相关知识产权。

[原文](https://arxiv.org/pdf/2504.18728)
