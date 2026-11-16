# Introducing Hy4 flash: Ultimate cost-efficiency for everyday productivity

Source: https://hunyuan.tencent.com/hy4-flash

Introducing Hy4 flash: 
Ultimate cost-efficiency for everyday productivity



Tencent Cloud


WorkBuddy

Yuanbao



We’re introducing Hy4 flash, our most cost-effective Hy model to date—featuring 224B total parameters (including 64B Engram parameters) with just 12B active parameters per token. Like Hy4, it is natively multimodal with a 1M-token context window, while offering significantly lower API pricing.

::: center  

|API pricing (per million tokens) |Cached input | Input | Output |
| ------ | ------ | ------ | ------ |
| **Hy4 flash** | **$0.003** | **$0.070**| **$0.281** |
| Hy4 | $0.042  | $0.834|$2.501 |

:::


Across training, evaluation, and inference, we aggressively optimized for cost efficiency while preserving intelligence:

- Pre-training: Hy4 flash integrates hybrid attention, LatentMoE, and Engram into its architecture—reducing KV cache size to just 1/24 of Hy3 and 1/6 of Hy4, with extensive scaling ladder experiments ensuring performance meets expectations.

- Post-training: Self-distillation from Hy4 establishes strong general intelligence, while reinforcement learning cuts average end-to-end output tokens by 50%.

- Evaluation: We built WorkIndex, an internal benchmark grounded in typical WorkBuddy tasks, and paired it with human evaluation—focusing on deliverable quality, single-turn output length, and task turnaround time rather than public benchmark scores detached from everyday work.

- Inference: Combining megakernels, 4-bit quantization, and DFly pushes decoding speed past 150 tokens/s, enabling low-cost serving at scale.

**Together, these gains bring Hy4 flash slightly above Hy4 preview in terms of overall task performance. On WorkIndex, its average cost per task is just 1/13 of Hy4 preview, 1/20 of Hy4, and 1/8 of DeepSeek-V4.1-Flash-1017 (Max tier, peak-hour pricing).**

space height = 32 


