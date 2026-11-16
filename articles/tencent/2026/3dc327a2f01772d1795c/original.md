# Introducing Hy4 preview

Source: https://hunyuan.tencent.com/hy4-preview

Introducing Hy4 preview



Tencent Cloud

GitHub

HuggingFace

ModelScope

AtomGit

Today we're releasing Hy4 preview, our most capable model to date. It's a 770B-parameter model with 49B active parameters and a 1M-token context window, and it makes the biggest gains where the work is hardest: long-horizon software engineering, document-heavy office work, and scientific research.

# A new flagship generation
We scaled Hy4 preview on three fronts: model size, context length, and training data.  Stronger pre-training and a substantially larger post-training run compound into another step change in capability — the largest generation-over-generation gain we've measured, and enough to put Hy4 preview at the open-source frontier.


![Hy4 preview-bench.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/9a5ea02f/2026082721321326_51078c894df8469245775f1cab28d1af.png

# Built for productivity
We partnered with top experts inside Tencent — such as software engineers, game developers, finance analysts, and security experts — and built training data around the work they ship. The result is a model that gets meaningfully further on the tasks these teams run every day:
## Software engineering
Better at understanding, planning, debugging, and verifying long-horizon development tasks, with further gains in the visual taste and interaction quality of front-end work.


A desktop 3D viewer for seven Chinese historic buildings, styled as a quiet museum research file: fixed three-column layout, rice-paper background, serif type, one indigo accent, hairline rules. Central Three.js stage with drag-rotate and zoom; no dark tech aesthetic, no page scrolling, nothing upstaging the model.




A full-screen WebGL comic driven by a very long scroll, moving sideways through eleven chapters. A penguin sails to the Arctic to learn how AI really works — the lesson being: ask clearly, get good data, verify, and own your decision. Greyscale hand-drawn art with paper grain, a halftone cursor lens, and floating panels; every line of dialogue exists as separate Chinese and English overlays, switchable without losing scroll position.


A single-file Three.js isometric scene, entirely procedural — a round island town with plaza, ring road, houses, church, castle, lighthouse, farms. Noise terrain with per-zone landforms, buildings properly seated on the ground, plus vehicles, people, boats and animals with real gaits. Custom sky/water/foliage shaders, and a day-night timeline with camera presets.



## Office and analysis
Takes messy context spread across many files and converts it into shareable artifacts — documents, spreadsheets, and presentations — handling data analysis, equations, and financial models with greater precision.


Review 24 reimbursement claims: approve, reduce, or return each one. Dig through the policies (several versions, work out which applies), roster, budgets, invoice ledger and emails yourself. Output a summary table, per-claim reasoning citing sources and arithmetic, a list of suspected fraud, and what documents to chase.


An interactive network of an industry's causal chain — macro conditions down to company valuations. Change one variable, or describe a scenario in plain language, and watch the shock propagate visually until it lands on earnings and valuations. Should look dense and precise, and end with one sharp headline insight.



## Game development
Turns a single prompt into a playable prototype and works fluently with game engines, so developers can keep refining complex projects over multiple turns.


A third-person cartoon 3D game in Unity/Tuanjie: a penguin explores a snowfield, gathers berries, opens chests, fights monsters and escapes. Includes menu/loading/pause/results screens, animation blend tree, inventory, quest HUD, music and sound. All feel-related values exposed as editor parameters.


Using an MCP bridge, procedurally generate a dusk-forest FPS demo in Epic's Electric Dreams project: noise terrain, scattered Megascans foliage, and waves of zombies that charge the player after a trigger fires. A running retreat across open woodland.



A first-person 3D escape room in a study, playable in the browser. Walk around, pick up and combine items, solve three kinds of puzzles (tile lock, number deduction, visual pattern), find the key, get out.


A single offline HTML file: a Vampire-Survivors-style top-down auto-attack roguelike, but bright and hand-painted instead of dark and glowing. Everything is generated at runtime in three.js — no PBR, no post-processing, no external assets. Very long spec covering flat two-tone shading, procedural terrain and vegetation, world-space hit effects with no screen shake, a 12-minute run with weapons/passives/bosses, a live tuning panel, and an automated test suite.


Build the deck-building roguelike described in the attached design doc, using the Godot MCP tool.



## Scientific research
Stronger understanding, reasoning, and problem-solving on hard research questions, with solid progress across AI research, molecular dynamics, condensed matter physics, and pure mathematics.


Hy4 preview managed several Codex sessions in parallel and adjusted its research direction as results came in. On a small-model post-training task it acted as the researcher, coordinating Codex to optimize several evaluation targets at once, and beat Codex exploring on its own across all 8 benchmarks — evidence it can judge direction, organize experiments and iterate on complex R&D work.

Hy4 preview diagnosed bottlenecks in an inference system, then ran multiple rounds of optimization around operator fusion, communication efficiency and related directions, lifting end-to-end throughput 31.8% over baseline. Gains held steady across different context lengths and concurrency levels, showing it can locate bottlenecks and keep improving inference infrastructure without being told where to look.

Working with Hyra, Hy4 preview improved machine-learning force field MD simulation: a 32,512-atom phospholipid bilayer under SO3LR ran 2.0× faster on top of an already heavily optimized JAX implementation, reaching 54.9 ms/step, with a single H20 GPU now able to hold 300,000 atoms. That opens up considerably more headroom for materials screening, drug molecule research and simulating complex biological systems.

For a low-temperature quantum transport device in condensed matter physics, the goal was that in each clock cycle only the target electron wave packet carrying a valid signal reaches the downstream energy detector, while low-energy background and high-energy stray packets are reflected before arriving. Hy4 preview independently built the quantum scattering solver, robustly optimized a five-barrier structure, and verified the result with an independent time-dependent evolution — cutting average leakage in the high-energy stopband from a baseline of 48.2% to 4.8%. It also generated an interactive simulator wrapping the whole solver pipeline, with parameter tuning and re-solving, thereby organizing and executing the full path from multi-stage scientific computing through result validation to a deliverable people can explore.

Working with Hyra, Hy4 preview made a significant breakthrough on the three-dimensional Blaschke–Lebesgue problem, pushing the volume lower bound from 0.380799 all the way to 0.41104. Against the 0.41986 given by the Meissner tetrahedron conjecture, that leaves only a final 2% gap to a complete proof. Full proof: https://github.com/Tencent-Hunyuan/Hyra-results/blob/main/AI4Science/3d_blaschke_lebesgue/3d_Blaschke_Lebesgue.pdf



We also continue to co-design Hy4 preview with Tencent products like CodeBuddy and WorkBuddy, so that gains in the model show up in the work people actually do with it. To check that, we ran a blind side-by-side evaluation: 163 internal experts rated model outputs on 203 engineering tasks.  Hy4 preview came out slightly ahead of both GLM 5.3 (2.99 vs. 2.92 average, 46.8% wins \/ 12.8% ties \/ 40.4% losses) and Kimi K3 (2.99 vs. 2.94, 51.2% wins \/ 7.9% ties \/ 40.9% losses).

Hy4 preview is open-sourced and available today on [Tencent Cloud](https://console.tencentcloud.com/tokenhub/models/detail?modelId=hy4-preview)and [OpenRouter](https://openrouter.ai/tencent/hy4-preview), and you can use it now in Tencent products such as CodeBuddy / WorkBuddy, Yuanbao, and ima. We believe in keeping the model open and affordable: that's how progress gets into more hands.


::: center  
Hy4 preview API Pricing（per 1M tokens）
:::
::: center  
|Cached Input | Input | Output |
| ------ | ------ | ------ |
| $0.042 | $0.834 | $2.501 |
:::


This is an early version of Hy4. There is real headroom left in both pre-training and post-training, and we are shipping with known issues — among them, spending longer than necessary reasoning through complex tasks, and a tendency to over-verify its own work. We'll keep iterating quickly on these. As with Hy3 preview, we would rather ship early and hear what breaks — that's what made Hy3 substantially better, and it's how we will get Hy4 right. We will also keep collaborating closely with Tencent's products and in-house experts to push the boundaries of model intelligence while making it more abundant and affordable.


# Appendix: Benchmark Results
![大Bench图表-new.jpg](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/9a5ea02f/2026082812342438_ecb98509e92e4be02a40ca358414133a.jpg
