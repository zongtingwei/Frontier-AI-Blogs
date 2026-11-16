# Hyra 2.0: The Next Step for Auto Research

Source: https://hunyuan.tencent.com/hyra2

Three months ago, we released Hyra 1.0[^ref1]: a minimalist agent loop for general scientific research problems. One week after its release, powered by the open-source model Hy3, Hyra solved a problem in additive combinatorics that had remained open for more than fifty years: the optimal exponent relating sumsets and difference sets[^ref2]. This marked !!#0080e6 the first fully autonomous solution to an open mathematical problem by a Chinese open-source model!!.

Eleven days after the release of Hyra 1.0, OpenAI announced new results on 10 long-standing open problems[^ref3] achieved by an internal version of its next-generation model, Astra. In the two-plus months that followed, OpenAI also announced a solution to the Navier–Stokes Millennium Prize Problem[^ref4] and released 722 mathematical manuscripts produced by its internal models[^ref5]. AI-driven automated research is advancing at breakneck speed.

Hyra 1.0 showed that if you give AI a difficult problem with clear evaluation criteria and let it keep trying in a loop, it has a chance to surpass the best results to date. Over the past three months, the community has continued to explore this approach, spending large numbers of tokens and making new progress on additional difficult problems.

With this path now established, we want to look further ahead: what comes next for automated research?

- Now that AI can solve many problems that have eluded humans, where is the research paradigm headed?
- How can we make AI-driven research more economical and sustainable?
- Many difficult problems remain beyond AI's reach. Where are the bottlenecks?

These three questions may seem to point in different directions, but our answer to all of them is the same: **!!#0080e6 improving tools!!**.

In recent years, AI4Science has undergone several paradigm shifts: from models and systems built for specific problems, such as AlphaFold[^ref6], AlphaEarth[^ref7], and AlphaGeometry[^ref8], to agents powered by general-purpose models that tackle scientific problems directly, exemplified by AlphaEvolve[^ref9] and Hyra 1.0[^ref1]. Hyra 2.0 aims to take this one step further by !!#0080e6 involving general-purpose agents in the development and improvement of scientific tools and models!!, so that the results of a single development effort can be reused across future research.


