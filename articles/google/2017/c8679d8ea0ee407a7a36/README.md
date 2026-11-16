# DeepMind开源TensorFlow神经网络库Sonnet

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-04-07

博客宣布当时开源基于TensorFlow的Sonnet，以面向对象模块构建神经网络，并在同一模块后续调用时自动复用变量。它支持模块内部声明或构造时传入子模块，也能处理任意嵌套的Tensor结构，便于替换RNN状态表示；Sonnet模型可与原生TensorFlow及其他高层库混用。DeepMind称此前论文代码已含初步版本，并计划持续同步内部版本。

### 用途

适合了解早期TensorFlow高层模块化设计，尤其是透明变量共享、层级子模块复用和嵌套Tensor工具对研究代码组织与实验修改的作用。

### 证据与限制

这是围绕当时TensorFlow生态的历史发布说明，不构成当前兼容性、维护状态或功能可用性的保证；文中没有基准数据，训练加速描述针对DeepMind转用TensorFlow的整体经验。

[原文](https://deepmind.google/blog/open-sourcing-sonnet-a-new-library-for-constructing-neural-networks)
