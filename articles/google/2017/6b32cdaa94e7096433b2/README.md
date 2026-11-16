# Kewpie 用 TensorFlow 检测食品原料缺陷

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-07-25

Kewpie 博客介绍其使用 TensorFlow 检查食品原料质量，先以婴儿食品用 diced potatoes 为对象，输入超过 18,000 张生产线照片。团队将任务设计为无监督异常检测，只需学习合格原料，再识别不匹配样本；在 Tosu 工厂原型测试中，系统以接近完美的准确率挑出缺陷，但仍由员工复检。

### 用途

可参考在缺陷样本稀缺、原料种类多且需高速检测的生产线上，将监督分类改为基于正常样本的异常检测，并采用机器与人工复核结合的质量控制流程。

### 证据与限制

“接近完美的准确率”是 Kewpie 对早期原型的自述，未提供数据集划分、误报漏报、基准方法或独立验证；当前案例主要针对切丁土豆，不能外推到其他原料或工厂。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/how-ai-can-help-make-safer-baby-food-and-other-products)
