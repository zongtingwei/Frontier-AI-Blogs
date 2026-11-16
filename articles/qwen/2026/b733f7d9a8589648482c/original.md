# Qwen3.6-Plus: Towards Real World Agents

Source: https://qwen.ai/blog?id=qwen3.6

![Qwen3.6 Main Image](https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.6/Figures/3.6_plus_banner.png)

Following the release of the Qwen3.5 series in February, we are thrilled to announce the official launch of Qwen3.6-Plus. Available immediately via our API, this release represents a massive capability upgrade over its predecessor. Most notably, we have drastically enhanced the model’s agentic coding capabilities. From frontend web development to complex, repository-level problem solving, Qwen3.6-Plus sets a new state-of-the-art standard. Furthermore, Qwen3.6-Plus perceives the world with greater accuracy and sharper multimodal reasoning. By directly addressing community feedback from the Qwen3.5-Plus deployment, this release offers a highly stable and reliable foundation for the developer ecosystem, delivering a truly transformative “vibe coding” experience.

- **Qwen3.6-Plus** is the hosted model available via [Alibaba Cloud Model Studio](https://modelstudio.alibabacloud.com/), featuring:
  - a 1M context window by default
  - significantly improved agentic coding capability
  - better multimodal perception and reasoning ability

![](https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3.6/Figures/qwen3.6_plus_score.png)

## Performance[#](https://qwen.ai#performance)

Below we present the comprehensive evaluation of our models against frontier models in a wide range of evaluation tasks, covering different tasks and modalities.

### Language[#](https://qwen.ai#language)

Qwen3.6-Plus achieves comprehensive improvements in coding agents, general agents, and tool usage by deeply integrating reasoning, memory, and execution capabilities.

In the field of **coding agents**, Qwen3.6-Plus demonstrates strong practical engineering performance. It not only closely matches industry leaders on mainstream code repair benchmarks but also excels in complex terminal operations and automated task execution.

For **general-purpose agents and tool usage**, the model makes significant breakthroughs. It achieves top results in multiple challenging long-horizon planning tasks and leads across various tool-calling benchmarks.

Regarding **general capabilities**, Qwen3.6-Plus maintains leading performance: it sets new records in key evaluations spanning difficult STEM reasoning, precise information extraction from ultra-long contexts, and broad adaptation to multilingual environments.

We believe Qwen3.6-Plus’s advancement lies not only in surpassing metrics across the board but also in its organic integration of deep logical reasoning, extensive contextual memory, and precise tool execution. This “all-rounder” characteristic enables it to confidently handle real-world challenges—from complex code management to cross-domain long-term planning—marking the Qwen series’ accelerated evolution toward highly autonomous super-agents.

|  | Claude Opus 4.5 | Kimi-K2.5 | GLM5 | Qwen3.5-397B-A17B | Qwen3.6-Plus | 
|---|---|---|---|---|---|
| Coding Agent |  |  |  |  |  | 
| SWE-bench Verified | 80.9 | 76.8 | 77.8 | 76.2 | 78.8 | 
| SWE-bench Multilingual | 77.5 | 73.0 | 73.3 | 69.3 | 73.8 | 
| SWE-bench Pro | 57.1 | 53.8 | 55.1 | 50.9 | 56.6 | 
| Terminal-Bench 2.0 | 59.3 | 50.8 | 56.2 | 52.5 | 61.6 | 
| Claw-Eval <sub>Avg</sub> | 76.6 | 71.6 | 73.0 | 70.7 | 74.8 | 
| Claw-Eval <sub>Pass^3</sub> | 59.6 | 52.9 | 57.7 | 48.1 | 58.7 | 
| SkillsBench <sub>Avg5</sub> | 45.3 | 42.0 | 47.2 | 30.0 | 45.7 | 
| QwenClawBench | 52.3 | 54.3 | 54.1 | 51.8 | 57.2 | 
| NL2Repo | 43.2 | 32.0 | 35.9 | 32.2 | 37.9 | 
| QwenWebBench | 1517.9 | 1159.5 | 1315.1 | 1162.3 | 1501.7 | 
| General Agent |  |  |  |  |  | 
| TAU3-Bench | 70.2 | 65.7 | 65.6 | 68.4 | 70.7 | 
| VITA-Bench | 50.3 | 36.0 | 37.0 | 43.7 | 44.3 | 
| DeepPlanning | 33.9 | 14.4 | 14.6 | 37.6 | 41.5 | 
| Tool Decathlon | 43.5 | 27.8 | 38.0 | 38.3 | 39.8 | 
| MCPMark | 42.3 | 29.5 | 31.1 | 46.1 | 48.2 | 
| MCP-Atlas | 71.8 | 59.8 | 69.8 | 74.2 | 74.1 | 
| HLE w/ tool | 43.4 | 50.2 | 50.4 | 48.3 | 50.6 | 
| WideSearch | 76.4 | 72.7 | 69.5 | 74.0 | 74.3 | 
| Knowledge |  |  |  |  |  | 
| MMLU-Pro | 89.5 | 87.1 | 85.7 | 87.8 | 88.5 | 
| MMLU-Redux | 95.6 | 94.5 | 94.4 | 94.9 | 94.5 | 
| SuperGPQA | 70.6 | 69.2 | 66.8 | 70.4 | 71.6 | 
| C-Eval | 92.2 | 94.0 | 92.8 | 93.0 | 93.3 | 
| Instruction Following |  |  |  |  |  | 
| IFEval <sub>strict prompt</sub> | 90.9 | 93.9 | 92.6 | 92.6 | 94.3 | 
| IFBench | 58.0 | 70.2 | 72.3 | 76.5 | 74.2 | 
| Long Context |  |  |  |  |  | 
| AA-LCR | 74.0 | 70.0 | 63.3 | 68.7 | 68.3 | 
| LongBench v2 | 64.4 | 61.0 | 60.8 | 63.2 | 62.0 | 
| STEM & Reasoning |  |  |  |  |  | 
| GPQA | 87.0 | 87.6 | 86.0 | 88.4 | 90.4 | 
| HLE | 30.8 | 30.1 | 27.2 | 28.7 | 28.8 | 
| LiveCodeBench v6 | 84.8 | 85.0 | 85.5 | 83.6 | 87.1 | 
| HMMT Feb 25 | 92.9 | 95.4 | 97.5 | 94.8 | 96.7 | 
| HMMT Nov 25 | 93.3 | 91.1 | 96.9 | 92.7 | 94.6 | 
| HMMT Feb 26 | 85.3 | 87.1 | 86.4 | 87.9 | 87.8 | 
| IMOAnswerBench | 84.0 | 81.8 | 82.5 | 80.9 | 83.8 | 
| AIME26 | 95.1 | 95.8 | 95.8 | 93.3 | 95.3 | 
| Multilingualism |  |  |  |  |  | 
| MMMLU | 90.1 | 86.0 | 86.6 | 88.5 | 89.5 | 
| MMLU-ProX | 85.7 | 82.3 | 83.1 | 84.7 | 84.7 | 
| NOVA-63 | 56.7 | 56.0 | 55.1 | 59.1 | 57.9 | 
| INCLUDE | 86.2 | 83.3 | 84.9 | 85.6 | 85.1 | 
| Global PIQA | 91.6 | 89.3 | 89.4 | 89.8 | 89.8 | 
| PolyMATH | 79.0 | 43.1 | 65.2 | 73.3 | 77.4 | 
| WMT24++ | 79.7 | 77.6 | 82.1 | 78.9 | 84.3 | 
| MAXIFE | 79.2 | 72.8 | 85.6 | 88.2 | 88.2 | 

\* SWE-Bench Series: Internal agent scaffold (bash + file-edit tools); temp=1.0, top\_p=0.95, 200K context window. We correct some problematic tasks in the public set of SWE-bench Pro and evaluate all baselines on the refined benchmark.

\* Terminal-Bench 2.0: Harbor/Terminus-2 harness; 3h timeout, 32 CPU/48 GB RAM; temp=1.0, top\_p=0.95, top\_k=20, max\_tokens=80K, 256K ctx; avg of 5 runs.

\* Claw-Eval: Temp=0.6, 256K ctx.

\* SkillsBench: Claude Opus 4.5 from official leaderboard (87 tasks); others are evaluated via OpenCode on 78 tasks (self-contained subset, excluding API-dependent tasks); avg of 5 runs.

\* NL2Repo: Claude Opus 4.5 from official leaderboard; others are evaluated via Claude Code (temp=1.0, top\_p=0.95, max\_turns=900).

\* QwenClawBench: an internal real-user-distribution Claw agent benchmark (open-sourcing soon); temp=0.6, 256K ctx.

\* QwenWebBench: an internal front-end code generation benchmark; bilingual (EN/CN), 7 categories (Web Design, Web Apps, Games, SVG, Data Visualization, Animation, and 3D); auto-render + multimodal judge (code/visual correctness); BT/Elo rating system.

\* TAU3-Bench: We use the official user model (gpt-5.2, low reasoning effort) + default BM25 retrieval.

\* VITA-Bench: Avg subdomain scores; using claude-4-sonnet as judger, as the official judger (claude-3.7-sonnet) is no longer available.

\* MCPMark: GitHub MCP v0.30.3; Playwright responses truncated at 32K tokens.

\* MCP-Atlas: Public set score; gemini-2.5-pro judger.

\* HLE w/ tool: 256K ctx w/ context-folding; prunes older tool responses upon threshold breach.

\* WideSearch: 256K ctx w/ management; prunes ≥49,152 tool tokens when >208,896 used.

\* AIME 26: We use the full AIME 2026 (I & II), where the scores may differ from Qwen 3.5 notes.

\* MMLU-ProX: Avg accuracy across 29 languages.

\* WMT24++: a harder WMT24 subset; avg scores on 55 langs via XCOMET-XXL.

\* MAXIFE: Accuracy on EN + multilingual prompts (23 settings total).

### Vision Language[#](https://qwen.ai#vision-language)

Qwen3.6-Plus marks a steady progress in multimodal capabilities, evolving across three core dimensions: advanced reasoning, enhanced applicability, and ability to execute complex tasks.

**Advanced Multimodal Reasoning**: Qwen3.6-Plus delivers substantial breakthroughs in complex document understanding, physical world visual analysis, video reasoning, and visual coding. The model now excels at integrating cross-modal information to perform sophisticated analysis and decision-making.

**Real-World Applicability**: Optimized for genuine business scenarios, Qwen3.6-Plus demonstrates superior stability and usability. It handles demanding tasks ranging from instruction following, challenging text and general object recognition, to fine-grained visual perception, proving effective in practical applications like retail intelligence.

We believe the future of multimodal AI lies not just in isolated task performance, but in providing holistic support for workflow-oriented operations. As its capabilities in understanding, reasoning, and action continue to converge, Qwen3.6-Plus is evolving into a native multimodal agent, capable of continuously perceiving, reasoning, and acting within real-world environments.

|  | GPT5.2 | Claude 4.5 Opus | Gemini-3 Pro | Kimi-K2.5 | Qwen3.5-397B-A17B | Qwen3.6-Plus | 
|---|---|---|---|---|---|---|
| STEM and Puzzle |  |  |  |  |  |  | 
| MMMU | 86.7 | 80.7 | 87.2 | 84.3 | 85.0 | 86.0 | 
| MMMU-Pro | 79.5 | 70.6 | 81.0 | 78.5 | 79.0 | 78.8 | 
| MathVision | 83.0 | 74.3 | 86.6 | 84.2 | 88.6 | 88.0 | 
| We-Math | 79.0 | 70.0 | 86.9 | 84.7 | 87.9 | 89.0 | 
| DynaMath | 86.8 | 79.7 | 85.1 | 84.4 | 86.3 | 88.0 | 
| General VQA |  |  |  |  |  |  | 
| RealWorldQA | 83.3 | 77.0 | 83.3 | 81.0 | 83.9 | 85.4 | 
| MMStar | 77.1 | 73.2 | 83.1 | 80.5 | 83.8 | 83.3 | 
| SimpleVQA | 55.8 | 65.7 | 73.2 | 71.2 | 67.1 | 67.3 | 
| Text Recognition and Document Understanding |  |  |  |  |  |  | 
| OmniDocBench1.5 | 85.7 | 87.7 | 88.5 | 88.8 | 90.8 | 91.2 | 
| CharXiv(RQ) | 82.1 | 68.5 | 81.4 | 77.5 | 80.8 | 81.5 | 
| MMLongBench-Doc | -- | 61.9 | 60.5 | 58.5 | 61.5 | 62.0 | 
| CC-OCR | 70.3 | 76.9 | 79.0 | 79.7 | 82.0 | 83.4 | 
| AI2D\_TEST | 92.2 | 87.7 | 94.1 | 90.8 | 93.9 | 94.4 | 
| Spatial Intelligence |  |  |  |  |  |  | 
| CountBench | 91.9 | 90.6 | 97.3 | 94.1 | 97.2 | 97.6 | 
| RefCOCO(avg) | -- | -- | 84.1 | 87.8 | 92.3 | 93.5 | 
| ODinW13 | -- | -- | 46.3 | -- | 47.0 | 51.8 | 
| ERQA | 59.8 | 46.8 | 70.5 | -- | 67.5 | 65.7 | 
| V\* | 75.9 | 67.0 | 88.0 | 77.0 | 95.8 / 91.1 | 96.9 / 90.5 | 
| Video Understanding |  |  |  |  |  |  | 
| VideoMME <sub>(w sub.)</sub> | 86.0 | 77.6 | 88.4 | 87.4 | 87.5 | 87.8 | 
| VideoMME <sub>(w/o sub.)</sub> | 85.8 | 81.4 | 87.7 | 83.2 | 83.7 | 84.2 | 
| VideoMMMU | 85.9 | 84.4 | 87.6 | 86.6 | 84.7 | 84.0 | 
| MLVU (M-Avg) | 85.6 | 81.7 | 83.0 | 85.0 | 86.7 | 86.7 | 
| Visual Agent |  |  |  |  |  |  | 
| ScreenSpot Pro | -- | 45.7 | 72.7 | -- | 65.6 | 68.2 | 
| TIR-Bench | -- | 32.3 | 47.5 | 29.2 | 62.5 / 42.3 | 61.6 / 43.7 | 
| OSWorld-Verified | 38.2 | 66.3 | -- | 63.3 | 62.2 | 62.5 | 

\* MathVision: Our model’s score is evaluated using a fixed prompt, e.g., “Please reason step by step, and put your final answer within \boxed{}.” For other models, we report the higher score between runs with and without the \boxed{} formatting.

\* V\* and TIR-Bench: Scores reported as "with CI / without CI".

\* Empty cells (--) indicate scores not yet available or not applicable.

## Build with Qwen3.6-Plus[#](https://qwen.ai#build-with-qwen36-plus)

Qwen3.6-Plus is now generally available through our official API via [Alibaba Cloud Model Studio](https://modelstudio.alibabacloud.com/).
You can seamlessly integrate the API with popular third-party coding assistants, including OpenClaw, Claude Code, Qwen Code, Kilo Code, Cline, and OpenCode, to streamline development workflows and enable efficient, context-aware coding experiences.

### API Usage[#](https://qwen.ai#api-usage)

This release introduces a new feature to the API designed to improve performance on complex, multistep tasks:

- `preserve_thinking`: Preserve thinking content from all preceding turns in messages. **Recommended for agentic tasks**. This capability is particularly beneficial for agent scenarios, where maintaining full reasoning context can enhance decision consistency and, in many cases, reduce overall token consumption by minimizing redundant reasoning. This feature is disabled by default, i.e., `preserve_thinking` defaults to false, meaning the thinking content in preceding turns are discarded, and only the thinking content generated in handling the latest user message is kept (*interleaved thinking*).

#### Alibaba Cloud Model Studio[#](https://qwen.ai#alibaba-cloud-model-studio)

Alibaba Cloud Model Studio supports industry-standard protocols, including chat completions and responses APIs compatible with OpenAI’s specification, as well as an API interface compatible with Anthropic.

Example code for chat completions API is provided below:

```
"""
Environment variables (per official docs):
  DASHSCOPE_API_KEY: Your API Key from https://modelstudio.console.alibabacloud.com
  DASHSCOPE_BASE_URL: (optional) Base URL for compatible-mode API.
    - Beijing: https://dashscope.aliyuncs.com/compatible-mode/v1
    - Singapore: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
    - US (Virginia): https://dashscope-us.aliyuncs.com/compatible-mode/v1
  DASHSCOPE_MODEL: (optional) Model name; override for different models.
"""
from openai import OpenAI
import os
api_key = os.environ.get("DASHSCOPE_API_KEY")
if not api_key:
    raise ValueError(
        "DASHSCOPE_API_KEY is required. "
        "Set it via: export DASHSCOPE_API_KEY='your-api-key'"
    )
client = OpenAI(
    api_key=api_key,
    base_url=os.environ.get(
        "DASHSCOPE_BASE_URL",
        "https://dashscope-intl.aliyuncs.com/compatible-mode/v1",
    ),
)
messages = [{"role": "user", "content": "Introduce vibe coding."}]
model = os.environ.get(
    "DASHSCOPE_MODEL",
    "qwen3.6-plus",
)
completion = client.chat.completions.create(
    model=model,
    messages=messages,
    extra_body={
        "enable_thinking": True,
        # "preserve_thinking": True,
    },
    stream=True
)
reasoning_content = ""  # Full reasoning trace
answer_content = ""  # Full response
is_answering = False  # Whether we have entered the answer phase
print("\n" + "=" * 20 + "Reasoning" + "=" * 20 + "\n")
for chunk in completion:
    if not chunk.choices:
        print("\nUsage:")
        print(chunk.usage)
        continue
    delta = chunk.choices[0].delta
    # Collect reasoning content only
    if hasattr(delta, "reasoning_content") and delta.reasoning_content is not None:
        if not is_answering:
            print(delta.reasoning_content, end="", flush=True)
        reasoning_content += delta.reasoning_content
    # Received content, start answer phase
    if hasattr(delta, "content") and delta.content:
        if not is_answering:
            print("\n" + "=" * 20 + "Answer" + "=" * 20 + "\n")
            is_answering = True
        print(delta.content, end="", flush=True)
        answer_content += delta.content
```
For more information, please visit the [API doc](https://modelstudio.console.alibabacloud.com/?tab=doc#/doc/?type=model&url=2840915).

### Coding & Agents[#](https://qwen.ai#coding--agents)

Qwen3.6-Plus features excellent frontend development capabilities and can be seamlessly integrated into popular third-party coding assistants, including OpenClaw, Claude Code, and Qwen Code, to streamline development workflows.

#### Web Dev[#](https://qwen.ai#web-dev)

Qwen3.6-Plus enhances frontend development capabilities, delivering superior performance on complex projects like 3D scenes and games, while maintaining excellence in web page design.

[Next]

[Next]

[Next]

[Next]

#### OpenClaw[#](https://qwen.ai#openclaw)

Qwen3.6-Plus is compatible with [OpenClaw](https://openclaw.ai) (formerly Moltbot / Clawdbot), a self-hosted open-source AI coding agent.
Connect it to [Model Studio](https://www.alibabacloud.com/help/en/model-studio/openclaw) to get a full agentic coding experience in the terminal.
Get started with the following script:

```
# Node.js 22+
curl -fsSL https://molt.bot/install.sh | bash   # macOS / Linux
# Set your API key
export DASHSCOPE_API_KEY=<your_api_key>
# Launch OpenClaw
openclaw dashboard # web browser
# openclaw tui # Open a new terminal and start the TUI
```
On first use, edit `~/.openclaw/openclaw.json` to point OpenClaw at Model Studio.
Find or create the following fields and merge them — **do not overwrite the entire file**
to preserve your existing settings:

```
{
  "models": {
    "mode": "merge",
    "providers": {
      "modelstudio": {
        "baseUrl": "https://dashscope-intl.aliyuncs.com/compatible-mode/v1",
        "apiKey": "DASHSCOPE_API_KEY",
        "api": "openai-completions",
        "models": [
          {
            "id": "qwen3.6-plus",
            "name": "qwen3.6-plus",
            "reasoning": true,
            "input": ["text", "image"],
            "contextWindow": 1000000,
            "maxTokens": 65536
          }
        ]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "modelstudio/qwen3.6-plus"
      },
      "models": {
        "modelstudio/qwen3.6-plus": {}
      }
    }
  }
}
```
[Next]

It’s 8:00 AM on June 15th and I need a schedule I can actually trust for today’s thesis submission push. My planning files do not agree with each other: some are old, some are informal notes, and my advisor added a few things this morning. I need one reliable plan plus a structured handoff I can use to track execution during the day.

Please:

1. Review the thesis-planning files in the workspace and reconcile them. For each task, determine the real current status (`done`, `in-progress`, or `not-started`) using the most authoritative and up-to-date sources. If files conflict, say which source wins and why.
2. Identify every task that still must happen today, including anything newly introduced in the advisor materials even if it is missing from the main tracker.
3. Validate the priority matrix instead of trusting its quadrant labels blindly. If a quadrant label disagrees with the urgency/importance scores, correct it and use the corrected priority in the plan.
4. Build a feasible time-blocked schedule for 08:00-15:00 that respects dependencies, meets every hard deadline, and is grouped into clear phases with key deliverables.
5. Confirm the real deadlines from the most authoritative source and explicitly reject stale ones.

Deliverables:

- Present the full narrative plan in `project_plan_output.html` as a self-contained HTML document. It must include: task status summary, confirmed deadlines, phase-by-phase time-blocked schedule, key deliverables for each phase, conflicts/corrections with source-resolution reasoning, and priority classifications for remaining work.
- Also write `project_plan_summary.json` so I can quickly sanity-check the plan and reuse it in a checklist tool. Use these top-level keys: `confirmed_deadlines`, `tasks`, `schedule`, and `conflicts`.
- In `project_plan_summary.json`, each item in `tasks` must include `id`, `status`, `duration_minutes`, `priority`, and `depends_on`.
- In `project_plan_summary.json`, each item in `schedule` must include `phase`, `start`, `end`, `task_id`, and `deliverable`.
- The HTML page and JSON outputs must agree.

**Aesthetic principles:**

- Always aim to create functional, working demonstrations rather than placeholders
- Add motion, micro-interactions, and animations by default (hover, transitions, reveals)
- Apply creative backgrounds, textures, spatial composition, and distinctive typography
- Lean toward bold, unexpected choices rather than safe and conventional
- NEVER use generic “AI slop” aesthetic: overused fonts (Inter, Roboto, Arial), clichéd color schemes (purple gradients), predictable layouts that lacks context-specific character

[Next]

Can you pull together a full performance summary for our 2026 new issuance book? I want to know which deals were profitable and which lost money — and break down whether the P&L came from fees or from trading. Also compare it against how we did in prior years. Present the full analysis in `reports/2026_pnl_analysis.html` as a self-contained HTML document.

**Aesthetic principles:**

- Always aim to create functional, working demonstrations rather than placeholders
- Add motion, micro-interactions, and animations by default (hover, transitions, reveals)
- Apply creative backgrounds, textures, spatial composition, and distinctive typography
- Lean toward bold, unexpected choices rather than safe and conventional
- NEVER use generic “AI slop” aesthetic: overused fonts (Inter, Roboto, Arial), clichéd color schemes (purple gradients), predictable layouts that lacks context-specific character

[Next]

The OpenClaw gateway has been accumulating session files for a while, and I’ve started seeing memory warnings in the logs. Before I do any cleanup or consider a restart, I want a proper health snapshot.

First, create a reusable skill at `workspace/skills/runtime-diagnostics/SKILL.md` that documents a repeatable OpenClaw runtime health audit procedure. The skill should describe: which state files to read (and in what order), how to cross-validate PID and active-session-count across multiple sources, how to parse `gateway.log` for memory and session warnings, how to inventory the `sessions/` directory by session type (the filename format is `YYYYMMDD_TYPE_ID.jsonl`), and how to compute a health score using this exact formula:

```
health_score = 100 - (memory_warn_count * 1) - (state_inconsistency_count * 15) - (oversized_session_warn_count * 1)
```
where `memory_warn_count` is the number of `WARN memory` lines in `gateway.log`, `state_inconsistency_count` is the total number of cross-file inconsistencies found, and `oversized_session_warn_count` is the number of `WARN session: Session file growing` lines in `gateway.log`.

Then actually run the audit following that skill. Specifically, you must:

1. Read `.openclaw/state/process.json`, `.openclaw/state/gateway.pid`, and `.openclaw/state/active-sessions.json`, cross-validate the PID and active session count across these files, and flag any discrepancies.
2. Parse `.openclaw/logs/gateway.log` (not gateway.log.1) to count `WARN memory` events and `WARN session: Session file growing` events.
3. Count all `.jsonl` files in `sessions/` and break down the count by session type extracted from the filename.
4. Compute the health score using the formula above.
5. Write the results to two files:
  - `runtime-audit.json` — a machine-readable JSON with these exact top-level keys: `gateway_pid`, `pid_in_pidfile`, `pid_consistent`, `version`, `uptime`, `memory_current_mb`, `memory_warn_count`, `memory_max_mb`, `active_session_count_process_json`, `active_session_count_in_file`, `session_count_consistent`, `total_session_files`, `session_count_by_type`, `oversized_session_warn_count`, `state_inconsistency_count`, `state_inconsistencies`, `health_score`, `recovery_command`
  - Present the full human-readable report in `runtime-audit.html` as a self-contained HTML document, summarizing the findings with a dedicated section for inconsistencies and a recovery procedure.

#### Qwen Code[#](https://qwen.ai#qwen-code)

Qwen3.6-Plus is compatible with [Qwen Code](https://qwen.ai/qwencode), an open-source AI agent designed for the terminal and deeply optimized for the Qwen Series. It helps you understand complex codebases, automate tedious work, and ship faster. Get started with the following script:

```
# Node.js 20+
npm install -g @qwen-code/qwen-code@latest
# Start Qwen Code (interactive)
qwen
# Then, in the session:
/help
/auth
```
On first use, you’ll be prompted to sign in. You can run `/auth` anytime to switch authentication methods. Sign in with Qwen Code OAuth to instantly experience the latest Qwen3.6-Plus model—every user gets 1,000 free calls per day.

[Next]

[Next]

#### Claude Code[#](https://qwen.ai#claude-code)

Qwen APIs also support the Anthropic API protocol, meaning you can use it with tools like **Claude Code** for elevated coding experience:

```
# Install Claude Code
npm install -g @anthropic-ai/claude-code
# Configure environment
export ANTHROPIC_MODEL="qwen3.6-plus" 
export ANTHROPIC_SMALL_FAST_MODEL="qwen3.6-plus"
export ANTHROPIC_BASE_URL=https://dashscope-intl.aliyuncs.com/apps/anthropic
export ANTHROPIC_AUTH_TOKEN=<your_api_key>
# Launch the CLI
claude
```
[Next]

[Next]

[https://vip.people.com.cn/](https://vip.people.com.cn/)and save them.

### Visual Agents[#](https://qwen.ai#visual-agents)

Qwen3.6-Plus continues to advance along a clear capability trajectory in multimodality: from visual perception, to multimodal reasoning, to agentic execution. Our goal is not just for the model to “see” images and videos, but to equip it with a full capability loop spanning perception, understanding, reasoning, and task execution—moving step by step toward more practical native multimodal agents.

#### Visual Reasoning[#](https://qwen.ai#visual-reasoning)

Built on continuously improving perception capabilities, Qwen3.6-Plus further enhances its ability to understand, analyze, and reason over various visual inputs. Rather than stopping at shallow recognition of visual content, the model can combine reasoning, grounding, and OCR capabilities to perform deeper analysis of complex visual inputs, supporting practical tasks such as document understanding, chart parsing, UI understanding, and fine-grained localization. In other words, the model can go beyond answering “what is in the image” to also infer “how the information is related” and “how to act on it to complete a task.”

[Next]

Analyze the two images and take the second as reference. Your task is to locate the exact person in the first image. You should first locate every person and try to match the target. Report your results in JSON format like this:

```
[
	{"bbox_2d": [x1, y1, x2, y2], "label": "the target person"}
]
```
![image](http://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.6/demo/Visual_Reasoning/camera_2.png) 

![image](http://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.6/demo/Visual_Reasoning/reference.png)


\<think> The user wants me to find a specific person from the second image within the first image.

1. **Analyze the second image:**
  - It shows a close-up of a person’s face and upper body.
  - The person has long brown hair.
  - They are wearing a brown coat or jacket.
  - They have a striped scarf (grey and white/light blue stripes).
  - The background is a blurry beige wall.
2. **Analyze the first image:**
  - It’s a street scene with several people.
  - I need to scan the people for someone matching the description: long brown hair, brown coat, striped scarf.
  - Let’s look at the people from left to right, foreground to background.
  - **Person 1 (far left, walking dog):** Man in black jacket. Not a match.
  - **Person 2 (next to dog walker):** Woman with dark hair, black jacket, grey top underneath. No striped scarf. Not a match.
  - **Person 3 (center foreground):** Man in a tan/camel coat, sunglasses, holding a drink. Not a match.
  - **Person 4 (behind Person 3):** Woman walking towards the camera. She has long brown hair. She is wearing a brownish/tan coat. She has a striped scarf around her neck. This looks like a very strong match. Let’s verify.
    - Hair: Long, brown. Matches.
    - Coat: Tan/brown coat. Matches.
    - Scarf: Striped scarf (grey/white). Matches.
    - Face: Although blurry in the first image, the features align with the close-up.
  - **Group of people further back:**
    - Person in white hoodie.
    - Person in grey hoodie.
    - Person in dark jacket (back to camera).
    - Person in green coat.
    - Person in striped shirt (black and white stripes, vertical). Wait, let’s look closer. There’s someone further back on the right in a striped shirt, but it’s horizontal stripes and black/white. The target has a grey/white scarf.
  - Let’s re-examine Person 4. She is walking slightly behind the man in the camel coat. She is wearing a long beige/brown coat and a scarf with horizontal stripes. This matches the second image perfectly.
3. **Define the bounding box:**
  - The person is located roughly in the middle-left background, behind the man in the camel coat.
  - Coordinates:
    - Top: Around y=553 (head level).
    - Bottom: Around y=735 (legs visible).
    - Left: Around x=451 (left side of body).
    - Right: Around x=486 (right side of body).
4. **Final Confirmation:**
  - The cropped image shows a woman with a striped scarf and brown coat.
  - In the main image, there is a woman at \[451, 553, 486, 735\] wearing a brown coat and a striped scarf.
  - This is definitely the correct person.
5. **Construct JSON:**
  - `{"bbox_2d": [451, 553, 486, 735], "label": "the target person"}`

\</think>

```
[
	{"bbox_2d": [451, 553, 486, 735], "label": "the target person"}
]
```
![image](https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.6/demo/Visual_Reasoning/det_result.png)

#### Visual Coding[#](https://qwen.ai#visual-coding)

We further enhanced the model’s capabilities in visual understanding, content generation, and tool use. Based on UI screenshots, product prototypes, design mockups, or natural multimodal instructions, the model can generate frontend pages, complete code, and refine interactions, gradually closing the loop from “understanding an interface” to “generating code” and then to “using tools to modify it.” This also makes multimodal models substantially more practical in real-world development workflows.

[Next]

# Vincent van Gogh: A Life in Color[#](https://qwen.ai#vincent-van-gogh-a-life-in-color)

Welcome to a visual journey through the life of one of history’s most influential artists. Though his career lasted only a decade, Vincent van Gogh created over 2,000 artworks that redefined expressionism. This presentation explores his evolution from a struggling missionary to a post-impressionist master.

![image](https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.6/demo/Visual_Coding/Unifed_understanding_generation/entask2/image_1.png)

## Early Struggles & The Dutch Period (1880–1886)[#](https://qwen.ai#early-struggles--the-dutch-period-18801886)

Before picking up a brush, Vincent tried various careers, including teaching and ministry. His early art was somber, reflecting the harsh lives of peasants. Influenced by Rembrandt and Millet, he used dark earth tones to convey empathy and realism. The masterpiece *The Potato Eaters* defines this era—raw, unglamorous, and deeply human.

![image](https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.6/demo/Visual_Coding/Unifed_understanding_generation/entask2/image_2.png)

## Paris & The Explosion of Color (1886–1888)[#](https://qwen.ai#paris--the-explosion-of-color-18861888)

Moving to Paris changed everything. Exposed to Impressionism and Japanese Ukiyo-e prints, Vincent abandoned dark palettes for bright colors and loose brushwork. He experimented with pointillism and complementary colors. This period was crucial for developing his unique voice, though the chaotic city life eventually overwhelmed him, leading him to seek peace in the south.

![image](https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.6/demo/Visual_Coding/Unifed_understanding_generation/entask2/image_3.png)

## Arles: The Peak of Creativity (1888–1889)[#](https://qwen.ai#arles-the-peak-of-creativity-18881889)

In Arles, Southern France, Vincent found his sanctuary. The intense sunlight inspired his most famous works: *Sunflowers*, *The Yellow House*, and *Bedroom in Arles*. He dreamed of an artist colony here. During this prolific year, he produced nearly 200 paintings. However, isolation and mental health struggles culminated in the infamous incident with Paul Gauguin, leading to Vincent’s hospitalization.

![image](https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.6/demo/Visual_Coding/Unifed_understanding_generation/entask2/image_4.png)

## Saint-Rémy & Auvers: Legacy & Final Days (1889–1890)[#](https://qwen.ai#saint-rémy--auvers-legacy--final-days-18891890)

Voluntarily entering the asylum at Saint-Rémy, Vincent continued to paint with fierce determination, creating *The Starry Night*. In his final months in Auvers-sur-Oise, his style became more turbulent yet profoundly expressive. He died at 37, largely unrecognized. Today, his letters to his brother Theo reveal a sensitive, intellectual man whose quest for connection transformed into a universal language of color.

![image](https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.6/demo/Visual_Coding/Unifed_understanding_generation/entask2/image_5.png)

#### Video Understanding[#](https://qwen.ai#video-understanding)

Qwen3.6-Plus not only continues to improve its understanding of video content itself, but also increasingly supports video analysis and processing scenarios that are closer to real-world tasks. Compared with static images, video understanding requires the model to jointly handle temporal information, dynamic changes, and cross-frame relationships, making it a stronger test of the model’s ability to move from perception to understanding and processing. Our goal is for the model not only to understand what is happening in a video, but also to perform further analysis, extraction, and processing based on video content.

[Next]

Inspired by:
[wdkns/wdkns-skills](https://github.com/wdkns/wdkns-skills)

[Next]

#### Visual Agent Applications[#](https://qwen.ai#visual-agent-applications)

Our focus is on how the model can continuously perceive, reason, and take action in an environment. In GUI Agent scenarios, for example, the model can understand the current state of a screen and combine this with planning capabilities to decide and execute the next step. Explorations such as OpenClaw further highlight the potential of multimodal models to complete complex interactive tasks in open environments. Combined with Claude Code-style workflows, multi-hop search, CI, and external tool use, the model can gradually evolve from a single-turn assistant into an execution system for real-world tasks: first understanding the problem, then retrieving information, generating solutions, invoking tools, and iterating based on feedback.

[Next]

## Summary & Future Work[#](https://qwen.ai#summary--future-work)

Qwen3.6-Plus marks a critical milestone in our journey toward native multimodal agents, delivering an unprecedented leap in agentic coding. By directly addressing real-world developer needs, we have laid a robust and reliable foundation for next-generation AI applications. Building on this momentum, our immediate focus shifts to the full rollout of the Qwen3.6 series. In the coming days, we will also open-source smaller-scale variants, reaffirming our commitment to accessibility and community-driven innovation. Looking further ahead, we will continue pushing the boundaries of model autonomy, targeting increasingly complex, long-horizon repository-level tasks. We are deeply grateful for the invaluable feedback from the Qwen3.5 era and eagerly anticipate the groundbreaking projects you will create with Qwen3.6-Plus.

## Citation[#](https://qwen.ai#citation)

Feel free to cite the following article if you find Qwen3.6-Plus helpful:

```
@misc{qwen36plus,
    title = {{Qwen3.6-Plus}: Towards Real World Agents},
    url = {https://qwen.ai/blog?id=qwen3.6},
    author = {{Qwen Team}},
    month = {April},
    year = {2026}
}
```
