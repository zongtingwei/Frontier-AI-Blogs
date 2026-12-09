---
article_id: eb6de3bfde6db9e8856d
source_content_hash: 4b53d2146a64f483fa6923346ba8dff3fe00561b3e6579034748e3de000734f0
generated_at: '2026-11-16T15:43:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4b53d2146a64f483fa69
source_anchor: probes fail to generalize under important production distribution shifts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:25+00:00'
  source_content_hash: 4b53d2146a64f483fa6923346ba8dff3fe00561b3e6579034748e3de000734f0
  reading_scope: full_text
---

# Google DeepMind报告：为Gemini构建生产级激活探针以检测网络攻击滥用

报告介绍Google DeepMind在Gemini 2.5 Flash上部署激活探针检测网络攻击滥用输入的案例研究。针对探针在短上下文训练后无法泛化到长上下文等生产分布偏移的问题，报告提出MultiMax探针架构（用硬max替代softmax聚合，避免长上下文中少量恶意内容信号被稀释）和Max of Rolling Means注意力探针，仅用短上下文数据训练即接近需直接长上下文训练（成本高22倍）的注意力探针性能；还用AlphaEvolve自动化架构搜索，约2500个候选架构缩小了注意力探针基线约50%的测试误差差距。主要评测在网络安全误用域，包含短/长上下文、多轮、越狱与自适应红队数据集。最优探针测试误差2.5%左右，超过Gemini 2.5 Flash Lite并接近Flash（2.04%）和Pro（2.21%），推理成本低约4个数量级；探针-LLM级联在仅调用LLM不到10%的情况下FNR低于单独用LLM。这些发现支撑了误用缓解探针在面向用户的Gemini实例中的部署。

**阅读价值：**为前沿模型开发者提供部署激活探针作误用缓解的具体方法：新探针架构设计、级联分类器的阈值选择算法（O(N log N)计算最优Pareto前沿）、多随机种子训练与架构搜索优先的实践建议、AlphaEvolve自动化安全研究的经验（含奖励黑客等环境鲁棒性问题）、以及单层探针激活存盘等基础设施建议。

**证据与限制：**评测集中在网络攻击误用域，报告称许多发现可迁移但未在其他域充分验证。所有方法对预存越狱仍有至少1%的攻击成功率，报告承认远未达到对抗鲁棒性，且其技术不能显著降低自适应对抗攻击成功率。级联分类器多数工作点误差条较宽、置信区间重叠，方法排序需谨慎解读。附录A在Gemma-2 9B与开源数据集（训练、验证/测试与部署分布一致、无分布偏移）上验证架构排名，注意力探针在这些同分布数据集上表现好，但不能证明其在分布偏移场景（如主实验的长上下文）下的泛化能力。报告仅监控模型输入，不覆盖模型输出和rollout中途检测；部分结果误差条大，难以推荐单一最优探针架构。

[原文](https://arxiv.org/pdf/2601.11516)
