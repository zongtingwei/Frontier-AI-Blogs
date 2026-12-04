# Claude Code 可阻止写入工作目录之外

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-30

博客介绍，Claude Code 的 Write、Edit 和 NotebookEdit 工具当时可在所有权限模式下拒绝工作目录之外的路径。设置 permissions.blockWritesOutsideWorkingDirectories 后，这三种工具会限制在项目内；读取已有对应设置。该功能要求 Claude Code 2.1.314 或更高版本，组织也可通过托管设置部署。

### 用途

项目管理员可用该设置收紧三类文件编辑工具的写入边界，并通过托管设置统一配置组织环境。

### 证据与限制

限制不覆盖 shell 命令、MCP 工具或 hooks；如需约束 shell 命令的写入位置，应另用沙箱。因此该选项本身不能构成所有写入路径的全面隔离。

[原文](https://claude.com/changelog/claude-code-block-outside-edits)
