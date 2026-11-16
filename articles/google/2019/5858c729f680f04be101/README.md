# G Suite 新增安全码登录以支持安全密钥不可用的场景

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-06-25

博客介绍 G Suite 新增安全码登录选项：安全码是使用安全密钥生成的一次性代码，可在不支持安全密钥的旧平台（如 Internet Explorer、Safari、iOS 应用、远程桌面和不支持 FIDO 协议的应用）上登录。对执行 Any 或 Any except verification codes via text, phone call 两步验证政策的域默认开启；执行 only security key 政策的域默认关闭，管理员可在管理控制台按域、OU 或组开启。

### 用途

帮助管理员评估是否在安全密钥无法直接使用的工作流中启用安全码，并为用户提供在旧浏览器中生成和输入安全码的流程（g.co/sc）。

### 证据与限制

博客提示仅使用安全密钥可提供对钓鱼的最大防护，启用安全码前需评估组织需求；内容为 2019 年 6 月公告，描述当时的政策与发布时间。

[原文](https://workspaceupdates.googleblog.com/2019/06/security-codes-and-security-keys.html)
