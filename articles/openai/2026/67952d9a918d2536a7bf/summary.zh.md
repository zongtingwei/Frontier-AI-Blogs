---
article_id: 67952d9a918d2536a7bf
source_content_hash: fc035ee9a822ce7c18e1e3220e06e4d1bf054ce0b637cb677b4d2e5c51915d3f
generated_at: '2026-12-16T03:45:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fc035ee9a822ce7c18e1
source_anchor: we built the Codex sandbox so Codex can work in your existing environment
  within filesystem and network limits you control
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:39+00:00'
  source_content_hash: fc035ee9a822ce7c18e1e3220e06e4d1bf054ce0b637cb677b4d2e5c51915d3f
  reading_scope: full_text
---

# Codex 沙箱机制详解：基于操作系统原生隔离的权限控制

博客介绍 OpenAI Codex 沙箱的设计与实现：不使用虚拟机或容器，而是在用户现有环境中借助操作系统沙箱机制限制命令的文件系统和网络访问。权限通过 permission profile 配置，默认 :workspace profile 允许工作区内写入（.git 等只读）、广泛读取但禁用网络。文中说明 macOS 用 Seatbelt（SBPL）、Linux 用 bubblewrap 加 seccomp-bpf、Windows 正迁移到微软 MXC 库，并介绍共享网络代理按域名规则过滤请求，以及 `codex sandbox` 命令可供开发者在自己的工具中复用沙箱。

**阅读价值：**了解如何在 config.toml 中定义权限 profile、配置网络代理域名规则和企业 managed requirements，以及用 `codex sandbox` 命令测试或包裹 MCP 服务器等命令以限制其写文件和网络访问。

**证据与限制：**文中提到 Sandbox Profile Language 未被 Apple 官方文档化且 sandbox-exec 已标记弃用，但博客官方计划继续使用 Seatbelt；部分 Linux 发行版默认禁用用户命名空间可能影响 bubblewrap；deny glob 只在启动前展开，运行期间新匹配路径不会被自动纳入限制；沙箱无法阻止所有恶意行为（如向 node_modules 中注入代码），需配合训练与对齐形成纵深防御。

[原文](https://openai.com/index/inside-the-codex-sandbox)
