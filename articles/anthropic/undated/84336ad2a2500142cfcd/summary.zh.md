---
article_id: 84336ad2a2500142cfcd
source_content_hash: 9c53ac6ed3b44bfaeb077f281cfbcd7524805ddbe35c66550fe10ebea35b49bf
generated_at: '2026-11-13T15:11:21+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9c53ac6ed3b44bfaeb07
source_anchor: "This immediately\n     leads to a factor-of-256 reduction in the number\
  \ of key guesses required"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:11:21+00:00'
  source_content_hash: 9c53ac6ed3b44bfaeb077f281cfbcd7524805ddbe35c66550fe10ebea35b49bf
---

# Möbius Bridge：利用 AES S-box 代数结构改进 7 轮单钥密钥恢复攻击（技术报告）

报告提出“Möbius 桥”技术，利用 AES S-box 在 GF(2^8) 上“先求逆再仿射变换”的代数结构，构造对仿射作用不变的指纹，使 7 轮 AES-128 的 meet-in-the-middle 攻击无需枚举倒数第二轮密钥字节 u5[0]。相比 DFJ13 攻击（2^105 选择明文、2^99 时间、9 字节密钥猜测），在线密钥猜测从 2^96 降至 2^88（256 倍缩减）。为实现该指纹，报告给出幂和比 Im,n 指纹、χ-规范化指纹及打包幂表、DDT-Gray 码遍历、S-box 缓存等优化，把攻击时间降到 2^89.3 至 2^91.4（取决于记账方式）；平衡复杂度变体达 max(D,T,M)=2^96.3。验证包括：3×10^9 样本测指纹碰撞熵、2^32 错钥枚举实验、Lean 形式化证明 χ* 轨道碰撞上界、SR(7,2,2,6) 小规模端到端密钥恢复（50/50 成功），以及在真实 AES 上放宽两处假设的端到端验证（50/50）。报告声明核心技术由大语言模型 Claude Mythos Preview 自主发现，人类作者负责验证。

**阅读价值：**可了解 7 轮 AES-128 meet-in-the-middle 攻击的最新复杂度边界、利用 S-box 代数结构消除密钥字节猜测的具体构造（幂和比与 χ-规范化两种指纹）、以及针对不可实际执行的攻击如何组合数值实验、小规模密码端到端验证和 Lean 形式化证明来建立正确性信心的完整方法论；对密码分析研究和 LLM 辅助科研的验证流程均有参考意义。

**证据与限制：**改进针对 7 轮 AES-128 单钥设置；完整攻击需约 2^105 明文和 ≥2^89 时间，无法实际端到端执行，端到端验证依赖“已知密钥预构真实表项”和“用密钥指定参考消息”两处放宽。复杂度基于 S-box 查表计数约定（一次加密 160 次查表），实测周期数计的收益约低 1 比特；错钥随机化依赖启发式假设，Lean 定理只覆盖均匀分布下的全 256 位轨道，不适用于截断后的 13 字节密钥。L 辅助研究的结论属作者自述。

[原文](https://assets.claude.com/c88771e1bf5ee8885349eed05e5484c0e5f7e02b.pdf)
