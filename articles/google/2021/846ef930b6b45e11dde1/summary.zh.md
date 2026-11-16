---
article_id: 846ef930b6b45e11dde1
source_content_hash: 7c67fad934a0c4d4da6c9a46db95627d57f613529b3c8eabc4114f1b71c3aaa5
generated_at: '2026-11-16T12:41:29+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 7c67fad934a0c4d4da6c
source_anchor: Shortcuts simplify file and folder structures in Drive by creating
  pointers to items
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:28+00:00'
  source_content_hash: 7c67fad934a0c4d4da6c9a46db95627d57f613529b3c8eabc4114f1b71c3aaa5
  reading_scope: full_text
---

# Google Drive 将多位置文件迁移为快捷方式

博客更新了 Google Drive 多位置文件迁移计划：原定于2021年的迁移改为2022年进行。迁移时，多位置文件或文件夹保留一个位置，其余位置替换为快捷方式，所有权和共享权限保留，管理员可在审计日志中查看变更；管理员还可设置共享文件夹中的快捷方式创建规则。Drive 网页和移动端会向用户显示横幅，迁移自动完成。博客还介绍了快捷方式详情窗口新增的访问权限、文件大小、原文件位置、创建者和最后修改信息，以及即将加入的权限提示。

**阅读价值：**可帮助管理员提前配置共享文件夹的快捷方式策略，并让用户理解迁移后文件结构、权限继承和 Drive for Desktop 中 Shift+Z 行为的变化。详情窗口信息可用于确认快捷方式指向的原文件及其访问条件。

**证据与限制：**这是博客所述当时的迁移计划和产品改进；迁移无需终端用户操作，但具体开始时间按网域通知安排。快捷方式本身不会自动改变原文件权限，移动端详情改进的可用时间另行发布；能看到快捷方式的用户若此前无权访问原文件，仍不能打开该文件。

[原文](https://workspaceupdates.googleblog.com/2021/12/timeline-update-for-migration-of-multi-location-drive-files.html)
