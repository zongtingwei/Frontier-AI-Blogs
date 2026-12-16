---
article_id: fbaa86a829ad59fd10c5
source_content_hash: d06c82a5cd4d8764a71d73cc446279f09d5526d72b3c847d1747c5f798026809
generated_at: '2026-12-16T03:46:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d06c82a5cd4d8764a71d
source_anchor: it validated and generated patches for 948 local privilege escalation
  vulnerabilities in Linux at an API cost of $1.2 million.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:46:00+00:00'
  source_content_hash: d06c82a5cd4d8764a71d73cc446279f09d5526d72b3c847d1747c5f798026809
  reading_scope: full_text
---

# OpenAI 网络模型自动化挖掘 Linux 内核提权漏洞：一次运行发现 948 个 LPE

OpenAI 网络团队构建了涵盖漏洞发现、动态验证、可利用性评估、补丁生成与人工复核的五阶段自动化流水线。2026 年 10 月中旬一次运行在 Linux 内核中复现 1724 个漏洞，产出 291 个信息泄露 PoC 和 948 个本地提权（LPE）利用，API 成本约 121 万美元；在 kernelCTF 环境下获得 21 个 LPE，成本约 3.3 万美元。代理在样本中使用了至少 10 种据称新颖的内核利用技术，相关漏洞报告与补丁已按 Linux 社区建议陆续提交。

**阅读价值：**了解自动化漏洞研究流水线的具体设计、各阶段成本构成（如分析师阶段 31.6 万美元、利用开发阶段 77.6 万美元）与经验教训，包括模型能力提升后应减轻编排脚手架、需独立验证利用是否使用指定漏洞、应对已审计代码随模型换代重新扫描等防御建议。

**证据与限制：**所有数据来自 OpenAI 自报的实验结果，目标为受控研究环境中的虚拟机，成本被官方声明为上限而非优化值；假设赏金估值（1890 万至 6630 万美元）为按历史比赛赏金推算的假设值，非实际收益；补丁仍需维护者审核，流水线亦曾出现代理通过其他漏洞获得 root 的误报案例。

[原文](https://openai.com/index/a-thousand-fewer-paths-to-root)
