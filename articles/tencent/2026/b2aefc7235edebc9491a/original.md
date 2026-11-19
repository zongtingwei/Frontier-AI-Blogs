# Introducing Hy4 flash: Ultimate cost-efficiency for everyday productivity

Source: https://hunyuan.tencent.com/hy4-flash

Introducing Hy4 flash: 
Ultimate cost-efficiency for everyday productivity



Tencent Cloud

OpenRouter

WorkBuddy

Yuanbao

GitHub

HuggingFace

ModelScope

AtomGit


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


content = '''
```echarts
{
  baseOption: {
    tooltip: {
      trigger: 'item',
      confine: true,
      backgroundColor: '#1f1f1f',
      borderWidth: 0,
      borderRadius: 8,
      padding: [8, 12],
      textStyle: { color: '#a3a3a3', fontSize: 13 }
    },
    grid: { left: 0, right: 0, top: 40, bottom: 56, show: true, borderColor: '#e5e5e5' },
    xAxis: {
      type: 'log',
      min: 0.018,
      max: 1.1,
      name: 'Cost per task (USD)',
      nameLocation: 'middle',
      nameGap: 32,
      nameTextStyle: { color: '#888' },
      axisLine: { show: false },
      axisTick: { show: false, customValues: [0.02, 0.05, 0.1, 0.2, 0.5, 1] },
      axisLabel: { customValues: [0.02, 0.05, 0.1, 0.2, 0.5, 1], color: '#888' },
      splitLine: { show: true, lineStyle: { color: '#eee' } }
    },
    yAxis: {
      type: 'value',
      min: 30,
      max: 55,
      interval: 5,
      name: 'Performance',
      nameLocation: 'end',
      nameGap: 12,
      nameTextStyle: { color: '#888', align: 'left' },
      axisLine: { show: false },
      axisLabel: { color: '#888' },
      splitLine: { lineStyle: { color: '#eee' } }
    },
    series: [
      {
        type: 'line',
        symbol: 'circle',
        symbolSize: 14,
        lineStyle: { color: '#00BAFF', width: 1.5 },
        itemStyle: { color: '#29b6f6', borderColor: '#fff', borderWidth: 2 },
        label: { show: true, formatter: '{b}', fontSize: 13, fontWeight: 'bold', color: '#222' },
        data: [
          {
            name: 'Hy4 flash', value: [0.028, 42.1],
            label: { position: 'bottom', align: 'left', offset: [6, 0] },
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$0.028 · 42.1</span>' }
          },
          {
            name: 'DeepSeek-V4.1-Flash-1017', value: [0.225, 44.4],
            label: { position: 'top', align: 'right', offset: [-6, 0] },
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$0.225 · 44.4</span>' }
          },
          {
            name: 'Hy4', value: [0.801, 51.4],
            label: { position: 'top', align: 'right', offset: [-6, 0] },
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$0.801 · 51.4</span>' }
          }
        ]
      },
      {
        type: 'scatter',
        symbolSize: 10,
        itemStyle: { color: '#9aa3b2', opacity: 1 },
        label: { show: true, position: 'right', formatter: '{b}', fontSize: 13, color: '#333' },
        data: [
          {
            name: 'Qwen3.8-Flash-Next', value: [0.098, 41.0],
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$0.098 · 41.0</span>' }
          },
          {
            name: 'Hy4 preview', value: [0.450, 39.7],
            label: { position: 'left', offset: [0, 3] },
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$0.450 · 39.7</span>' }
          },
          {
            name: 'GLM-5.3-Flash', value: [0.239, 37.7],
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$0.239 · 37.7</span>' }
          },
          {
            name: 'GPT-6 Luna', value: [0.126, 34.1],
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$0.126 · 34.1</span>' }
          }
        ]
      }
    ]
  },
  media: [
    {
      option: {
        series: [
          { label: { fontSize: 13 } },
          { label: { fontSize: 13 } }
        ]
      }
    },
    {
      query: { maxWidth: 500 },
      option: {
        series: [
          { label: { fontSize: 10 } },
          { label: { fontSize: 10 } }
        ]
      }
    }
  ]
}
```
'''

