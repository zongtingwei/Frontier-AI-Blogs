# 通过 Skills 改善 Claude 的前端设计

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-12

文章将 AI 前端常见的同质化外观归因于模型倾向采用高概率设计，并提出把字体、配色、动效和背景指导写入按需加载的 Skills，以复用设计知识并减少无关上下文。文中给出约400令牌的综合提示及多个界面对照示例。另介绍 web-artifacts-builder，通过 React、Tailwind CSS 和 shadcn/ui 进行多文件开发，再用 Parcel 打包为符合当时 Artifacts 要求的单一 HTML 文件。

### 用途

为团队把品牌规范、组件约定和设计偏好整理成可复用资源提供方法，也展示了通过脚本扩展前端生成工具链的实践路径。

### 证据与限制

效果主要由官方挑选的界面示例支持，缺乏系统量化评测或用户研究；避开常见字体并不自动保证可用性或设计质量。文中的提示和工具链需结合具体项目调整。

[原文](https://claude.com/resources/articles/improving-frontend-design-through-skills)
