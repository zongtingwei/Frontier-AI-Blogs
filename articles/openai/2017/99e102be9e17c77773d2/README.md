# OpenAI介绍完全在模拟中训练并部署到实体机器人的Spam检测系统

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-04-01

OpenAI官方博客介绍了一个仅在仿真环境中训练、部署到实体机械臂上的Spam罐头检测系统。方法采用domain randomization：在模拟场景中随机变化颜色、纹理、光照和相机设置，生成足够多样的数据，使基于VGG16架构的神经网络能在真实图像中预测Spam的精确3D位置。该网络在真实环境中可检测随机摆放、从未见过的干扰物品中的Spam。

### 用途

展示了domain randomization在杂乱场景中实现sim-to-real迁移的具体做法，对研究模拟数据训练机器人感知系统的读者有直接参考意义，可复现其随机化训练思路。

### 证据与限制

任务仅限检测单一物品（YCB数据集的Spam模型），范围窄；博客未报告量化检测精度或成功率数据；扩展到检测phishing等仅列为未来计划，未有结果。

[原文](https://openai.com/index/spam-detection-in-the-physical-world)
