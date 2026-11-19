# OpenAI CSAM 图像分类器模型卡

[OpenAI 报告目录](../../../../indexes/zh/openai/reports.md) · [原始 PDF](files/011873c8c0b3cef47753af563816f9c07617bdb9df50aad05418f88585dccfcc.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-11-16

报告介绍 OpenAI CSAM Image Classifier，该分类器免费提供给经批准的组织，用于识别可能构成儿童性虐待材料（CSAM）的图像，包括已知哈希匹配可能遗漏的新型或 AI 生成内容。模型采用内部 CLIP 图像编码器加三层 MLP，在受控的、人工标注的数据上训练（训练集约 50.5 万正例、91.3 万负例），并与 NCMEC 合作构建。API 输出 likely-csam 和 likely-csam/gen-ai 两个风险分数，另有兽奸、虐待、婴幼儿等子类别信号未对外开放。默认阈值下，离线留出集上 likely-csam 精确率 0.991、召回率 0.802（AUROC 0.998）；gen-ai 信号精确率 1、召回率 0.864。在同一阈值下，ChatGPT 流量在线评测的精确率明显更低（0.298 和 0.340），主要因线上 CSAM 稀少导致假阳性占比高。在约 125 万张 Re-LAION-5B-research 开放网络图像上，likely-csam 误标率约百万分之四，gen-ai 为 0。人群分组分析显示婴儿组和黑人标注组的召回率较低，但标签由 LLM 标注，仅为方向性参考。

### 用途

帮助信任与安全团队、儿童保护组织和执法机构了解如何将分类器与哈希匹配、行为检测和人工审核结合使用，包括基准测试、阈值选择（自动阻断倾向高精确率、人工审核倾向平衡）及增量检测评估方法。

### 证据与限制

分类分数不构成 CSAM 的法律认定或报告义务依据，必须经训练有素的人工审核后才能提交报告。性能基于 ChatGPT 流量评测，不能推广到其他平台；训练与评测集存在同系列跨年图像的残留重叠风险；未在视频上测试；BES、SAD、TOD 子类别信号未经外部验证；人口学表现分析基于未验证的 LLM 标签。

[原文](https://deploymentsafety.openai.com/csam-image-classifier/csam-image-classifier.pdf)
