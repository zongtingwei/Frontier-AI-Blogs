# GPT-1 技术报告：生成式预训练提升语言理解

[OpenAI 报告目录](../../../../indexes/zh/openai/reports.md) · [原始 PDF](files/eb81a65e0856bd38e855e1f1de6ee12e7c3eb92ae05c8270d345a475beb631d0.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

报告提出半监督框架：先在 BooksCorpus（7000 多本未出版书籍）上用语言模型目标无监督预训练一个 12 层 Transformer decoder（768 维状态、12 个注意力头、BPE 词表 4 万 merges），再在标注数据上判别式微调。微调仅需在最终 Transformer 激活后加线性输出层，并用 traversal 式输入变换处理结构化输入（如句对、文档-问题-答案拼接），加辅助语言模型目标（λ=0.5）以改善泛化和收敛。该通用模型在研究的 12 个任务中 9 个刷新当时最优：Story Cloze 绝对提升 8.9%、RACE 提升 5.7%、MultiNLI 提升 1.5%、GLUE 总分 72.8（此前最优 68.9）、CoLA 45.4（此前 35.0）；但在小数据集 RTE 上仅 56%，低于多任务 biLSTM 的 61.7%。消融显示去掉预训练导致平均下降 14.8%，用单层 2048 单元 LSTM 替换 Transformer 平均下降 5.6；零样本分析表明生成式预训练在训练过程中稳定学到多种任务相关功能。

### 用途

可用于理解 GPT 系列的原始两阶段训练范式、当时的模型规格与超参数（Adam、学习率 2.5e-4、100 epoch、512 token 序列等），以及微调时处理不同任务结构化输入的具体方法；消融和逐层迁移分析对设计预训练-微调方案有直接参考价值。

### 证据与限制

结果基于 BooksCorpus 预训练和 2018 年前后的基准测试，属报告发布时的评测，不代表当前最优；RTE 等小数据集上表现弱于多任务基线；报告属预印本、标注 work in progress；零样本分析依赖特定启发式方案，非严格指令跟随能力。

[原文](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf)
