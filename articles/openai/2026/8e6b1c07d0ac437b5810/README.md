# Mazda 与 OpenAI 用 Astra 探索汽车气动与碰撞安全设计优化

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-09

博客介绍 OpenAI 与 Mazda 的合作：Forward Deployed Engineers 与 Mazda 碰撞安全及空气动力学团队合作，用 Astra 在 Siemens NX 建模、HyperMesh 网格划分并运行碰撞与 OpenFOAM 气动仿真并自主迭代。仿真中防撞罐能量吸收接近矩形坯料两倍且重量更轻、峰值力相同；face upper 面板约 24 小时内测试数十个设计，局部压力亏损较量产面板降低 12.8%，但整车更高保真仿真显示总阻力反而上升。团队还用四组各四智能体优化 2017 Mazda CX-5 气动，OpenFOAM 仿真估计阻力降低 9.3%；基于 DrivAerML 数据集训练代理模型后，Astra 阻力预测误差从零样本的 5.7% 降至 0.95%（400 辆车数据），并在四小时搜索 1,200 多个设计中找到预测整车阻力降低 8% 的方案。

### 用途

展示 AI 智能体在设计、网格划分、仿真与优化闭环中的具体工作流，包括多智能体并行协作、共享消息板和代理模型加速优化的方法，可为工程仿真自动化和“代理误差利用”这一研究挑战提供参考。

### 证据与限制

所有性能改进（能量吸收、压力亏损、9.3% 与 8% 阻力降低等）均为仿真或代理模型预测结果，博客未报告物理样机或风洞实验验证；防撞罐为单部件仿真结果；整车阻力上升的案例说明部件级优化不能直接推断整车收益。

[原文](https://openai.com/index/mazda-openai-automotive-design-astra)
