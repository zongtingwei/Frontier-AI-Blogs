---
article_id: 67952d9a918d2536a7bf
source_content_hash: aee139ba002dccce7a27d45f9ba36ebf3bf7270892996ce8f77336c2ae6293f1
generated_at: '2026-11-19T03:45:04+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: aee139ba002dccce7a27
source_anchor: we built the Codex sandbox so Codex can work in your existing environment
  within filesystem and network limits
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:45:04+00:00'
  source_content_hash: aee139ba002dccce7a27d45f9ba36ebf3bf7270892996ce8f77336c2ae6293f1
  reading_scope: full_text
---

# Codex 沙箱内部机制：基于操作系统层的文件与网络权限隔离

博客介绍 OpenAI 为 Codex 代理构建的沙箱机制：不使用虚拟机或容器，而是利用 macOS Seatbelt、Linux bubblewrap 加 seccomp-bpf、Windows MXC 库等操作系统自带沙箱设施，在用户现有环境中限制命令的文件系统读写和网络访问。权限通过可配置的 permission profile 定义，内置 :workspace 配置默认允许工作区内写入、广泛只读访问并禁用网络，企业可用分层配置和 requirements.toml 约束用户选择。网络限制由共享的网络代理按域名规则执行，未匹配请求可转交用户或 auto-review 审批。

**阅读价值：**帮助开发者理解 Codex 命令执行的隔离原理与默认权限取舍，可据此定制 permission profile、用 codex sandbox 命令独立测试权限配置，或将同一沙箱机制用于自己工具（如限制 MCP 服务器的写路径和网络）。

**证据与限制：**沙箱只是纵深防御的一层，博客明确指出恶意操作仍可能发生（如在 Git 忽略的 node_modules 中注入代码）；部分程序不遵循代理环境变量，广泛通配符规则仍可能允许 DNS 外泄；macOS Seatbelt 已被 Apple 标记弃用，Windows MXC 迁移仍在进行中。

[原文](https://openai.com/index/inside-the-codex-sandbox)
