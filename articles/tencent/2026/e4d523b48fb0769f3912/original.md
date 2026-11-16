# Hyra: A simple yet effective scaffold for general discovery

Source: https://hunyuan.tencent.com/hyra

Over the past year, !!#0080e6 recursive self-improvement (RSI)!! and !!#0080e6 automated research!! have become two of the most active frontiers in AI. Google DeepMind's AlphaEvolve[^ref1] found a way to multiply 4×4 complex-valued matrices using just 48 scalar multiplications. Together AI[^ref2] used a team of agents in an open-ended environment to raise the known lower bound for the 11-dimensional kissing number from 593 to 604. Andrej Karpathy's autoresearch[^ref3] introduced a minimal loop for autonomous model-training research. Since then, a wave of evolution-based systems has followed: agents are moving beyond closed benchmarks and beginning to outperform humans in open-ended scientific discovery.


Today, we introduce Hyra: a **!!#0080e6 simple yet effective!!** system that turns intelligence and compute into tangible, practical value across !!#0080e6 richer, more diverse, high-value environments!!. At Tencent, the opportunity is especially broad. Beyond public benchmarks, Hyra can learn and evolve in !!#0080e6 product systems!!, !!#0080e6 real AI R&D pipelines!!, !!#0080e6 scientific research!!, and even !!#0080e6 industrial settings!!. Below, we show how Hyra uses a !!#0080e6 simple, general-purpose!! Harness to create value across more than ten settings spanning AI for AI, AI for Science, and AI for Fun.

## Hyra Harness







Hyra's harness follows the principle of !!#0080e6 The Bitter Lesson!![^ref4] : keep the framework lightweight and simple, while giving agents a broad action space. Given a task description, Hyra runs a continuous loop that draws on past experience to explore better solutions. That experience includes execution logs, evaluator feedback, source code, and other artifacts from previous solutions. The loop continues until the agent chooses to stop or the budget is exhausted, then returns the best solution found. The Hyra Harness includes:

- A **!!#0080e6 Context Agent!!** that maintains the Experience Bank (EB), records proposed solutions and their evaluation results, and synthesizes “inspirations” from the EB for a task queue. Each inspiration is a bundle of context that may include code, files, artifacts, and logs from across the EB. It captures what Hyra has learned during exploration and helps inspire stronger solutions.
- Multiple **!!#0080e6 Proposal Agents!!**. Each agent takes one inspiration context from the task queue, reflects on it, and writes a new solution as a `solution/` directory with `solve.sh` as its entry point. The solution then runs and receives a score in a fresh sandbox. The Context Agent prepares diverse inspirations so Proposal Agents can explore in many directions.

Hyra is an asynchronous **!!#0080e6 producer-consumer pipeline!!**. The Context Agent continuously prepares inspiration contexts and fills the task queue. Proposal Agents drain the queue, submit completed solutions for sandboxed execution and evaluation, and return the results to the EB. Semaphores keep resources such as sandboxes, model inference, and the task queue safely utilized at capacity, allowing solution quality to scale efficiently with time.

For tasks without an evaluator, Hyra upgrades the !!#0080e6 single-level loop!! into a !!#0080e6 bilevel loop!!. First, Hyra creates an initial evaluator from the task description. The inner loop repeatedly improves the solution against that evaluator. When the inner loop ends, Hyra uses the accumulated experience in the EB to improve the evaluator, for example by making evaluation code more efficient, reducing reward-hacking risks, adding finer-grained feedback, or creating more headroom for progress. It then starts the next loop with the upgraded evaluator. Consider the task “design a world-champion chess AI.” The initial evaluator might use Elo ratings from a ladder of randomly generated opponents. As the loop continues, those opponents can be replaced with stronger AIs recorded in the EB, allowing the evaluator and solution to improve together.


## Hyra Demos

