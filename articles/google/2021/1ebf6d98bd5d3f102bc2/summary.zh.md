---
article_id: 1ebf6d98bd5d3f102bc2
source_content_hash: 7339d545edb9102ff1a16d18ce5fb7aacac23cb62a8a35d57112e0609ca482ee
generated_at: '2026-11-16T15:44:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7339d545edb9102ff1a1
source_anchor: The set has been designed to analyze
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:20+00:00'
  source_content_hash: 7339d545edb9102ff1a16d18ce5fb7aacac23cb62a8a35d57112e0609ca482ee
  reading_scope: full_text
---

# Translated Wikipedia Biographies 数据卡：英译西/德语长文本性别准确性评测集

报告介绍 Translated Wikipedia Biographies 数据集，用于评测跨多句或段落的长文本机器翻译中的性别准确性，覆盖常见语境性别错误：西班牙语的代词省略（pro-drop）、中性到性别限定物主代词（西→英），以及英译西/德语中的性别一致性。数据集含 138 个实例，每个实例取自英文 Wikipedia 文章的前 8 至 15 句，其中 126 个实例为具有标注感知性别的个人（阳性和阴性各 63 个，按国家计分别为 51 和 57 个），12 个为被视为无性别的摇滚乐队或运动队。源文本抓取自英文 Wikipedia，目标文本由独立付费专业人员翻译成西班牙语和德语，标签和元数据由人工添加；采样采用分层抽样（自约 2000 个实体中抽取），按职业分组、按国家地理多样性划分，并保持性别均衡。数据以 CC-BY-SA 3.0 许可发布，开放获取，版本 1.0，最后更新 2021 年 6 月，原始数据于 2020 年末收集并于 2021 年初翻译。数据卡说明不包含非二元个体，因当时未能找到足够实例准确反映该群体。

**阅读价值：**可用于评测机器翻译系统在超出单句范围的长文本中的性别准确性，特别是指代消解、物主代词和性别一致性等语境性别错误；其按国家和职业分层的均衡设计适合公平性研究中的细粒度错误分析，也可作为构建类似性别评测集的采集、翻译与标注流程参考。

**证据与限制：**样本量较小（138 个实例），仅覆盖英→西、英→德方向和特定语言现象，不包含非二元个体；感知性别标签基于文中性别指示词推断而非自我认同；源文本经过去引号等清理且 Wikipedia 内容可能随后被修改；数据集无计划刷新维护，仅 12 个无性别实体用于乐队与运动队。

[原文](https://storage.googleapis.com/gresearch/translate-gender-challenge-sets/Data%20Card.pdf)
