# Qwen2.5：一组基础模型与专业模型

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-09-19

博客发布 Qwen2.5、Qwen2.5-Coder 和 Qwen2.5-Math，并开放多个参数规模及 Qwen2-VL-72B；Qwen2.5 使用最多18万亿 token 预训练，支持最长128K上下文和超过29种语言，改进了指令遵循、长文本、结构化数据及 JSON 输出。Qwen2.5-Coder 使用5.5万亿代码相关 token，Qwen2.5-Math 支持中英文及 CoT、PoT、TIR；博客还给出与其他模型的基准比较和 Transformers、vLLM 等部署方式。

### 用途

可据任务选择通用、代码或数学专用模型，并参考博客提供的 Hugging Face、vLLM、Ollama 和工具调用配置进行本地或服务化部署。

### 证据与限制

性能数字来自博客所列基准、模型版本和官方比较；3B与72B版本的开源许可例外于 Apache 2.0，API 模型和开源权重的可用方式不同，不能将自报评测直接视为所有实际任务表现。

[原文](https://qwenlm.github.io/blog/qwen2.5)
