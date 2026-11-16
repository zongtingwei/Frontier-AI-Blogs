# 用TensorFlow制作石头剪刀布机器

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-10-27

博客介绍一项亲子项目：在塑料手套安装三个弯曲传感器，由Arduino将电压信号转为三个数值，TensorFlow用线性模型学习这些数值与石头、剪刀、布手势的对应关系。识别姿态后，Servo控制机械手作出获胜动作，硬件还采用littleBits组件。

### 用途

为传感器分类和编程教学提供可复现思路，展示如何以简单线性模型替代手工设定多种手势规则，并连接识别结果与机械控制。

### 证据与限制

属于个人示范项目，未报告训练数据量、准确率或不同使用者下的鲁棒性；减少编码和加快计算只是概括性说明，并非量化评测。

[原文](https://blog.google/innovation-and-ai/products/tensorflow-lends-hand-build-rock-paper-scissors-machine)