![WorkIndex (internal)](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/9a5ea02f/2026111611524733_51fbef7c9be00d9b879da91bfe0b8428.png


![Open Benchmarks](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/9a5ea02f/2026111611531254_a5f45ebc9f2c3c64d2564a2208e04ec5.png
!!#737373 !12 Figure 1: Performance and cost across internal and external tasks. WorkIndex comprises 8 evaluation sets covering slide creation, slide editing, human-AI slide co-writing, Markdown human-AI co-writing, document editing, spreadsheet repair, audio/video processing, and visual understanding. Open Benchmarks includes 7 public agent benchmarks: DeepSWE, ProgramBench, Terminal-Bench 4.0, APEX-Agents, AutomationBench, HLE, and OSWorld 2.1.!!!


![Internal Buddy Index.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/9a5ea02f/2026111611534381_28e20d5526fc6c9f49093ba2468abd19.png
!!#737373 !12 Figure 2: Average cost per task on WorkIndex.!!!


In a blind evaluation with 85 internal WorkBuddy users across 259 tasks spanning 27 categories, Hy4 flash achieved user satisfaction close to Claude Haiku 5.5, while recording the shortest end-to-end completion time and significantly lower cost per task than any other evaluated model.

![Clipboard_Screenshot_1794808338.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/f9d8bf22/2026111613523135_bfb10732f6f929374a443a361185e990.png

Hy4 flash is now available across Tencent Cloud TokenHub, WorkBuddy, Yuanbao, WeCom, QQ, ima, Marvis, and more, and will launch on OpenRouter soon. Through November 30, users can access it for free in WorkBuddy and get 50% off API pricing via Tencent Cloud TokenHub. 

We recommend Hy4 flash for most everyday productivity tasks—such as deep search, document processing, slide creation, simple frontend demos, and computer use—while continuing to recommend Hy4 for complex workloads like long-horizon software engineering for its higher intelligence ceiling. We also plan to release Hy4 flash as an open-weight model and ship frequent updates to continuously improve its utility and efficiency across real-world workflows.



WorkBuddy
In everyday office work, users care just as much about turnaround time and cost as they do about execution quality. In WorkBuddy’s evaluations, Hy4 flash cuts average task time by 70% at roughly 1/15 the cost of Hy4—matching Hy4’s quality on everyday tasks with only a slight dip on long-horizon coding workloads. Combined with its native multimodal capabilities, Hy4 flash is our go-to choice for balancing quality, speed, and cost.
WorkBuddy

Yuanbao
In Yuanbao workflows, Hy4 flash boosts agent performance by 13.6% over Hy3 and achieves a 7.56% gain in human side-by-side (GSB) agent evaluations—standing out for more thorough task completion, clearer information presentation, and more credible, professional outputs. On general chat tasks, it also outperforms GLM-5.3-Flash by 2.52%, with the most notable gains in multi-turn dialogue.
Yuanbao

WeChat Pay
In real-device AI agent evaluations on the WeChat Pay app, we benchmarked four workflows: execution path, knowledge utilization, acceptance verification, and test-account creation accuracy. Compared to DeepSeek-V4.1-Flash-1017, Hy4 flash matched or exceeded average scores across all four while cutting execution steps by ~6% and single-turn output length by ~29%—producing cleaner execution paths alongside clearer comprehension and more accurate use of injected knowledge bases. In our static code scanning evaluations, Hy4 flash reduced scan completion time by 37% and token consumption by 46% compared to DeepSeek-V4.1-Flash-1017, while matching its reasoning performance. Its outputs are also more concise and better at grounding decisions in contextual evidence.
WeChat Pay

WeCom
Our evaluations on WeCom’s assistant, Dayuan, show Hy4 flash increased output speed by 88% over Hy4 while cutting output tokens in thinking mode by roughly 60%. Across enterprise search, data analysis, and document management, it autonomously plans tool calls and delivers end-to-end results. By pairing fast response times with reliable output quality, Hy4 flash is a natural fit for responsive, multi-step office workflows.
WeCom

Honor of Kings
In game R&D bug analysis across UI interactions and system logic, Hy4 flash closely matched DeepSeek-V4.1-Flash-1017 and GLM-5.3-Flash in root-cause localization while cutting model requests by 22.0%–39.1% and token consumption by 40.5%–61.2%. It also uses tools more proactively (+51.2% and +7.7% more tool calls, respectively) and produces more concise reports (13.8% and 37.0% shorter). Hy4 flash strikes a strong balance between bug localization quality and resource efficiency—making it ideal for high-volume, routine bug triage and assisted debugging in day-to-day R&D.
Honor of Kings

ima
In evaluations built on real-world knowledge-base Q&A scenarios, Hy4 flash cut average wait times by 18%–35% compared to DeepSeek-V4.1-Flash-1017 and GLM-5.3-Flash while improving quality across the board: overall response ratings rose by 1.8%, content quality by 8.1%, and chain-of-thought quality by 2.1%. For knowledge work like everyday Q&A and text synthesis, it delivers both faster turnaround and higher-quality answers.
ima

QQ
Powered by Hy4 flash, Xiao Q delivers higher-quality, faster agent responses. Compared to DeepSeek-V4.1-Flash, it lifts satisfactory response rates across music recommendations, channel interactions, Qzone, and long-form horoscope analysis by 6.16, 2.84, 0.92, and 2.22 percentage points, respectively, while cutting completion time by ~11%–27% across chat companionship, music, and horoscope tasks. In UGC interactions for our Channel Assistant, Hy4 flash reliably handles intent recognition and tool calling under near-real-time constraints—matching DeepSeek-V4.1-Flash in intent classification accuracy while cutting P90 comment latency by 39%, peak latency by 47%, and output tokens by 30%, alongside a significant boost in cache hit rate.
QQ

Marvis
In Marvis’s core AI assistant workflows, Hy4 flash demonstrates strong end-to-end task completion. Compared to DeepSeek-V4.1-Flash-1017, task satisfaction improved across key scenarios—rising by 6.2% for app installation, 4.4% for system settings and diagnostics, and 6.9% for document processing and research report generation. While matching the baseline on overall satisfaction, Hy4 flash strengthens execution quality on high-priority workflows to deliver a more reliable assistant experience.
Marvis


## Appendix: Benchmark results 

![Hy4 flash Bench图表-全.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/9a5ea02f/2026111612180251_f78f651630a35685ae127407040a2aae.png