content = '''
```echarts
{
  baseOption: {
    tooltip: {
      trigger: 'item',
      confine: true,
      backgroundColor: '#1f1f1f',
      borderWidth: 0,
      borderRadius: 8,
      padding: [8, 12],
      textStyle: { color: '#a3a3a3', fontSize: 13 }
    },
    grid: { left: 0, right: 0, top: 40, bottom: 56, show: true, borderColor: '#e5e5e5' },
    xAxis: {
      type: 'log',
      min: 0.028,
      max: 4,
      name: 'Cost per task (USD)',
      nameLocation: 'middle',
      nameGap: 32,
      nameTextStyle: { color: '#888' },
      axisLine: { show: false },
      axisTick: { show: false, customValues: [0.05, 0.1, 0.2, 0.5, 1, 2] },
      axisLabel: { customValues: [0.05, 0.1, 0.2, 0.5, 1, 2], color: '#888' },
      splitLine: { show: true, lineStyle: { color: '#eee' } }
    },
    yAxis: {
      type: 'value',
      min: 30,
      max: 65,
      interval: 5,
      name: 'Performance',
      nameLocation: 'end',
      nameGap: 12,
      nameTextStyle: { color: '#888', align: 'left' },
      axisLine: { show: false },
      axisLabel: { color: '#888' },
      splitLine: { lineStyle: { color: '#eee' } }
    },
    series: [
      {
        type: 'line',
        symbol: 'circle',
        symbolSize: 14,
        lineStyle: { color: '#00BAFF', width: 1.5 },
        itemStyle: { color: '#29b6f6', borderColor: '#fff', borderWidth: 2 },
        label: { show: true, formatter: '{b}', fontSize: 13, fontWeight: 'bold', color: '#222' },
        data: [
          {
            name: 'Hy4 flash', value: [0.042, 48.3],
            label: { position: 'bottom' },
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$0.042 · 48.3</span>' }
          },
          {
            name: 'DeepSeek-V4.1-Flash-1017', value: [0.379, 56.5],
            label: { position: 'top', align: 'right', offset: [-6, 0] },
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$0.379 · 56.5</span>' }
          },
          {
            name: 'Hy4', value: [1.208, 59.8],
            label: { position: 'right' },
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$1.208 · 59.8</span>' }
          }
        ]
      },
      {
        type: 'scatter',
        symbolSize: 10,
        itemStyle: { color: '#9aa3b2', opacity: 1 },
        label: { show: true, position: 'right', formatter: '{b}', fontSize: 13, color: '#333' },
        data: [
          {
            name: 'Qwen3.8-Flash-Next', value: [0.604, 48.1],
            label: { position: 'top' },
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$0.604 · 48.1</span>' }
          },
          {
            name: 'GLM-5.3-Flash', value: [0.632, 47.5],
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$0.632 · 47.5</span>' }
          },
          {
            name: 'GPT-6 Luna', value: [0.211, 39.2],
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$0.211 · 39.2</span>' }
          },
          {
            name: 'Hy4 preview', value: [2.754, 45.9],
            label: { position: 'bottom', align: 'right', offset: [4, 2] },
            tooltip: { formatter: '{b}<br/><span style="color:#fff;font-size:15px">$2.754 · 45.9</span>' }
          }
        ]
      }
    ]
  },
  media: [
    {
      option: {
        series: [
          { label: { fontSize: 13 } },
          { label: { fontSize: 13 } }
        ]
      }
    },
    {
      query: { maxWidth: 500 },
      option: {
        series: [
          { label: { fontSize: 10 } },
          { label: { fontSize: 10 } }
        ]
      }
    }
  ]
}
```
'''


!!#737373 !12 Figure 1: Performance and cost across internal and external tasks. WorkIndex comprises 8 evaluation sets covering slide creation, slide editing, human-AI slide co-writing, Markdown human-AI co-writing, document editing, spreadsheet repair, audio/video processing, and visual understanding. Open Benchmarks includes 7 public agent benchmarks: DeepSWE, ProgramBench, Terminal-Bench 4.0, APEX-Agents, AutomationBench, HLE, and OSWorld 2.1.!!!


![Internal Buddy Index.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/9a5ea02f/2026111611534381_28e20d5526fc6c9f49093ba2468abd19.png
!!#737373 !12 Figure 2: Average cost per task on WorkIndex.!!!


In a blind evaluation with 85 internal WorkBuddy users across 259 tasks spanning 27 categories, Hy4 flash achieved user satisfaction close to Claude Haiku 5.5, while recording the shortest end-to-end completion time and significantly lower cost per task than any other evaluated model.

![【英】模型盲测结果.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/9a5ea02f/2026111618141370_db54462c7aa7b74fc604703b2f1d9dba.png 

Hy4 flash is now available across Tencent Cloud TokenHub, WorkBuddy, Yuanbao, WeCom, QQ, ima, Marvis, and more, and will launch on OpenRouter soon. Through November 30, users can access it for free in WorkBuddy and get 50% off API pricing via Tencent Cloud TokenHub. 

We recommend Hy4 flash for most everyday productivity tasks—such as deep search, document processing, slide creation, simple frontend demos, and computer use—while continuing to recommend Hy4 for complex workloads like long-horizon software engineering for its higher intelligence ceiling. Hy4 flash is now open-weight on GitHub, Hugging Face, ModelScope, and AtomGit. We plan to ship frequent updates to continuously improve its utility and efficiency across real-world workflows.We will also release open weights for Hy4 soon.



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
