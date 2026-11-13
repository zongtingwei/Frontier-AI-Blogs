---
article_id: 4a3442a5ca8c193564d3
source_content_hash: 0a8342b22266f6152213bd16b91e80f57b2fd67984a1b5a78c3c420245766fa5
generated_at: '2026-11-13T06:57:58+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 981f46b368a80c
source_anchor: A process could ignore the environment, bypass PATH, or just open sockets
  directly
validation: schema, Chinese text, exact source anchor, source version
---

# 为 Windows 上的 Codex 构建安全有效的沙箱

文章回顾 Windows 版 Codex 沙箱的设计：早期方案用合成 SID、写受限令牌和 ACL 约束文件修改，但依赖代理环境变量阻断网络容易被绕过。最终采用需管理员权限初始化的方案，创建独立在线与离线账户，用 Windows Firewall 限制离线账户出站流量，并由专用运行器启动受限命令。主程序保持非提权运行，代价是更复杂的账户、权限与安装维护。

**阅读价值：**提供把操作系统权限机制组合成智能体执行边界的具体案例，解释为何环境变量、单一程序防火墙规则或普通应用沙箱不足以覆盖开放式开发任务。

**证据与限制：**这是当时实现的工程说明，没有给出独立安全审计或攻击测试结果；仍需修改主机 ACL，初始化成本、读取权限覆盖及规则调整复杂度并未消失。

[原文](https://openai.com/index/building-codex-windows-sandbox)
