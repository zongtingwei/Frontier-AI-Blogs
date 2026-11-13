---
article_id: 0b8dc2473cab870ca249
source_content_hash: 3c04110594a2b4b3ab977a5ab5d08671e67b408e5be7141443d00dc7bde2f5e6
generated_at: '2026-11-13T06:18:53+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: dfe5d3fa72944f
source_anchor: 'each GeneBench-Pro problem is built synthetically: we know the full
  causal structure'
validation: schema, Chinese text, exact source anchor, source version
---

# GeneBench-Pro：评估计算生物学研究判断能力

文章介绍 GeneBench-Pro，以129道合成数据题评估代理在计算生物学中诊断数据、修正假设并选择分析路径的能力，覆盖10个领域。题目依靠已知数据生成过程进行确定性评分，其中82题送交外部专家审阅，10题公开。官方报告 GPT-5.6 Sol 在最高推理档通过率为28.7%，Pro 模式为31.5%，说明模型虽有进步，仍难以可靠完成从探索到最终推断的全过程。

**阅读价值：**适合参考其合成数据、错误分析消融和专家审阅设计，构建能区分代码执行能力与科学判断能力的评测，并定位数据质量诊断方面的弱点。

**证据与限制：**合成题表现不能直接外推到真实科研、湿实验或临床决策。人工耗时来自专家估计，成本比较不是实测效率试验；年底可能饱和属于预测，当前通过率也不足以支持替代专家。

[原文](https://openai.com/index/introducing-genebench-pro)
