---
article_id: 0cc1c74ba5092971335d
source_content_hash: ec4d9aec7a52a5acede1d125b7ffbededb1353d30f3694abda65bb478093abc5
generated_at: '2026-11-13T08:16:50+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 5879855f85d9b3
source_anchor: we cannot claim to have conclusively put the blame on Adam
validation: schema, Chinese text, exact source anchor, source version
---

# Transformer 残差流中的特殊基底

文章研究 Transformer 残差流为何在特定坐标上出现异常大激活，并以逐 token 跨坐标峰度及随机旋转检验基底偏好。在约两亿参数模型中，修改归一化及分离计算与残差流基底的实验显示，模型无需这种偏好也能正常训练和运行，且重尾现象更贴近计算基底。作者据此反对 LayerNorm 与浮点精度是主要原因的解释，暂将 Adam 的逐维归一化列为最有力候选机制。

**阅读价值：**为研究表征坐标依赖提供峰度与旋转实验思路，并帮助区分模型功能所需结构和训练过程产生的坐标偏好。

**证据与限制：**实验集中于特定模型与训练设置；尚未通过替换优化器或单独旋转 Adam 状态确认因果关系。峰度接近3也不能充分证明不存在特殊基底。

[原文](https://transformer-circuits.pub/2023/privileged-basis/index.html)
