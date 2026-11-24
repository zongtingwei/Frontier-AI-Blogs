---
article_id: 47e5e195e412074182a9
source_content_hash: 7d999df0d2c8dfedff6b6674d607cf5256b9e29f9353011b5e656a394b60b403
generated_at: '2026-11-24T06:25:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7d999df0d2c8dfedff6b
source_anchor: Sergey Shirobokov1,∗,† , Ben Jaderberg1,∗,† , Katerina Hristova‡,∗
  , George Tsoukalas1,∗ , Johannes Bausch1,∗ ,
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:25:40+00:00'
  source_content_hash: 7d999df0d2c8dfedff6b6674d607cf5256b9e29f9353011b5e656a394b60b403
  reading_scope: full_text
---

# 用AI自动发现经形式化验证的量子程序（技术报告）

该报告介绍一套构建在 Lean 定理证明器中的量子程序验证库，基于经典-量子 Hoare 逻辑（QHL），形式化 correctness（Hoare 三元组、最弱前置条件）与资源成本（逻辑比特数 Q 乘 T 门数 Q·T）。研究人员撰写含 sorry 占位符的规范文件，启动 Gemini 4 智能体团队迭代搜索候选算法并给出机器验证的证明；团队通过共享 wiki（存已验证解、可复用引理与死路笔记）和定时线上会议（交流未验证猜想）协作，外部验证器用 Lean Comparator 对照冻结规范复核每次提交，防止削弱定理、加公理等钻空子行为。在五个问题上取得验证结果：并行 Grover 搜索在找任一目标最多提速 1.22×、找全部目标最多 2.57×（按期望并行查询轮数）；25 位定点 arcsin 时空成本从 >1.08×10^8 降至 3.70×10^5（约 290×）；三个科学应用中，氢的 α 粒子阻止本领（惯性约束聚变）降低 11.8×（4,338 比特）、C23H20N3O 非 Born–Oppenheimer 动力学降低 8.22×（6,033 比特）、细胞色素 P450 能量估计降低 2.49×（333 比特）。跨团队协作统计：三个科学应用中平均 61% 的成本降低来自团队内部、15% 来自 wiki、24% 来自会议。报告强调，若结果可经经典模拟（如 kickmix 限制下的 arcsin）可先用数值测试，但大规模或渐近算法必须依赖形式化证明。

**阅读价值：**了解如何将形式化验证与多智能体 LLM 搜索结合用于量子算法资源削减；可参考其规范—验证—协作工作流设计、Q·T 成本基准（含五个问题的基线对比数值）与防作弊验证管线；Lean 库、规范与已验证解已开源在 Google DeepMind 的 formal-quantum-computation 仓库，可用于复现或扩展类似发现流程。

**证据与限制：**所有改进均为逻辑层面的资源估计对比，报告自述端到端模拟仍远超早期容错量子计算机资源，未在真实硬件上运行；改进幅度取决于所写规范，智能体无法超越规范优化（如固定 DFTHC 分解排除了表征方法改进）；会议中交流的猜想需经独立验证才算结果，跨团队贡献归因存在交叉难以精确切分；报告日期为 2026 年，结论以当时报告为准。

[原文](https://arxiv.org/pdf/2611.09822)