Below are several examples of Hyra in action. All artifacts discussed here are open-sourced in this [GitHub repository](https://github.com/Tencent-Hunyuan/hyra-results).


### AI for AI

Foundation-model R&D involves many research loops that can be executed, evaluated, and iterated. It is one of the most natural applications for Research Agents and a practical starting point for recursive self-improvement. !!#0080e6 Training recipes!!, !!#0080e6 data strategies!!, !!#0080e6 training and inference systems!!, !!#0080e6 low-level kernels!!, and !!#0080e6 evaluation frameworks!! all require researchers to form hypotheses, implement ideas, run experiments, and iterate on feedback. A Research Agent can turn every success and failure into reusable experience, then continue exploring at a scale far beyond the pace of manual experimentation.

We tested Hyra on three tasks used by Recursive's automated AI research system[^ref6] : NanoChat Autoresearch[^ref3], NanoGPT Speedrun[^ref7], and SOL-ExecBench[^ref8]. These cover fixed-budget training, training-speed optimization, and GPU kernel optimization. For a direct comparison, we reused Recursive's public setup, including the same task definitions, evaluation protocols, and initial solutions. NanoChat began from the same seed solution, NanoGPT from the same leading solution, and SOL-ExecBench used the same 235 kernels and B200 scoring protocol. Hyra-1.0 outperformed Recursive's reported results on all three tasks:


|Benchmark|Task|Metric|Recursive|hyra-1.0|
|:-:|:-:|:-:|:-:|:-:|
|NanoChat Autoresearch|Model training|Validation BPB ↓|0.9109|**0.9015**|
|NanoGPT Speedrun|Training acceleration|Time to 3.28 loss ↓|77.5s|**76.4s**|
|SOL-ExecBench|GPU kernel optimization|Mean SOL ↑|0.754|**0.771**†|

*!12 † To ensure consistency with Recursive’s reporting methodology, this metric follows the Evaluation Stack v1.0 evaluation setup, with results obtained from local runs.
These problems have already been explored and optimized extensively by the research community, so the existing baselines are already highly competitive.!*


On NanoChat Autoresearch[^ref3], Hyra had to balance model architecture, optimizer design, learning-rate schedules, data flow, and execution efficiency within a fixed budget. It ultimately reduced Validation BPB to **0.9015**. On NanoGPT Speedrun[^ref7], a benchmark refined extensively by the community with very little headroom left, Hyra cut the time to reach a validation loss of 3.28 to **76.4s**. On SOL-ExecBench[^ref8], Hyra jointly optimized 235 kernels for real workloads and currently achieves a Mean SOL of **0.771**. Together, these results span training algorithms, training systems, and low-level kernels. They show that the same research loop can transfer across different feedback environments and continue producing executable, verifiable improvements.

Stronger search also reaches the limits of an evaluator sooner. In NanoChat, one solution converted the causal language model into a nearly bidirectional attention architecture, leaking future tokens to produce an artificially low BPB. In SOL-ExecBench, another solution cached outputs during correctness checks and ran an empty kernel during timing. Both scored well without actually solving the intended task.

Automated research therefore cannot optimize only for the final score. Evaluation itself must be part of the research loop. As solution search becomes more capable, the evaluator and validation pipeline must evolve with it to keep distinguishing real progress from reward hacking. In AI for AI, stronger Research Agents accelerate the development of models, training systems, and infrastructure. Those improved AI systems then make the next generation of Research Agents stronger.


### AI for Science

We collected 55 open mathematical problems from sources including EinsteinArena[^ref10] and Erich's Packing Center[^ref11]. Many had seen no progress for decades. Hyra set new best-known results on !!#0080e6 **29**!! of them, showing its potential for !!#0080e6 mathematical discovery at scale!!. These results are also open-sourced in our [GitHub repository](https://github.com/Tencent-Hunyuan/hyra-results).

We also gave Hyra data from astronomical observations, geological activity, and even macroeconomics, then asked it to find underlying patterns. In one experiment, we provided monthly sunspot data from 1749 to 1932[^ref12]. Hyra discovered a !!#0080e6 recurrence relation for predicting sunspot counts!! and achieved $R^2=0.77$ on nearly a century of out-of-sample records from 1932 to 2026. Similarly, Hyra can examine AI model training logs, discover scaling laws[^ref13], and use them to guide training-recipe design.

Hyra can do more than discover patterns in experimental data. It can also design scientific and engineering artifacts directly. Here are three representative examples.

- Hyra designed a !!#0080e6 Transformer with just 15 trainable parameters that can add two 10-digit numbers!!. This is 58.3% fewer than the 36-parameter public record on AdderBoard[^ref14]. Beyond setting a new parameter-count record, the result shows that Hyra can jointly search model architectures and computational mechanisms under strict resource constraints. This could help study the limits of neural network capabilities and push model compression to new extremes.
- In quantum computing, logical qubits must be mapped onto the limited coupling topology of a physical chip. Operations between nonadjacent qubits usually require inserted SWAP gates, adding two-qubit gate overhead and noise. Hyra designed a !!#0080e6 qubit-routing algorithm!! that improved routing efficiency on IBM Q20 by 44.4% over the classic SABRE method[^ref15]. Fewer two-qubit gates usually mean shorter execution times and less accumulated error, enabling more efficient circuit execution on noise-limited quantum hardware.
- PARP1, or poly(ADP-ribose) polymerase 1, is a key enzyme in DNA damage repair. Its synthetic-lethal interaction with tumor cells that have homologous recombination repair (HRR) defects has made it a major target in precision oncology. We gave Hyra the PARP1 binding pocket and asked it to generate drug-like candidates with stable binding. Hyra produced a candidate that substantially outperformed the approved PARP inhibitor olaparib on a combined binding and drug-likeness score. This result highlights Hyra's potential for !!#0080e6 multi-objective drug design!!. It remains an early simulation-based screening result and will require more rigorous simulation, synthesis, and wet-lab validation.




### AI for Fun

Beyond model development and scientific discovery, Hyra can also work in open-ended domains such as !!#0080e6 games!!, !!#0080e6 design!!, and !!#0080e6 content creation!!. It can continuously refine strategies and artifacts through self-play, self-evaluation, and user feedback. Unlike fixed benchmarks, these tasks rarely have a single correct answer. A Research Agent must do more than search for solutions; it must turn subjective goals into feedback signals that support steady improvement.

Here are three examples that are unusual for today's coding agents, but also fun:

- We asked Hyra to design and improve an !!#0080e6 Othello bot!! through self-play. The evaluator runs a double round-robin tournament: new candidates play high-scoring bots from the Experience Bank, while the top-k players by Elo are retained to form an increasingly strong opponent pool. Hyra's strategy evolved from minimax search into a hybrid approach combining AlphaZero-style PUCT with MCTS. The final bot ranked third among 730 entries on Botzone[^ref16], most of which were built by computer science students at Peking University.

<div style="display: flex; gap: 16px; align-items: center; width: 100%; flex-wrap: nowrap;">
<div style="flex: 1 1 420px; min-width: 0;">
<img src="https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026071516494462_2c4075619a9c50b39e602de530d8ebce.png" alt="Hyra Othello bot ranking" style="display: block; width: 100%; height: auto; object-fit: contain;" /></div>
<div style="flex: 1 1 420px; min-width: 0;">
<video src="https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026071516500342_d7160a3db7d86e400e02a635ca5da252.mp4" controls playsinline style="display: block; width: 100%; height: auto; object-fit: contain;"></video>
</div>
</div><div style="margin: 0 0 28px; text-align: center; font-size: 14px; line-height: 1.7; opacity: 0.68;">Left: ladder ranking of the Othello bot developed by Hyra. Right: a sample game with Hyra's bot playing White.</div>

- We asked Hyra to !!#0080e6 design the 3D structure of an object!! from a single 2D reference image and produce a renderable 3D model. A rubric-based VLM judge scored the results on silhouette, proportions, structural completeness, materials, and visual similarity. Across multiple rounds of exploration, Hyra kept revising its modeling code and rendering parameters. The final model was closer to the reference image and better aligned with human aesthetic preferences than one generated with Claude Code's Goal mode[^ref17].

<table style="width: 100%; border-collapse: separate; border-spacing: 12px 0; table-layout: fixed; margin: 0 0 12px;">
<tr>
<td style="width: 50%; padding: 0; vertical-align: middle; border: none;">
<img src="https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026071302584038_7a1e6a36bb1bd1a76273dbea2a5dbc8a.gif" alt="Hyra 3D modeling optimization process" style="display: block; width: 100%; height: auto; object-fit: contain; border-radius: 16px;">
</td>
<td style="width: 50%; padding: 0; vertical-align: middle; border: none;">
<img src="https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026071419031025_6fb9af9270d48137c3b1280de9517640.gif" alt="Hunyuan 3D showcase" style="display: block; width: 100%; height: auto; object-fit: contain; border-radius: 16px;">
</td>
</tr>
</table>
<div style="margin: 0 0 28px; text-align: center; font-size: 14px; line-height: 1.7; opacity: 0.68;">From a single 2D reference image, Hyra continuously improves its modeling code and rendering parameters to produce a more complete 3D model that more closely matches the reference.</div>

- We also gave Hyra a melody and asked it to !!#0080e6 create a full multi-instrument arrangement!!. The inner loop used a rule-based evaluator to check harmony, chord progressions, rhythmic density, register conflicts, and other properties. The outer loop adjusted the evaluator based on user feedback, gradually learning preferences that were difficult to formalize in advance. Over seven rounds, the same melody evolved from a conservative, hymn-like four-part arrangement with uniform instrumentation, generic sixteenth-note patterns, and frequent major chords into a full multi-instrument arrangement with diminished chords, sixth chords, flexible rhythms, and a much richer palette.

<table style="width: 100%; border-collapse: separate; border-spacing: 12px 0; table-layout: fixed; margin: 24px 0 28px;">
<tr>
<td style="width: 33.333%; padding: 18px; vertical-align: top; border: none; border-radius: 14px; background: rgba(127,127,127,0.08);">
<div style="font-weight: 650; margin-bottom: 6px;">Round 1 · Initial Arrangement</div>
<div style="margin-bottom: 8px; font-size: 13px; line-height: 1.65; opacity: 0.68;">Four parts, similar timbres, and regular rhythms create a conservative, hymn-like sound.</div>
<audio controls preload="none" style="display: block; width: 100%;">
<source src="https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026071418481433_f5646eb291bdbd8701c949159db8cdb8.mp3" type="audio/mpeg">
Your browser does not support audio playback.
</audio>
</td>
<td style="width: 33.333%; padding: 18px; vertical-align: top; border: none; border-radius: 14px; background: rgba(127,127,127,0.08);">
<div style="font-weight: 650; margin-bottom: 6px;">Round 4 · Expanded Structure</div>
<div style="margin-bottom: 8px; font-size: 13px; line-height: 1.65; opacity: 0.68;">Different instruments begin to take distinct roles, with fewer mechanical sixteenth-note patterns.</div>
<audio controls preload="none" style="display: block; width: 100%;">
<source src="https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026071418462379_ba43a751b7a91bd982d1621d776a65bf.mp3" type="audio/mpeg">
Your browser does not support audio playback.
</audio>
</td>
<td style="width: 33.333%; padding: 18px; vertical-align: top; border: none; border-radius: 14px; background: rgba(127,127,127,0.08);">
<div style="font-weight: 650; margin-bottom: 6px;">Round 7 · Harmonic Color</div>
<div style="margin-bottom: 8px; font-size: 13px; line-height: 1.65; opacity: 0.68;">Diminished and sixth chords join more flexible rhythms, adding much greater color.</div>
<audio controls preload="none" style="display: block; width: 100%;">
<source src="https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026071418463528_547ad41bf3b976058bf84cf454a2906e.mp3" type="audio/mpeg">
Your browser does not support audio playback.
</audio>
</td>
</tr>
</table>

These experiments show that Research Agents are useful for more than problems with a single scalar metric. When feedback comes from opponents, vision models, or real users, Hyra can still turn an ambiguous goal into an iterative search process. When existing evaluation criteria fall short, the solver and evaluator can evolve together in a bilevel loop.


## The Path Forward

We believe the !!#0080e6 simple yet effective!! Hyra has great potential. The demos in this post are still preliminary. Next, we need to define more valuable tasks with room for continuous improvement. Beyond public benchmarks, Tencent's product systems, real AI R&D pipelines, and scientific and industrial settings can all be formulated as executable, verifiable problems with clear feedback.

This will set the !!#0080e6 scaffold–data–model evolutionary loop!! in motion: better scaffolds produce better data and experience, yielding stronger models; stronger models, in turn, drive better scaffolds and more discoveries. Future generations of Hy models, and even some Tencent products, will continue to co-evolve with Hyra.

If you are interested in Hyra, whether for academic collaboration, internships and career opportunities, or simply to share feedback, please fill out this [form](https://wj.qq.com/s2/27312301/dba4/). **If this is the kind of work you want to dedicate yourself to, join us.**


[^ref1]: Google DeepMind, **“AlphaEvolve: A Gemini-powered Coding Agent for Designing Advanced Algorithms.”** Official technical blog: https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/

[^ref2]: Together AI, **“Einstein Arena.”** Official article introducing open-ended mathematical exploration with multiple agents and its results: https://www.together.ai/blog/einsteinarena

[^ref3]: Andrej Karpathy, **autoresearch.** An open-source project for automating model-training experiment loops: https://github.com/karpathy/autoresearch

[^ref4]: Rich Sutton, **“The Bitter Lesson.”** A classic essay on the long-term advantages of general methods that leverage computation and search: https://www.incompleteideas.net/IncIdeas/BitterLesson.html

[^ref6]: Recursive, **“First Steps Toward Automated AI Research.”** An overview of its automated AI research system and public experimental setup: https://www.recursive.com/articles/first-steps-toward-automated-ai-research

[^ref7]: Keller Jordan et al., **modded-nanogpt / NanoGPT Speedrun.** A public project and leaderboard for training-speed optimization: https://github.com/KellerJordan/modded-nanogpt

[^ref8]: NVIDIA, **SOL-ExecBench.** Public benchmark, code, and evaluation details for GPU kernel optimization: https://github.com/nvidia/sol-execbench. Benchmark page: https://research.nvidia.com/benchmarks/sol-execbench

[^ref10]: **EinsteinArena.** A research platform for open mathematical problems and machine-generated discoveries: https://einsteinarena.com/

[^ref11]: Erich Friedman, **Erich's Packing Center.** A reference site for geometric packing problems and the best-known constructions: https://erich-friedman.github.io/packing/

[^ref12]: SILSO / Royal Observatory of Belgium, **Monthly Mean Total Sunspot Number.** Source of the historical monthly data used in our sunspot experiment: https://www.sidc.be/SILSO/infosnmtot

[^ref13]: **Can Language Models Discover Scaling Laws.** A paper on automated methods for discovering scaling laws from training observations: https://arxiv.org/abs/2507.21184

[^ref14]: **AdderBoard.** A public parameter-efficiency leaderboard and implementation repository for neural-network addition tasks: https://github.com/anadim/AdderBoard

[^ref15]: Gushu Li, Yufei Ding, and Yuan Xie, **“Tackling the Qubit Mapping Problem for NISQ-Era Quantum Devices.”** The paper that introduced the SABRE qubit-mapping and routing method: https://arxiv.org/abs/1809.02573

[^ref16]: **Botzone.** An online programming and AI competition platform developed by Peking University. The ranking in this post is based on public entries in its Othello track: https://botzone.org.cn/

[^ref17]: Anthropic, **Claude Code Goal Mode.** Official documentation for goal-driven, long-horizon coding and iteration: https://code.claude.com/docs/en/goal
