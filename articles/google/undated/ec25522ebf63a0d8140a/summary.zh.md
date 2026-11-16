---
article_id: ec25522ebf63a0d8140a
source_content_hash: f878a9df9db9eae5f89d5637146e0e6454352b179db3b31c98d7edb8afa8bade
generated_at: '2026-11-16T15:47:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f878a9df9db9eae5f89d
source_anchor: This dataset was created for fairness research and
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:25+00:00'
  source_content_hash: f878a9df9db9eae5f89d5637146e0e6454352b179db3b31c98d7edb8afa8bade
  reading_scope: full_text
---

# Open Images Extended - MIAP 人员检测公平性数据集报告

报告介绍 Open Images Extended - MIAP 数据集，用于人员检测的公平性研究与评估。数据集从 Open Images V6 中随机抽取含至少一个人框的 100,000 张图像（训练 70,000、验证 7,410、测试 22,590），共 454,331 个人体边界框，全部由人工标注。每个框除 Open Images V6 的标准属性外，还标注感知性别呈现（predominantly feminine、predominantly masculine、unknown）与感知年龄范围（young、middle、older、unknown），标注者为印度受薪工作人员；young 类别的性别呈现一律记为 unknown。标注分布存在偏斜：性别呈现偏向 predominantly masculine（38.3%）和 unknown（39.5%），年龄范围偏向 middle（51.4%）、older 仅 2.0%。报告指出，被标注为 unknown 的框通常更小（如双属性 unknown 的框中 48.5% 小于图像面积的 1%），且近 100,000 个框在 Open Images V6 中没有对应标注。报告同时声明标签反映的是第三方基于视觉线索的感知而非真实身份，明确禁止用该数据集构建性别或年龄分类器。

**阅读价值：**可用于训练和评测人员/目标检测模型，并按性别呈现和年龄范围分组运行公平性评估；与 Open Images V6 结合使用时可补充其缺失的人体框标注。报告还给出与原数据集联合使用的注意事项（负样本只应取自带图像级负标签的图像）。

**证据与限制：**标签是标注者基于外观的感知判断，不代表真实年龄或性别认同，可能与个体自我认同不一致；数据分布向 masculine、unknown 和 middle 偏斜；数据集不含不含人物的图像样本，用作联合训练时负样本来源受限。

[原文](https://storage.googleapis.com/openimages/open_images_extended_miap/Open%20Images%20Extended%20-%20MIAP%20-%20Data%20Card.pdf)
