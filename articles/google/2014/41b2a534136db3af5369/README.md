# 用机器学习优化数据中心能效

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2014.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2014-05-28

博客介绍Google数据中心团队工程师Jim Gao通过20%项目开发的机器学习模型，用于预测并改进数据中心能效。该模型分析IT负载、室外气温、冷却设备设置等运行数据（PUE每30秒测算一次），预测PUE的准确率达99.6%；团队曾据此在服务器临时下线时调整冷却配置，降低了该时段对PUE的影响。Google同时发布了相关白皮书。

### 用途

了解机器学习用于数据中心能效优化的早期实践方法，白皮书可供其他数据中心运营者参考复现。

### 证据与限制

结果为Google自报的模型准确率与个别案例，博客未披露长期节能数据；文中称Google数据中心能耗约为典型数据中心一半，属其自述。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/better-data-centers-through-machine)