![01-research-paradigm.png#S#R #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026110122491024_819c896eb854e0890a93b27b99e198d1.png

*!12 Figure 1: From solving problems to building tools. The top panels show researchers developing specialized scientific models and general-purpose agents solving research problems directly. The bottom panel shows Hyra 2.0's goal: agents develop and improve scientific models, research workflows, and software tools that can be reused in future research.!*


## From Answers to Tools

The breakthroughs from the !!#0080e6 “keep sampling until you hit a solution” approach!! that has swept the community are certainly valuable. But their results do not automatically improve our capacity for the next research effort or produce compounding gains in intelligence.

Tools are different. !!#0080e6 Improve a tool, and every downstream task that uses it benefits!!.

As Xunzi put it: “The noble person is no different in innate nature; they excel at making use of external things.”

Here, these “external things” are tools: methods and systems that humans or agents can use repeatedly to help accomplish a class of tasks. Depending on how their capabilities are encoded, tools fall broadly into two categories:

- !!#0080e6 Symbolic tools!! explicitly express methods as code, rules, or procedures—for example, search algorithms, verification programs, data processing pipelines, and research workflows. They encode “how to accomplish a task” as executable operations or steps to follow. Improving these methods can change a tool's capabilities and efficiency;
- !!#0080e6 Parameterized tools!! use training to store patterns learned from data and feedback in model parameters. Examples include general-purpose language models for understanding, generation, and reasoning, as well as scientific models for protein design.

The greatest value of tools lies in their !!#0080e6 reusability!!. Better tools expand an agent's action space and improve its efficiency, which in turn improves both its performance and efficiency across benchmarks—for example, by using better tools to solve a Terminal Bench[^ref10] task.

Tools also exist at different levels. Consider mathematics: solving one problem gives you an answer; building a workflow suited to that class of problems, or training a model with stronger mathematical reasoning, has the potential to help solve countless problems. A level above that is a system that can automatically train such models. At the top is a system that can automatically perform any task: AGI.

The higher we climb, the more general the tools become and the more tasks they benefit. Their development cycles also grow longer, their development environments more complex, and the work itself more difficult.

These improvements are already beginning to happen. When we released Hunyuan Hy4 preview in late August, our blog[^ref11] showed how Hyra worked with it to accelerate force-field models for molecular dynamics. Three weeks later, Anthropic disclosed that Claude had accelerated more than 30 open-source biomolecular models in under four weeks[^ref12]. Accelerating an existing model is relatively easy, however, because feedback arrives quickly. The harder challenge is !!#0080e6 building a new model end to end!!, from design and implementation to deployment. This is the more demanding step that Hyra 2.0 aims to climb: !!#0080e6 **becoming the best system for creating tools**!!.

In the context of !!#0080e6 recursive self-improvement (RSI)!!, developing large models itself requires many tools: training infrastructure, data synthesis pipelines, and inference systems. We hope Hyra 2.0 can help improve these tools and train better next-generation Hy models, which can in turn become tools that Hyra 2.0 uses. If so, !!#0080e6 the better the tools it builds, the stronger the tool-building system becomes!!; and the stronger the system, the better it can build the next tool.


## A Harness Built to Improve Tools

Developing tools places different demands on a harness than solving individual problems. Training a model involves designing an approach, implementing code, training, evaluating, and revising repeatedly. The whole process can take days or even weeks. When several projects are running in parallel, there are also experiments to wait for, resources to allocate, and research directions to adjust. This work is difficult to manage through a single, ever-lengthening agent session.

We began by connecting Hyra 2.0 to the team's !!#0080e6 actual research and development environment!!: aligning requirements with researchers in WeCom, submitting and managing experiments on the compute platform, implementing and validating changes in code repositories, and preserving experimental records and artifacts. Operations involving substantial compute expenditure or shared-knowledge synchronization require the appropriate human approval; the system continues to advance work that has already been authorized.

Research is organized into three levels: **!!#0080e6 Overall!!**, **!!#0080e6 Mission!!**, and **!!#0080e6 Worker!!**. Overall communicates with human researchers, manages project priorities, and coordinates resources and key decisions. Each Mission takes long-term responsibility for a research problem, choosing research directions, designing experiments, organizing Workers, and taking responsibility for the conclusions. It must judge which hypotheses warrant further investment, which results need review, and when to change direction. Workers can independently read code, run experiments, analyze failures, propose new ideas, and challenge the Mission. Different Workers can use different models to offer distinct analyses and review perspectives.

A Mission can arrange exploratory research, experiment execution, and independent review at the same time. Once tasks enter a !!#0080e6 persistent queue!!, the scheduler launches Workers according to priorities, dependencies, and resource limits. While one task waits for training results or human approval, others can continue. Agents can also schedule their next wake-up time and resume work when an experiment finishes or a checkpoint is reached.

Progress across parallel research efforts is recorded on the !!#0080e6 Research Board!!, including ideas, experimental findings, evidence, and key decisions. Other agents read routine updates asynchronously. Issues that require action are sent as messages, and recipients must respond explicitly. This allows Workers to work for extended periods while Missions keep track of progress across research directions, without frequently interrupting ongoing work.

![02-harness.png#S#R #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026110122493216_d526226be878245ca7a67551fd81ebcc.png

*!12 Figure 2: The Hyra 2.0 harness. Overall coordinates goals and resources, Missions guide research, and Workers explore ideas and run experiments. A persistent task queue, collaboration records, and independent review support long-running research. The bottom row stores project state, agent memory, and shared knowledge separately, while reusable methods are distilled into skills for future tasks.!*

When a Worker reports completion, it must attach evidence such as code versions, experimental results, logs, or raw execution traces. The Mission can inspect records of the actual actions taken to check whether the experiments support the reported conclusions. When independent verification is needed, the system launches a new !!#0080e6 Review Worker!!, giving it the original problem and evidence first to reduce the influence of the original Worker's conclusions. A review may uncover errors, or it may find that the available evidence supports only a narrower conclusion. These findings must be faithfully retained.

Although tool development takes time, much of what is learned can be reused. Troubleshooting methods that prove effective after one failed training run can help with later runs. Validation procedures developed to check numerical agreement can be reused for other models. Flaws found during review can become automated checks in the toolchain. The more expensive each attempt, the more important it is to preserve these lessons so that later projects do not have to repeat the same trial and error.

To this end, Hyra 2.0 stores project state, agent working memory, and reusable knowledge separately. The task queue and Research Board record the project's collaboration state. Each agent maintains its own hierarchical memory of its current understanding, key hypotheses, ruled-out approaches, and next steps. Knowledge that can be reused across tasks goes into !!#0080e6 Books, a shared knowledge base!!.

Entries in Books must explain the method, the rationale, and the conditions under which it applies, with the original evidence attached. These lessons are categorized as !!#0080e6 “Observations,” “Verified,” and “Conventions”!!: a phenomenon found in a single experiment can be recorded as an observation for future reference; only independently reproduced findings can serve as reliable evidence; and conventions that affect team behavior require human confirmation. Existing entries are revised as new evidence emerges.

During project retrospectives, transferable methods are also organized into skills. For example, experience accumulated while training models has already been distilled into a set of skills for use in subsequent tasks. These skills are themselves tools created by Hyra 2.0, and they continue to be revised and refined through use. What we call !!#0080e6 continual learning!! includes preserving effective methods developed through research so that later projects can use them directly and improve them further.

## Initial Results

Hyra 2.0 has already developed and improved a range of tools. We will continue to publish these results in our [GitHub repository](https://github.com/Tencent-Hunyuan/hyra-results/) for the community to examine and reuse.

### HyInv: Designing 128 Protein Sequences in 50 Milliseconds

HyInv and HyPLM, introduced below, were both trained from scratch by Hyra 2.0. They represent the step described earlier: !!#0080e6 moving from accelerating existing models to developing entirely new ones!!.

HyInv addresses the inverse folding problem in protein design: given a target backbone, find protein sequences that can fold into that structure. It is a foundational tool for drug design, enzyme engineering, and library construction.

HyInv is a graph neural network with just !!#0080e6 1.96 million parameters!!. Its pretraining, supervised fine-tuning, reinforcement learning, and inference optimization were all carried out by Hyra 2.0. Hyra 2.0 also designed a two-step “draft, then revise” sampling method for it.

Compared with ProteinMPNN[^ref13], which is widely used in the pharmaceutical industry, HyInv generates sequences that match the target structure more closely, !!#0080e6 **at 57 times the generation speed**!!.

![03-hyinv-hyplm.png#S#R #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026110122495522_7762b0a2f28f902bcdac5742b7dab3d1.png

*!12 Figure 3: Performance and speed comparisons for HyInv and HyPLM-Flash. Left: sequences generated per second (horizontal axis) and design quality measured by scTM (vertical axis). Right: inference throughput in thousands of residues per second (horizontal axis) and mean normalized evaluation score (vertical axis). Higher and further right is better in both panels. Bubble size indicates parameter count, using logarithmic scaling on the left and linear scaling on the right.!*

### HyPLM: Training an Efficient Protein Language Model from Scratch

Protein language models learn patterns from sequences and are widely used to assess the effects of mutations, annotate protein function, and assist in protein design. These models are called repeatedly, so improvements in training and inference efficiency can benefit many downstream tasks.

HyPLM-Flash, trained by Hyra 2.0, has 650 million parameters and was trained on a total of 726 billion tokens. This is 0.73 times the training token count of ESM-2 650M[^ref14], and between one-fifth and one-eighth of the counts used by E1-600M[^ref15] and ESM C 600M[^ref16]. Among the 12 protein language models compared, !!#0080e6 HyPLM-Flash has the fastest inference speed!! and !!#0080e6 **ranks third on average across 35 evaluation tasks**!!.

We will publish technical reports detailing the development of HyInv and HyPLM for the community to consult and build on. Both models can also be called by agents for tasks such as drug design. We will continue developing scientific models like these to comprehensively improve the tools currently used in industrial drug development.

### HyFF: An Atomistic Foundation Model for Large-Scale Molecular Simulation

HyFF is an atomistic foundation model for molecular simulation. Given atomic species and coordinates, it predicts the system's energy and the forces on each atom, allowing it to serve as a machine-learning force field for molecular dynamics simulations. This enables researchers to track molecular motion and reactions at the atomic scale, providing a foundational tool for drug design, enzyme engineering, and materials research and development.

HyFF comes in five sizes, ranging from 2.3 million to 1.2 billion parameters. All are trained on large-scale datasets from quantum-chemical calculations, cover 83 elements, and support charged and open-shell systems. Each atom uses only the subnetwork corresponding to its element, increasing model capacity while keeping computational costs under control. We compared HyFF with 16 publicly available models. !!#0080e6 **All five HyFF models lie on the accuracy–speed Pareto frontier in the evaluation**!!. HyFF has already been used in simulations: a 100-nanosecond simulation of an aquaporin membrane system with nearly 60,000 atoms showed water molecules lining up in single file and passing through the channel one by one; in an enzyme system with 46,000 atoms, starting from a selected initial state, we observed !!#0080e6 a complete reaction involving bond breaking and bond formation!!.

![04-hyff.png#S#R #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026110122501259_d5b56b48282ba86fc587b0f2a00cdc37.png

*!12 Figure 4: Accuracy–speed comparisons between HyFF and publicly available models. Left: energy prediction error. Right: force prediction error. In each panel, the horizontal axis shows time per molecular dynamics step, and the vertical axis shows mean absolute error (MAE); lower and further left is better. Green circles represent the five HyFF model sizes; other markers represent the comparison models.!*

### HyProver: Organizing Mathematical Exploration into a Reusable Workflow

HyProver is an !!#0080e6 agent workflow for proofs in pure mathematics!! that combines high token efficiency with strong exploratory capabilities. As it runs, the system continually searches the literature, follows leads, reformulates problems, proposes conjectures, and establishes mathematical facts, tackling difficult problems in an organized way, much like a human mathematician. When exploring possible approaches, it does not spread its efforts indiscriminately. Instead, it uses tokens efficiently, reformulating problems to connect different branches of mathematics or independently proposing intermediate conjectures, and pursuing promising directions.

HyProver has already fully solved many open mathematical problems. Among them, we have worked with mathematicians to verify and write up proofs of !!#0080e6 **Shing-Tung Yau's conjecture on circle actions**!! and !!#0080e6 **Petty's equilateral set conjecture in five dimensions**!![^ref17].

![05-hyprover.png#S #R #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026110122502614_d49705067f79e17fadad40358ec1ac1c.png

*!12 Figure 5: HyProver's mathematical research workflow. Research agents propose intermediate conjectures, proof Workers attempt to construct proofs, and an independent LLM reviews them in a fresh context. Open conjectures and lemmas that pass review are stored in shared research notes; these lemmas can serve as premises for further exploration.!*


### HyQEC: Constructing New Quantum Codes and Rigorously Verifying Code Distance

Quantum error correction uses multiple physical qubits to protect logical qubits. Reducing this overhead is one of the central questions in quantum code research. To address it, Hyra 2.0 developed HyQEC: a !!#0080e6 construction and verification system!! for quantum low-density parity-check (qLDPC) codes, supporting new code construction, code-distance search, and proofs of exact code distance.

For new code construction, Hyra 2.0 designed the Split Pauli-CPM algorithm and constructed and rigorously verified the quantum code $[488,123,22]$. Its encoding-efficiency metric, $kd^2/n$, reaches 122.0—!!#0080e6 **an improvement of approximately 48%**!! over the previous leader in the qLDPC Challenge[^ref18] under the constraints of non-CSS codes with check weight at most 8. The system also constructed a range of low-overhead quantum codes, setting new records for the lowest known encoding overhead under the corresponding parameter constraints.

For code-distance verification, HyQEC includes a GPU-accelerated search algorithm and two independent tools for exact proofs. Its search throughput is !!#0080e6 **8–55 times**!! that of the original 8-thread CPU tool. When reviewing existing results, it tightened the code-distance upper bound for the previously top-ranked code from 95 to 86 and !!#0080e6 certified exact code distances for 178 of the leaderboard's 187 entries!!.

This toolkit can help researchers find new codes while providing a reliable basis for comparing and selecting quantum codes. We will release HyQEC for community use in the future.

### Dexterous Hands: Autonomously Designing More Efficient Robot Structures

Dexterous hands are important tools for robotic object manipulation. Traditional approaches typically fix the mechanical structure first and then train a control policy. Yet finger layouts and lengths also affect a robot's manipulation capabilities. Hyra 2.0 is extending its exploration to robot body design, autonomously searching for better mechanical structures.

In an in-hand object rotation task, Hyra 2.0 autonomously discovered an unusual five-finger design: the five fingers are arranged around the palm, increasing progressively in length like a spiral staircase. We call it the !!#0080e6 **“Spiral Staircase Hand”**!!. Interestingly, this hand did not stand out in initial testing: its rotation speed was about 11% slower than the best design in the paper[^ref19]. But after policy fine-tuning with the same budget, it pulled ahead.

In the more stringent DR5 simulation evaluation, the Spiral Staircase Hand achieved a rotation speed of 3.277 rad/s, !!#0080e6 **28.6% faster**!! than the paper's best design after policy fine-tuning with the same budget. It completed 21% more targets and had a lower instability rate.

This result suggests that !!#0080e6 the mechanical structure that performs best initially may not deliver the best performance after training!!. Although the current results are limited to simulation and have yet to be validated on physical hardware, they demonstrate the potential of AI to autonomously explore robot structures and control policies. We hope to extend Hyra 2.0's tool development capabilities beyond software and models into the physical world.

<div style="display: flex; gap: 16px; align-items: center;">
<div style="flex: 1; min-width: 0;">

![Dexterous hand structure comparison#100%#auto](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026102811035438_af34c413269ee378f8775399526b4526.png

</div>
<div style="flex: 1; min-width: 0;">

!video[main_hyra_vs_dextra_v5.mp4](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026102811040475_ed180bd7e2a03b8abb0087d1bca06592.mp4

</div>
</div>

*!12 Figure 6: Structural and simulated performance comparisons between the “Spiral Staircase Hand,” autonomously designed by Hyra 2.0, and Dextra. Left: a structural comparison with the best five-finger design from House of Dextra[^ref19]. Right: an object rotation comparison with Dextra Baseline. In the DR5 simulation evaluation, after policy fine-tuning with the same budget, Hyra Hand achieves a 28.6% higher average rotation speed (3.28 vs. 2.55 rad/s).!*

### XiangShan: Improving Processor Performance and Strengthening Correctness Verification

XiangShan[^ref20] is a RISC-V processor project with an open-source development flow from end to end. Hyra 2.0 has worked on two fronts—!!#0080e6 performance optimization and correctness verification!!—to improve this chip design tool.

Hyra 2.0 fixed multiple issues exposed by the SPEC CPU2006[^ref21] benchmarks. Together with other tuning, these changes improved the geometric mean of XiangShan's scores per GHz by !!#0080e6 **5.79%**!!, with core clock frequency unchanged and a 0.3% increase in area. Based on the historical pace of development recorded on the official performance dashboard[^ref22], we estimate that this gain is roughly equivalent to 2–3 months of iteration by the official team.

New fuzz tests designed by Hyra 2.0 uncovered 7 bugs. Together with 3 additional, independently discovered bugs, this brings the !!#0080e6 **total to 10**!!, none of which were listed in the official issue tracker. It also used TLA+[^ref23] for formal verification and found a !!#0080e6 counterexample to multicore cache coherence!!. The corresponding fix has been contributed to OpenLLC[^ref24], the open-source last-level cache.

![07-hyqec-xiangshan.png#S#R #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/210b8ba1/2026110122510083_8c6aa28d5a71d07cc8d1e816af49f5c6.png

*!12 Figure 7: Hyra 2.0's tool improvements for quantum error correction and processor development. Left: HyQEC constructs quantum low-density parity-check codes and certifies exact code distances when the upper and lower bounds agree. Right: performance tuning and correctness verification for the XiangShan processor, with findings used to improve the design.!*

### Next-Generation Hy Models: Inside Large-Model Development

Within Hunyuan, Hyra 2.0 is also helping improve the next generation of Hy models. For example:

- **!!#0080e6 Pretraining!!:** Optimizing training infrastructure and helping experimentally validate new training techniques, shortening the time from a proposed approach to experimental results.
- **!!#0080e6 Post-training!!:** Building automated data synthesis pipelines so that Hyra can help generate and process high-quality training data;
- **!!#0080e6 Inference!!:** Optimizing the inference container images and systems in actual use to reduce deployment costs and the overhead of training, evaluation, and large-scale experiments.

We hope that by improving development tools, Hyra can help train better Hy models, then use stronger models and better tools to carry out the next round of tool development and model iteration.


## Returning to the Three Questions

**How will research change?** We believe AI's contribution will expand from solving specific problems to !!#0080e6 improving our ability to research an entire class of problems!!. When assessing a research effort, we should look not only at the answers it produces but also at what it leaves for future research: a proof workflow, a scientific model, or a reliable verification method. The more general a tool, the more research it can support.

**How can we make AI-driven research more economical and sustainable?** Developing tools may itself be expensive, but the investment can be shared across many subsequent tasks. Faster models reduce the cost of each call, better workflows reduce repeated exploration, and experience distilled into skills helps later tasks avoid pitfalls already encountered. !!#0080e6 The value of a single improvement can keep accumulating through repeated use!!.

**What about problems we cannot solve yet?** First, identify the constraint: insufficient model capability, inefficient search, or slow verification and experimental feedback? These specific limitations can become targets for the next round of tool development. The original problem may not be solved immediately, but wherever possible, the exploration should !!#0080e6 leave behind reusable methods and tools!!, giving the next attempt a better starting point.

We hope !!#0080e6 **today's research results can become tomorrow's research tools**!!, helping advance the frontiers of science faster.


[^ref1]: Tencent Hunyuan, **Hyra 1.0**, an introduction to an automated research framework for general scientific research problems: https://hy.tencent.com/research/hyra

[^ref2]: Haowei Lin and Shanda Li, **“Settling the Optimal Exponent Relating Sumsets and Difference Sets”**, a paper on the optimal exponent relating sumsets and difference sets: https://arxiv.org/abs/2607.27199

[^ref3]: OpenAI, **“Ten advances in mathematics and theoretical computer science”**, research progress by models on open problems in mathematics and theoretical computer science: https://openai.com/index/ten-advances-in-mathematics/

[^ref4]: OpenAI, **“On the Navier–Stokes Millennium Prize Problem”**, a research article on the Navier–Stokes Millennium Prize Problem: https://openai.com/index/navier-stokes-solution/

[^ref5]: OpenAI, **openai/math**, a public repository of mathematical research manuscripts and related materials: https://github.com/openai/math

[^ref6]: John Jumper et al., **“Highly accurate protein structure prediction with AlphaFold”**, the AlphaFold paper published in Nature (2021): https://www.nature.com/articles/s41586-021-03819-2

[^ref7]: Google DeepMind, **“AlphaEarth Foundations helps map our planet in unprecedented detail”**, the official introduction to AlphaEarth Foundations: https://deepmind.google/blog/alphaearth-foundations-helps-map-our-planet-in-unprecedented-detail/

[^ref8]: Trieu H. Trinh et al., **“Solving olympiad geometry without human demonstrations”**, the AlphaGeometry paper published in Nature (2024): https://www.nature.com/articles/s41586-023-06747-5

[^ref9]: Google DeepMind, **“AlphaEvolve: A Gemini-powered Coding Agent for Designing Advanced Algorithms”**, the official technical blog post: https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/

[^ref10]: Mike A. Merrill et al., **“Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces”**, a benchmark for evaluating agents on complex, real-world tasks in terminal environments: https://arxiv.org/abs/2601.11868; benchmark homepage: https://www.tbench.ai/

[^ref11]: Tencent Hunyuan, **Hy4 preview**, the model release blog post cited in the main text: https://hunyuan.tencent.com/research/hy4-preview

[^ref12]: Anthropic, **“How Claude is uplifting biomolecular modeling”**, an official research article on Claude's role in accelerating biomolecular models: https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling

[^ref13]: Justas Dauparas et al., **“Robust deep learning–based protein sequence design using ProteinMPNN”**, the ProteinMPNN paper published in Science (2022): https://www.science.org/doi/10.1126/science.add2187

[^ref14]: Zeming Lin et al., **“Evolutionary-scale prediction of atomic-level protein structure with a language model”**, the paper introducing ESM-2, published in Science (2023): https://www.science.org/doi/10.1126/science.ade2574

[^ref15]: Profluent, **“E1: Retrieval-Augmented Protein Encoder Models”**, a research paper on the E1 protein encoder models: https://www.biorxiv.org/content/10.1101/2025.11.12.688125v1; official introduction including E1-600M: https://www.profluent.bio/showcase/e1

[^ref16]: EvolutionaryScale, **“ESM Cambrian: Revealing the mysteries of proteins with unsupervised learning”**, the official model introduction including ESM C 600M: https://www.evolutionaryscale.ai/blog/esm-cambrian

[^ref17]: C. M. Petty, **“Equilateral Sets in Minkowski Spaces”**, the original research on equilateral sets in Minkowski spaces, published in Proceedings of the American Mathematical Society, 29(2): 369–374 (1971): https://doi.org/10.1090/S0002-9939-1971-0275294-8

[^ref18]: Unitary Foundation, **QEC Challenge / qLDPC Challenge**, the official quantum error-correcting code challenge, leaderboard, and code-distance verification project: https://github.com/unitaryfoundation/qldpc-challenge

[^ref19]: Kehlani Fay et al., **“House of Dextra: Cross-embodied Co-design for Dexterous Hands”**, research on the co-design of dexterous hand structures and control policies, published at ICLR 2026: https://arxiv.org/abs/2512.03743

[^ref20]: OpenXiangShan, **XiangShan**, an open-source high-performance RISC-V processor project: https://github.com/OpenXiangShan/XiangShan

[^ref21]: Standard Performance Evaluation Corporation (SPEC), **SPEC CPU2006**, official documentation for the benchmark suite evaluating processor, memory subsystem, and compiler performance: https://www.spec.org/cpu2006/

[^ref22]: OpenXiangShan, **XiangShan Dashboard**, the official performance dashboard for the XiangShan project: https://dashboard.xiangshan.cc/

[^ref23]: Leslie Lamport, **TLA+**, a formal specification language for describing and verifying concurrent and distributed systems; the author's homepage and tool resources: https://lamport.azurewebsites.net/tla/tla.html

[^ref24]: OpenXiangShan, **OpenLLC**, an open-source last-level cache project: https://github.com/OpenXiangShan/OpenLLC
