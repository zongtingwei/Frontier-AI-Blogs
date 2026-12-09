---
article_id: bca5bf63b0e2abb5a0fd
source_content_hash: 007d888a3ac91e87151f306e01bafb053b7ec162442be2b078c9525361d2dbf7
generated_at: '2026-12-09T00:48:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 007d888a3ac91e87151f
source_anchor: will prohibit using Claude to develop novel or improved methods to
  break widely used cryptography
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:48:35+00:00'
  source_content_hash: 007d888a3ac91e87151f306e01bafb053b7ec162442be2b078c9525361d2dbf7
  reading_scope: full_text
---

# Claude 更新使用政策与密码分析网络安全防护措施

官方宣布扩展网络安全防护并更新使用政策，禁止使用 Claude 开发或改进破解广泛使用密码学的方法，或求解其安全性所依赖的数学问题。新防护已在 Claude Opus 5.5、Fable 5.2 与 Mythos 5.2 上生效，预计影响 Opus 上不到 0.006% 的会话，适用于包括 Cyber Verification Program 成员在内的所有客户。官方说明这些限制不针对给应用添加加密、开发非密码学量子算法或修复加密代码缺陷等正当用途。

**阅读价值：**帮助密码学相关研究者和开发者了解哪些请求会被拦截：包括针对现行标准算法、后量子替代算法或安全通信协议设计的攻击研究；同时明确修复过时密码套件、弱随机种子等漏洞仍被允许。误报可通过 Claude Code 中的 /feedback 反馈。

**证据与限制：**防护可能误拦合法工作，包括新密码学设计及与其重叠的数论、计算复杂度理论等数学研究；官方表示会持续优化以减少误报。预期影响比例 0.006% 为当时官方估计。

[原文](https://claude.com/changelog/cyber-safeguards-cryptanalysis)
