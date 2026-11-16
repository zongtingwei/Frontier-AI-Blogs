# EdgeBench: Unveiling Scaling Laws of Learning from Real-World Environments

Source: https://edge-bench.org/paper.pdf

## Page 1

EdgeBench: Unveiling Scaling Laws of Learning from
                          Real-World Environments

                                                                      ByteDance Seed


                    Overall Performance over 134 Real-World Tasks                        Log-Sigmoid Function Precisely Fits
                    During 12-Hour Environment Learning                                  the Environment Learning Curve
              60                                                                    60                                    Smax
                                                                                              model               R²             β       tmid
                                                                                              Claude Opus 4.8     0.998   0.55   0.93    0.8h
                                                                                              GPT 5.5             0.999   0.60   0.53    0.9h
                                                                                              GPT 5.4             0.997   0.52   0.49    1.2h
                                                                                              GLM 5.1             0.998   0.63   0.44    4.8h
              50                                                                    50        DeepSeek V4 Pro     0.998   0.34   0.93    0.9h




Performance
              40                                                                    40


              30                                                                    30

                                                            Claude Opus 4.8
              20                                            GPT 5.5                 20                                                                      Smax
                                                            GPT 5.4                                                                             S(t) =
                                                            GLM 5.1                                                                                      1 + (tmid/t)β
                                                            DeepSeek V4 Pro
              10                                                                    10
                   1h   2h      4h         6h        8h         10h       12h            1h                      2h                     4h          6h       8h          12h
                                     elapsed time (hours)                                                       elapsed time (hours, log scale)

Figure 1 Overall performance follows a precise log-sigmoid relationship with environment interaction time
when averaged over all 134 tasks (mean R2 = 0.998).



                                                                        Abstract
                    Pretraining scaling laws reveal that model capability improves predictably with data and compute.
                    But learning from real world environments after deployment remains far less understood. Analyz-
                    ing roughly 38,000 hours of agent interaction with the environment across 134 real world tasks, we
                    nd, to the best of our knowledge, the rst evidence that overall performance during environment
                    learning follows a log-sigmoid scaling law with remarkably high precision, reaching R2 = 0.998.
                    Across model generations, we also nd that agent learning speed roughly doubles every three
                    months. This discovery stems from EdgeBench, a suite of 134 real world tasks with ultra-long
                    horizons, spanning scientic discovery, software engineering, combinatorial optimization, profes-
                    sional knowledge work, formal mathematics, and interactive games. Each task sustains at least
                    12 hours of continuous agent operation under rich, multilevel feedback, and is built through sub-
                    stantial expert eort. We publicly release 51 tasks and our full evaluation framework to accelerate
                    the study of how agents learn from real world experience.

                    Date: July 2, 2026
                    Correspondence: Shu Zhong at zhongshu@bytedance.com
                    Project Page: https://edge-bench.org




                                                                                1

## Page 2

EdgeBench:             134 real-world, day-long tasks across 6 capability families
Agent runtime ≥12 h per task · recorded human expert effort mean 57.2 h · every task provides rich, real-world feedback for continuously learning from environment
                     Scientific & ML                                   Systems & SE                                Optimization                   Knowledge                Formal           Games
                                                                           share of 134 tasks across 6 capability families

    Scientific         Problems & ML 39 tasks 29%
    Inverse problems, forecasting & ML on real instrument/field data
                                                                                                      Systems         & Software Engineering 36 tasks 27%
                                                                                                      Large-scale changes to real production codebases

                                                                                      ···                                                                                                    ···
    Gravitational-     3-D gravity   Groundwater     Solar power     Battery        +34 more           RISC-V CPU             Matching-     Regex engine   PocketBase          TLS 1.3      +31 more
        wave            inversion       plume        forecasting      health                              design               engine          repair      development     implementation
      detection                       modeling                     forecasting                                               optimization

    Combinatorial             Optimization 19 tasks 14%
    Open-ended optimization, judged on quality
                                                                                                      Professional             Knowledge Work 19 tasks 14%
                                                                                                      White-collar deliverables graded by client-style rubrics

                                                                                      ···                                                                                                    ···
       Vehicle         SAT / SMT      Molecular       Job-shop     2-D irregular    +14 more             CTA risk            Cross-border    Claim-ring        AIGC         Brand annual    +14 more
       routing          solving         self-        scheduling      nesting                            budgeting             compliance     fraud audit   storyboarding      planning
                                      assembly

    Formal      Math & Theorem Proving 13 tasks 10%
    Machine-checked proving in Lean 4 & Coq
                                                                                                      Interactive         Games & Simulators 8 tasks 6%
                                                                                                      Sequential decision-making in OOD worlds

                                                                                       ···                                                                                                    ···
       Fermat            Sphere      Combinatorial      Erdős–          Prime        +8 more             NetHack               Dungeon        Transport        Text           Wesnoth       +3 more
      (regular          eversion        games          Graham          Number                                                   Crawl        tycoon sim     adventures
        case)                                          problem         Theorem


Figure 2 EdgeBench task taxonomy. 134 real world tasks across six capability families, with feedback channels
designed to support within-run improvement. Recorded human expert eort estimates: mean 57.2 h.


1        Introduction
Scaling laws for pretraining [32, 36] revealed that model capability improves predictably with data and
compute, an insight that guided much of the progress in the years that followed [2, 3, 22, 24, 25, 49, 53
55, 57, 58]. Now, as large language models enter the agent era, they are being deployed into a growing
range of real world environments where they can try to learn from interaction, yet whether learning from
such environments obeys a clean scaling law remains unknown. Analyzing roughly 38,000 hours of agent
environment interaction across 134 diverse real world tasks, we nd, to the best of our knowledge, the
rst evidence that when agents learn from real world environments, overall performance follows a log-
sigmoid scaling law as a function of environment interaction time, achieving remarkably high precision with
R2 = 0.998.
Why study agents' ability to learn from their environments? Real world use of AI depends on more than what
a model learned during training. Some needed knowledge never appears in training data, such as private
records and internal tools. Even when raw data exists, it omits the human process behind it: the trial-and-
error, the interpretation of evidence, and the adaptation to feedback through which experts actually reach
results. The real world also never stands still: human knowledge keeps advancing, and new tools, discoveries,
and problems continually emerge that no xed training corpus can anticipate. Therefore, an agent's ability
to learn from its environment and improve task performance is central to deploying AI systems at scale in
the real world.
Studying this ability requires task environments that resemble real use, provide informative feedback for
learning, and allow agents enough time to learn through interaction. However, existing benchmarks often
lack such feedback or limit agents to only minutes or a few hours, making them not well suited to this


                                                                                                 2

## Page 3

goal [10, 15, 35, 46, 69, 81]. To address this gap, we created EdgeBench. Our benchmark contains 134
realistic and diverse tasks spanning six capability families, from scientic research and software engineering
to formal mathematics and interactive games, as shown in Figure 2. Each task runs in an executable
workspace that combines fast local exploration with slower judge feedback on submitted artifacts, mirroring
real-world workows. Agents can work for at least 12 hours on each task (by contrast, Agents' Last Exam [69]
averages roughly one hour per task), while we record their submissions and track how performance changes
throughout the run. These tasks are substantial even for human experts: recorded expert eort averages
57.2 hours per task and reaches up to 320 hours. This makes EdgeBench a natural testbed for studying how
agents learn from their environments over long horizons.
Using EdgeBench, we evaluate frontier agents over roughly 38,000 hours of environment interaction. Our
study makes four main observations:
       Environment learning exhibits a precise log-sigmoid scaling law. Averaged performance follows the
        same functional form across the full benchmark, across task families, under longer interaction horizons
        up to 72 hours, and when forecasting later performance from early trajectories.
       A theoretical derivation of the log-sigmoid law. We propose a theory that models environment learning
        as a frontier expansion process on latent task graphs, which explains why benchmark-averaged progress
        takes the observed log-sigmoid form.
       Agent learning speed doubles roughly every three months. Studying frontier models released since
        September 2025, we nd a rapid scaling trend in how quickly frontier agents learn from their environ-
        ments.
       Learning dynamics strongly shape long-horizon performance. Long-horizon performance depends on
        how agents use accumulated experience, not only on how many attempts they make. Continuous expe-
        rience outperforms independent restarts, longer context improves retention, and detailed case studies
        show that feedback can turn many failed probes into a few durable gains.

2     EdgeBench
2.1     Design Goals
EdgeBench aims to measure whether an autonomous agent can learn from experience in an unfamiliar real
world environment. This requires two properties from a benchmark that existing evaluations lack:
       Ultra-long-horizon, diverse tasks. Learning behaviors such as exploration, strategy revision, and expe-
        rience accumulation need time and complexity to emerge. Short tasks are usually solved from memory
        rather than learning, so measuring learning calls for long-horizon tasks. Because learning is a general
        capability, these tasks must also span diverse domains.
       Realistic, multi-level feedback. In practice, human experts learn from rich feedback: test failures,
        experimental results, unexpected phenomena, authoritative judgments, and more. A benchmark that
        cannot oer such rich feedback cannot measure learning, and leaves the agent guessing what the eval-
        uation actually rewards. We need feedback that approximates the real world, so we can measure true,
        general-purpose learning.
The rst requirement motivates our task taxonomy (2.2): 134 tasks across six capability families, each
designed as a day-scale challenge that supports frontier models running for at least 12 hours. The second
motivates our evaluation protocol (2.3): each task individually simulates its own slice of the real world, pro-
viding isolated work and judge environments, local agent-driven feedback, submission-gated judge feedback,
and host-side trajectory measurement.

2.2     Task Taxonomy
We searched for real world tasks that satisfy two criteria: a performance ceiling high enough that no current
agent can saturate it, and a workow that supports continuous learning rather than one-shot completion.



                                                        3

## Page 4

This search, conducted in collaboration with domain experts across elds, identied six capability families
and yielded 134 curated tasks (Figure 2):
       Scientific Problems & ML (39 tasks). Each task uses real world research data and experimental settings
        sourced from working scientists. Domain expertise is essential: agents must formulate hypotheses,
        choose models, validate against noisy observations, and rene iteratively. Many problems are open-
        ended, with no known optimal solution.
       Systems & Software Engineering (36 tasks). Agents work on production-grade codebases where a single
        task may require thousands of lines of change, with over 100,000 lines in the largest cases. Because the
        code spans interdependent modules, an agent must reason about cross-module coupling while meeting
        both correctness and performance targets.
       Combinatorial Optimization (19 tasks). These are open-ended, predominantly NP-hard problems where
        exact methods are intractable and progress depends on designing, tuning, and iterating on heuristic
        search strategies. Even strong solvers have room to improve with additional time and feedback.
       Professional Knowledge Work (19 tasks). These tasks reproduce real white-collar deliverables across
        nance, education, healthcare, and legal domains, matching work that would take a human professional
        with three or more years of experience roughly three full days to complete. Many tasks feature carefully
        designed rubrics and multi-round delivery feedback that approximate real client review cycles, so agents
        can learn from structured critique and revise iteratively.
       Formal Math & Theorem Proving (13 tasks). These tasks sit at the frontier of mathematical diculty
        and require building large-scale machine-checked proofs in Lean, coupling deep mathematical insight
        with substantial formal-verication engineering. Most are newly created for EdgeBench and designed
        to support iterative progress: agents receive structured intermediate guidance and can extend partial
        proofs incrementally.
       Interactive Games & Simulators (8 tasks). These are real games designed for human players, where
        procient humans typically invest tens of hours to master the mechanics. The state spaces are enormous
        and each run is procedurally distinct, so agents face strong out-of-distribution pressure. Agents must
        develop and rene strategies through high-frequency interaction across many episodes.
Tasks whose primary diculty lies in visual understanding, especially GUI operation, are excluded. When
success depends on the vision backbone rather than iterative reasoning, learning ability and perceptual
capability are hard to separate.

2.3     Feedback Loop and Evaluation Protocol
Real world engineering and research workows rarely provide a single nal answer check. Instead, practi-
tioners iterate through two complementary feedback loops: a fast local loop for exploration, debugging,
and renement, and a slower external loop that provides authoritative calibration through deployment, peer
review, benchmark evaluation, or stakeholder feedback. The local loop enables rapid progress, while the
external loop guards against overtting to visible checks and exposes failures that are not captured by the
developer's own tests.
EdgeBench adopts this dual-loop structure to measure learning rather than endpoint success (Figure 3). The
inner loop is local and agent-driven: agents can inspect a writable workspace, run tests or simulators, observe
errors, and revise their artifacts. The outer loop is judge-mediated: submitted artifacts are evaluated against
hidden cases or private grading criteria, returning calibrated scores, verdicts, or diagnostics. Across task
families, this pattern is instantiated through dierent mechanisms: tests and prolers for software tasks,
development splits and validators for scientic tasks, local testers and hidden seeds for optimization tasks,
proof-checker states for theorem proving, episode scores for games, and rubrics for professional knowledge
work.
The protocol is implemented with an isolated workjudge evaluation harness. During a run, the agent works
inside a work container holding the task materials and local validation tools, but no hidden evaluation assets.



                                                        4

## Page 5

OUTER LOOP · PER SUBMISSION
                                           INNER LOOP · CONTINUOUS


                     Local Environment                                                                                                                              Judger
                  Unlimited      Fast     Manipulable            run / query
                                                                                                ⚙                            submit                       Gated     Authoritative

                 Compilers · linters · simulators                                           Agent                                                        Hidden test scores
                 Docs · logs · train/val splits                                                                                                          Rubric evaluations
                                                              results / errors            ≥12 h budget                 score / feedback
                 ↻ iterate many times                                                                                                                    Unseen-seed results


                                               ← fast, self-driven, many rounds →
                                                                                                                                                           ← slow, authoritative →



      FFmpeg swscale reimplementation                  Groundwater plume modeling                        Actuarial pricing                                  Transport Tycoon Sim
      Systems & SE                                     Science & ML                                      Knowledge                                          Games
      Local: Rust compiler, verifier, FFmpeg           Local: baseline solver, public well data, self-   Local: training data, tariff docs, validation      Local: game engine, local seed runs, API
      source                                           split val                                         splits                                             docs
      Judger: hidden workloads, PSNR gate,             Judger: hidden concentrations, plume              Judger: hidden test data, expert labels,           Judger: hidden seeds, 20-year avg
      speedup score                                    metrics, monitoring utility                       rubric grader                                      company value




Figure 3 The informative feedback loop in EdgeBench. The inner loop (blue) lets agents iterate freely with local
feedback; the outer loop (orange) gates authoritative judge feedback behind submissions. Bottom: representative
tasks showing how both feedback channels are instantiated across capability families.


The agent can actively submit its current artifacts to a separate judge container, which runs the hidden
evaluation and returns the feedback specied by the task. A host-side judge server mediates this outer
loop, including submission queues, cooldowns, authentication, and support for asynchronous grading on long-
running evaluations, allowing agents to continue working while submitted jobs are being judged. Appendix C
gives examples of task-design failure modes that motivated this isolation and submission-mediated design.
For trajectory measurement, the evaluation harness also performs host-side auto-evaluation at xed intervals.
These snapshots are scored through the hidden judge and recorded for analysis, but the results are not shown
to the agent. This lets EdgeBench measure improvement even between explicit submissions, while preserving
the distinction between agent-visible feedback and evaluator-only measurement.

3     Scaling Laws of Learning from Real World Environments
Pretraining scaling laws classically model language-model loss as a power-law function of training scale,
including the amount of pretraining data [32, 36]. By contrast, benchmark performance is a task-level
readout of model capability, shaped by the diculty thresholds induced by tasks, examples, and scoring
criteria. Prior work has found that it is well described under pretraining scale-up by a log-sigmoid curve
[7, 22, 59, 64].
Beyond learning from human-collected training data, modern agents such as GPT-5.5 and Claude Opus
4.8 can continue to learn from their environments after deployment. On a task, they can acquire new
information through interaction and improve their performance over time. Yet it remains unclear whether
this form of learning obeys any similarly simple scaling law. EdgeBench provides 134 diverse real world tasks
with executable environments, informative feedback, and at least 12-hour interaction windows, allowing us
to study how agents improve through interaction with their environments. Analyzing ve frontier agents
over roughly 38,000 hours of environment interaction across 134 diverse real world tasks, we nd that a
log-sigmoid curve fits environment learning performance precisely. Thus, learning from the environment
and learning from pretraining data induce the same mathematical scaling form.

3.1     From Task Trajectories to Predictable Scaling Curves
Experimental setting. We evaluate 134 EdgeBench tasks with ve frontier models: Claude Opus 4.8 [3], GPT-
5.5 [58], GPT-5.4 [57], GLM-5.1 [26, 84], and DeepSeek-V4-Pro (preview) [17]. For each taskmodel pair, we
run three independent 12-hour trials and record the full submission trajectory. GPT models are run with
Codex using a 256k compact window, while GLM-5.1 and DeepSeek-V4-Pro are run with Claude Code using



                                                                                                     5

## Page 6

capecod_plume_reconstruction                                              battery_soh_rul_anomaly                                                  borden_source_inversion
              40                                                                        50                                                                       80

                                                                                        40
              30                                                                                                                                                 60




Performance                                                               Performance                                                              Performance
                                                                                        30
              20                                                                                                                                                 40
                                                                                        20
                                                       Claude Opus 4.8                                                          GPT 5.5                                                                   Claude Opus 4.8
              10                                       GPT 5.5                                                                  Claude Opus 4.8                  20                                       GPT 5.5
                                                       GPT 5.4                          10                                      GLM 5.1                                                                   DeepSeek V4 Pro
                                                       GLM 5.1                                                                  GPT 5.4                                                                   GLM 5.1
                                                       DeepSeek V4 Pro                                                          DeepSeek V4 Pro                                                           GPT 5.4
               0                                                                         0                                                                        0
                   0     2       4        6       8       10         12                      0     2      4        6       8       10         12                      0     2       4       6        8       10         12
                                elapsed time (hours)                                                     elapsed time (hours)                                                      elapsed time (hours)
                   quic_transport_stack                                                      ffmpeg_swscale_reimplementation                                          git_rewrite_in_zig
              80                                                                        40                                                                       30


              60                                                                        30




Performance                                                               Performance                                                              Performance
                                                                                                                                                                 20

              40                                                                        20

                                                       GPT 5.5                                                                  Claude Opus 4.8                  10                                       Claude Opus 4.8
              20                                       GLM 5.1                          10                                      GPT 5.5                                                                   GLM 5.1
                                                       GPT 5.4                                                                  GPT 5.4                                                                   DeepSeek V4 Pro
                                                       Claude Opus 4.8                                                          DeepSeek V4 Pro                                                           GPT 5.5
                                                       DeepSeek V4 Pro                                                          GLM 5.1                                                                   GPT 5.4
               0                                                                         0                                                                        0
                   0     2       4        6       8       10         12                      0     2      4        6       8       10         12                      0     2       4       6        8       10         12
                                elapsed time (hours)                                                     elapsed time (hours)                                                      elapsed time (hours)
                   symbolic_integration_engine                                               order_addition_permutation_optimization                                  sat_solver
              80                                                                        50                                                                       30

                                                                                        40
              60




Performance                                                               Performance                                                              Performance
                                                                                                                                                                 20
                                                                                        30
              40
                                                                                        20
                                                       Claude Opus 4.8                                                          GLM 5.1                          10                                       Claude Opus 4.8
              20                                       GPT 5.5                                                                  DeepSeek V4 Pro                                                           GLM 5.1
                                                       GLM 5.1                          10                                      Claude Opus 4.8                                                           GPT 5.4
                                                       GPT 5.4                                                                  GPT 5.4                                                                   DeepSeek V4 Pro
                                                       DeepSeek V4 Pro                                                          GPT 5.5                                                                   GPT 5.5
               0                                                                         0                                                                        0
                   0     2       4        6       8       10         12                      0     2      4        6       8       10         12                      0     2       4       6        8       10         12
                                elapsed time (hours)                                                     elapsed time (hours)                                                      elapsed time (hours)
                   portfolio_risk_calibration                                                equity_objection_report                                                  cross_border_investment_ppt
              40                                                                        30                                                                       60


              30




Performance                                                               Performance                                                              Performance
                                                                                        20                                                                       40

              20

                                                       Claude Opus 4.8                  10                                      GPT 5.5                          20                                       GLM 5.1
              10                                       DeepSeek V4 Pro                                                          DeepSeek V4 Pro                                                           GPT 5.4
                                                       GPT 5.5                                                                  GPT 5.4                                                                   Claude Opus 4.8
                                                       GLM 5.1                                                                  Claude Opus 4.8                                                           DeepSeek V4 Pro
                                                       GPT 5.4                                                                  GLM 5.1                                                                   GPT 5.5
               0                                                                         0                                                                        0
                   0     2       4        6       8       10         12                      0     2      4        6       8       10         12                      0     2       4       6        8       10         12
                                elapsed time (hours)                                                     elapsed time (hours)                                                      elapsed time (hours)
                   combinatorial_games_formalization                                         lean_analysis_proofs                                                     ordinal_notation_well_foundedness
              60                                                                        50                                                                       30

                                                                                        40




Performance                                                               Performance                                                              Performance
              40                                                                                                                                                 20
                                                                                        30

                                                                                        20
              20                                       GPT 5.5                                                                  GPT 5.5                          10                                       Claude Opus 4.8
                                                       Claude Opus 4.8                                                          Claude Opus 4.8                                                           GPT 5.4
                                                       GPT 5.4                          10                                      GPT 5.4                                                                   GPT 5.5
                                                       GLM 5.1                                                                  DeepSeek V4 Pro                                                           DeepSeek V4 Pro
                                                       DeepSeek V4 Pro                                                          GLM 5.1                                                                   GLM 5.1
               0                                                                         0                                                                        0
                   0     2       4        6       8       10         12                      0     2      4        6       8       10         12                      0     2       4       6        8       10         12
                                elapsed time (hours)                                                     elapsed time (hours)                                                      elapsed time (hours)
                   openttd_transport_ai                                                      dcss_dungeon_ai                                                          anchorhead_text_adventure
              80                                                                        20                                                                       50

                                                                                                                                                                 40
              60                                                                        15




Performance                                                               Performance                                                              Performance
                                                                                                                                                                 30
              40                                                                        10
                                                                                                                                                                 20
                                                       Claude Opus 4.8                                                          GPT 5.5                                                                   GPT 5.5
              20                                       DeepSeek V4 Pro                   5                                      Claude Opus 4.8                                                           Claude Opus 4.8
                                                       GPT 5.5                                                                  GPT 5.4                          10                                       DeepSeek V4 Pro
                                                       GPT 5.4                                                                  GLM 5.1                                                                   GLM 5.1
                                                       GLM 5.1                                                                  DeepSeek V4 Pro                                                           GPT 5.4
               0                                                                         0                                                                        0
                   0     2       4        6       8       10         12                      0     2      4        6       8       10         12                      0     2       4       6        8       10         12
                                elapsed time (hours)                                                     elapsed time (hours)                                                      elapsed time (hours)


Figure 4 Learning curves over 12 hours for 18 representative tasks across six capability families. The remaining task
curves are provided in Figures 1535.


                                                                                                               6

## Page 7

Log-Sigmoid Fit over 6 Task Families
                    Science / ML (39 tasks)                                                       Systems SE (36 tasks)                                                            Knowledge Work (19 tasks)
              55                                                tmid
                                                                                             75                                                tmid
                                                                                                                                                                             55                                                tmid
                        model             R²      Smax   β                                             model             R²      Smax   β                                              model             R²      Smax   β
                        Claude Opus 4.8   0.994   0.59   0.65   1.5h                                   Claude Opus 4.8   0.990   0.67   1.35   0.5h                                    Claude Opus 4.8   0.996   0.48   1.40   0.9h
              50        GPT 5.5           0.995   0.71   0.35   3.1h                         70        GPT 5.5           0.997   0.70   0.80   0.5h
                                                                                                                                                                             50        GPT 5.5           0.995   0.54   0.55   0.4h
                        GLM 5.1           0.987   0.41   0.80   1.8h                                   GPT 5.4           0.982   0.68   0.50   0.8h                                    GLM 5.1           0.996   0.51   0.85   1.3h
                        GPT 5.4           0.989   0.34   0.95   0.4h                                   GLM 5.1           0.987   0.91   0.30   4.6h                                    GPT 5.4           0.997   0.41   1.10   0.7h
                        DeepSeek V4 Pro   0.993   0.38   0.65   1.7h                                   DeepSeek V4 Pro   0.995   0.45   1.25   0.6h                                    DeepSeek V4 Pro   0.993   0.40   1.10   1.0h

                                                                                             60
              40                                                                                                                                                             40




Performance
                                                                                             50

              30                                                                                                                                                             30
                                                                                             40


              20                                                                                                                                                             20
                                                                                             30



              10                                                                             20                                                                              10
                   1h                        2h                         4h   6h   8h   12h        1h                        2h                          4h   6h   8h   12h        1h                        2h                          4h   6h   8h   12h
                                              elapsed time (hours, log scale)                                                elapsed time (hours, log scale)                                                 elapsed time (hours, log scale)

                    Optimization (19 tasks)                                                       Formal Math (13 tasks)                                                           Games (8 tasks)
              45                                                tmid
                                                                                             65                                                tmid
                                                                                                                                                                             45                                                tmid
                        model             R²      Smax   β                                             model             R²      Smax   β                                              model             R²      Smax   β
                        Claude Opus 4.8   0.993   0.68   0.35   6.6h                                   Claude Opus 4.8   0.995   0.59   1.35   2.1h                                    Claude Opus 4.8   0.989   0.40   1.05   0.7h
                        GPT 5.5           0.998   0.39   0.40   0.5h
                                                                                             60        GPT 5.5           0.997   0.95   0.65   10.0h                                   GPT 5.5           0.991   0.85   0.45   17.3h
                        GPT 5.4           0.995   0.39   0.35   0.8h                                   GPT 5.4           0.992   0.97   0.85   17.3h                         40        GLM 5.1           0.991   0.47   0.55   3.4h
                        GLM 5.1           0.989   0.66   0.35   42.1h                                  GLM 5.1           0.972   1.00   0.55   119.6h                                  GPT 5.4           0.977   0.85   0.25   240.0h
                        DeepSeek V4 Pro   0.992   0.25   0.75   1.3h                                   DeepSeek V4 Pro   0.987   0.15   1.60   2.2h                                    DeepSeek V4 Pro   0.978   0.19   1.00   2.0h
              35                                                                             50

                                                                                                                                                                             30




Performance
                                                                                             40

              25
                                                                                             30                                                                              20


                                                                                             20
              15
                                                                                                                                                                             10
                                                                                             10


              5                                                                               0                                                                               0
                   1h                        2h                         4h   6h   8h   12h        1h                        2h                          4h   6h   8h   12h        1h                        2h                          4h   6h   8h   12h
                                              elapsed time (hours, log scale)                                                elapsed time (hours, log scale)                                                 elapsed time (hours, log scale)



Figure 5 Task-family-level log-sigmoid ts across the six EdgeBench task families. Despite large dierences in task
type and scoring function, the same log-time sigmoidal form ts the average trajectory in each task family well.1


200k compact windows. Claude Opus 4.8 is primarily run with a 1M Claude Code compact window; we
additionally include a 200k versus 1M Opus ablation in Section 5.3.
Per-task trajectory diversity. Figure 4 shows per-task learning curves for 18 representative tasks, illustrating
how dierent models improve on the same task over time. The full set of per-task curves is provided in
Appendix G.5 for all 134 tasks. The tasks span diverse domains and exhibit heterogeneous learning dynamics,
with trajectories ranging from smooth incremental gains to long plateaus, abrupt breakthroughs, and irregular
regressions.
Aggregate curves reveal a common structure. Although these individual curves are heterogeneous across both
tasks and models, their cross-task averages are unexpectedly smooth and share a common structure. Mo-
tivated by prior log-sigmoid ts of benchmark performance under pretraining scale-up, we t the averaged
environment learning curves with the following three-parameter log-sigmoid model:
                                                                                                                                       Smax
                                                                                                             S(t) =                               ,                                                                                                    (1)
                                                                                                                                   1 + (tmid /t)β

where t is elapsed interaction time and S(t) is best-so-far performance. The tted parameters serve as em-
pirical descriptors of the aggregate learning curve: Smax is the attainable score ceiling, tmid is the interaction
time at which the curve reaches half of that ceiling, and β controls how sharply progress concentrates in log
time. Thus a smaller tmid means the model reaches the bulk of its attainable score sooner, while a larger
β corresponds to a steeper learning transition. Section 3.2 shows that this simple functional form ts the
empirical learning curves surprisingly well.

3.2                       Log-Sigmoid Curves Fit Environment Learning with Remarkable Precision
We nd that the log-sigmoid t is precise and robust across every setting we tested:
               1 Fit precision improves as the number of tted tasks increases; see Figure 8.
               2 GPT-5.4 service availability dropped in the latter half of the experiment, which may partly explain its forecast deviation;
see Appendix B.




                                                                                                                                           7

## Page 8

Log-Sigmoid Fit for 28-Hour Learning over 80 Tasks                            Log-Sigmoid Fit for 72-Hour Learning over 18 Tasks                                             Forecasting 12h Performance from the First 6.5h
              60                                                                                                                                                                           60                                   Smax   β      tmid
                        model              R²      Smax   β      tmid                                 model     R²      Smax   β      tmid                                                           model
                                                                                                                                                                                                     Claude Opus 4.8
                                                                                                                                                                                                                       fit R²
                                                                                                                                                                                                                       0.997    54.3   0.96   0.8h
                                                                                                                                                                                                                                                     held-out RMSE
                                                                                                                                                                                                                                                     0.36
                        Claude Opus 4.8    0.998   0.52   0.95   1.1h                                 GPT 5.5   0.996   0.69   0.65   4.7h                                                           GPT 5.5           0.998    58.6   0.56   0.8h   0.20
                                                                                                                                                                                                     GPT 5.4           0.998    74.0   0.34   6.8h   0.89
                        GPT 5.5            0.994   0.90   0.25   14.4h                                GLM 5.1   0.993   0.51   0.65   6.9h                                                           GLM 5.1           0.997    52.8   0.52   2.3h   0.54
                        GPT 5.4            0.993   0.49   0.55   2.2h                                                                                                                                DeepSeek V4 Pro   0.997    34.2   0.91   1.0h   0.10
                        GLM 5.1            0.994   0.41   0.80   1.8h
              50                                                                                                                                                                           50




Performance                                                                                                                                                                  Performance
              40                                                                                                                                                                           40




              30                                                                                                                                                                           30




              20                                                                                                                                                                           20
                                                                                                                                                                                                                                                                                    fit window
                                                                                                                                                                                                                                                                                    held-out observations
                                                                                                                                                                                                                                                                                    sigmoid forecast
              10                                                                                                                                                                           10
                   1h                     2h               4h              8h        16h   28h   1h             2h             4h            8h         16h      32h   72h                      1h           2h                          4h                          6h 6.5h   8h    10h                12h
                                                   elapsed time (hours, log scale)                                             elapsed time (hours, log scale)                                                                                            elapsed time (hours)




Figure 6 Long-horizon log-sigmoid ts beyond the main 12-hour benchmark                                                                                                      Figure 7 Forecasting 12-hour perfor-
window. The left panel ts 28-hour trajectories averaged over 80 tasks; the                                                                                                  mance from the rst 6.5 hours. Log-
right panel ts 72-hour trajectories averaged over 18 tasks. All tted curves                                                                                                sigmoid ts on this early window accu-
remain highly precise, with R2 ≥ 0.993.                                                                                                                                      rately predict the held-out remainder
                                                                                                                                                                             for all ve models.2


                     Log-sigmoid curves precisely fit the 134-task average for all five models. As shown in Figure 1, after
                      averaging over all 134 tasks, the tted log-sigmoid curve closely tracks each model's 12-hour learning
                      trajectory. The t is uniformly tight across all ve models, with R2 ≥ 0.997 in every case.
                     The same log-sigmoid form persists across heterogeneous task families. Figure 5 repeats the t
                      separately across the six capability families in EdgeBench. These families require dierent knowledge,
                      exercise dierent capabilities, and produce visibly dierent aggregate learning curves. Yet each family
                      is still well described by the same log-sigmoid form, including smaller families where fewer tasks make
                      the averaged trajectories noisier.
                     The fit remains precise under substantially longer interaction horizons. Figure 6 extends the analysis
                      beyond the main 12-hour window to 28-hour and 72-hour interaction horizons. Due to resource limits,
                      the 28-hour t covers 80 tasks and four models, while the 72-hour t covers 18 tasks and two models.
                      The same log-sigmoid structure remains stable across both longer settings, with every tted curve
                      reaching R2 ≥ 0.993.
                     The log-sigmoid law exhibits predictive power. Figure 7 tests this by tting each 12-hour aggregate
                      curve using only the rst 6.5 hours, then evaluates the forecast on held-out observations from 6.5 to 12
                      hours. The extrapolated curves remain close to the later observed trajectories across all ve models,
                      with R2 ≥ 0.997 and RMSE below 1.0 performance point in every case.
These precise ts raise two questions: is the log-sigmoid genuinely the right curve, or would any S-shape do,
and where does so clean a law come from?
Log-sigmoid ts best among common S-curves. Many saturating growth processes are S-shaped [77]. We
therefore compare the log-sigmoid against other common S-curves, each viewing an S-shaped learning curve
as a cumulative distribution over a time coordinate: log-probit [8], log-Gompertz [27], and a Weibull CDF [74]
on raw time, together with a two-parameter log-linear baseline; for the log-time families the independent
variable is x = ln t. We t every family on the 12h, 28h, and 72h full windows and pool the error. As Table 1
shows, the log-sigmoid family attains the lowest RMSE, while the log-linear baseline is substantially worse.
The empirical signal is thus robustly sigmoidal rather than tied to a single link function, and is not explained
by mere linear improvement in ln t. Appendix E discusses why we nevertheless prefer the log-sigmoid on
mechanistic grounds.
The law emerges from a population of tasks. A single task's trajectory is noisy and idiosyncratic, yet Figure 8
shows that the log-sigmoid t becomes steadily more precise as we average over more tasks: the residual error
falls monotonically as tasks accumulate, from 1 task to all 134. The clean scaling law is therefore an emergent,
population-level regularity, sharp only across many diverse tasks rather than within any one of them.




                                                                                                                                                  8

## Page 9

Family          Functional form                          RMSE                                                             Log-Sigmoid Fit Error vs. Number of Tasks
                                                                                                                  0.9




                                                                            Mean Fit RMSE (1h-12h, 0-100 Score)
                           Smax
Log-Sigmoid     S(t) =                                       0.390
                       1 + (tmid /t)β
                                        
                                ln t − µ                                                                          0.7
Log-Probit      S(t) = Smax Φ                                 0.398
                                    σ
Log-Gompertz S(t) = Smax exp[− exp{−c(ln t − x0 )}]           0.402
                                                                                                                  0.5
                                           
Weibull CDF S(t) = Smax 1 − exp{−(t/λ)β }                     0.404

Log-Linear      S(t) = a + b ln t                             0.717                                               0.3

                                                                                                                        0 5   20    40        60         80       100   120   134

Table 1 Full-window t error for three-parameter S-curve families                                                                        tasks used for fitting

and a two-parameter log-linear baseline. RMSE is measured in
performance points on the 0100 score scale; lower is better.              Figure 8 Log-sigmoid t error decreases as
                                                                           more tasks are averaged.


3.3   A Theory of the Log-Sigmoid Law
The empirical ts show a robust log-sigmoid shape, but do not by themselves explain why this form should
appear. We propose a theoretical model: environment learning is a frontier expansion process on the under-
lying task graphs. In this view, each task is modeled by a latent graph of score units, the already-unlocked
units exert inuence on the locked neighbors to unlock them, and progress occurs when the frontier between
unlocked and locked score nodes advances. Appendix D gives the full derivation; here we summarize the
mechanism. Throughout the section, we use

                                                 u = log t − log tmid

as a change of coordinate of the time axis.
Environment learning is a frontier expansion process. For a single task, let us consider the task score is com-
posed of many score
                 P units, representing nodes i on the task graph G with score wi and normalized score
weights µi = wi / i wi . Let ni (u) ∈ {0, 1} indicate whether unit i has been unlocked at time u, the normal-
ized score obtained is                                X
                                              x(u) =     µi ni (u).
                                                          i

On the task graph G, an edge weight Kij ≥ 0 measures how much an unlocked source unit j helps unlock a
target unit i. Thus a locked unit i receives an inuence eld
                                                      X
                                             hi (u) =   Kij nj (u).
                                                         j

If locked units unlock randomly at an expected rate proportional to this eld, then conditioned on the current
state,
                                    d                    X X
                                      E[x(u) | n(u)] = η             µi Kij .                              (2)
                                   du
                                                               i∈L(u) j∈U (u)

The expected score-growth rate is therefore exactly the weighted frontier cut from unlocked units U (u) to
locked units L(u).
Frontier process moves at a speed proportional to x(1 − x). The exact frontier cut still depends on the task
graph structure. The mean-eld approximation is to assume that, at the aggregate level, every macroscopic
unlockedlocked cut has approximately product-measure inuence:
                                      XX
                                             µi Kij ≈ κµ(L)µ(U ).
                                             i∈L j∈U




                                                          9

## Page 10

where µ(A) =       i∈A µi for any set A ⊆ G. This, along with (2), gives
                P

                                               dx
                                                  = βx(1 − x),          β = ηκ.                                          (3)
                                               du
The two factors have direct interpretations: unlocked score mass supplies reusable capability, while locked
score mass measures the remaining opportunity for improvement. Appendix D.2 formalizes this approxi-
mation using a weighted cut-mixing condition, which is weaker than assuming that all edge weights are
individually equal.
The eective time coordinate is logarithmic. The frontier equation is written in an eective task-graph coor-
dinate u. A natural reason for u to be approximately log t is self-similar graph structure3 . If each additive
increase in task diculty exposes a multiplicatively larger amount of relevant graph structure, then search
volume needed to traverse the graph grows exponentially with diculty scale. If the search eort is approxi-
mately constant across time horizon, then the diculty scale reached by time t grows as

                                                           u ∼ log t

Substituting this coordinate into the frontier equation (3) gives
                                                     dx
                                                           = βx(1 − x).                                                  (4)
                                                   d log t

Solving the frontier equation. Separating variables in (4) gives
                                                        x(t)            t
                                                log            = β log      ,
                                                      1 − x(t)         tmid

where tmid is chosen so that x(tmid ) = 1/2. Hence
                                              1                                     Smax
                               x(t) =                  ,     =⇒        S(t) =                  .
                                        1 + (tmid /t)β                          1 + (tmid /t)β

Benchmark average is smoother than individual tasks. The argument above describes the limiting frontier
drift. It does not imply that every nite task should visibly follow a smooth sigmoid. A task with a small
number of score units can have long plateaus and sudden jumps. The empirical scaling law is instead a
statement about the task-aggregate curve. If many independently evaluated tasks each follow approximate
frontier dynamics, then averaging removes nite-task jaggedness. The aggregate becomes a single log-sigmoid
when residual task midpoints and task speeds concentrate:
                                          M                  M
                                      1 X          1 X      1            P     1
                          xM (u) =        xb (u) ≈                      −→          .
                                      M            M   1+e −βb (u−δ b )    1 + e−βu
                                         b=1                 b=1

Appendix D.3 makes this statement precise under assumptions of blockwise cut-mixing, vanishing average
jump noise, midpoint alignment, and speed concentration.
Interpretation of the tted parameters. The tted rate β has a natural interpretation as an eective frontier-
propagation speed in log time. A larger β means that score unlocks over a narrower range of interaction scales,
producing a steeper transition from low to high performance. A smaller β means that progress is spread
over more multiplicative time, producing a more gradual learning curve. The tted ceiling Smax should be
interpreted as the attainable score support over the tted regime, not necessarily as an absolute upper bound
on performance.
Applicability and limitations. The log-sigmoid law is not expected to hold for every environment-learning
process. It can fail when task graphs contain strong bottlenecks, dispersed task midpoints, heterogeneous
  3This resembles scale-free dynamics in physical complex systems, such as self-organized criticality and critical phenomena,
where behavior is not governed by a single characteristic scale [5, 48].


                                                              10

## Page 11

AI Learning Speed Across LLM Releases
                                                                              Task-learning speed doubles approximately every 3 months


                                                                         32




                    Measured by performance gain after 2-hour learning
                                                                         16




       AI Learning Speed
                                                                         8




                                                                         4
                                                                                                                                                                                 Rolling top-2 leaders
                                                                                                                                                                                 Other model
                                                                                                                                                                                 Fit to rolling top-2 leaders
                                                                          2

                                                                                       -10          -11          -12             -0
                                                                                                                                   1
                                                                                                                                                   -0
                                                                                                                                                     2
                                                                                                                                                                -0
                                                                                                                                                                   3
                                                                                                                                                                              -0
                                                                                                                                                                                 4
                                                                                                                                                                                                -0
                                                                                                                                                                                                   5
                                                                                                                                                                                                                 -0
                                                                                                                                                                                                                    6
                                                                                     25           25           25           26                26           26            26                26               26
                                                                                   20           20           20           20                20           20            20                20               20
                                                                                                                            LLM release date

Figure 9 Learning speed across evaluated LLM releases. Learning speed denotes the two-hour performance gain on
the xed 18-task slice. The blue line ts the rolling top-2 leaders by release date and indicates an approximately
three-month doubling trend.


frontier speeds, or non-scale-free graph structures. These failure modes clarify the scope of the theory: the
log-sigmoid is most natural when progress behaves like a suciently mixed frontier expansion process on an
approximately fractal structured graph. In this sense, learning from environments tests whether an agent
can convert diverse feedback into reusable structure that accelerates subsequent discovery. We view this as
central to why environment learning is worth measuring and scaling.

4     Agent Learning Speed Doubles Approximately Every Three Months
Frontier agents can now improve through interaction with task environments. This raises a separate ques-
tion: are newer models learning from their environments faster? We measure this by comparing how much
performance each agent gains over a xed interaction budget across model release dates.

4.1   Experimental Design
Disentangling prior knowledge from environment learning. A high score may reect what the model already
knew rather than what it learned during the run. To reduce this confound, we select an 18-task slice from
EdgeBench where models show similar rst-attempt performance. With comparable starting points, later
gains provide a cleaner measure of environment learning. We measure task-learning speed as the average
performance gain over a xed two-hour budget.

Evaluation protocol. We evaluate frontier open- and closed-source AI systems released from September 2025
through the current evaluation window, when frontier systems became capable of sustained autonomous runs.
Each model is run three times per task. GPT models are run with Codex; all other models are run with
Claude Code. As shown in Figure 10 (left), models start from comparable rst-attempt performance on this
18-task slice, with an average of 6.87 ± 0.97.




                                                                                                                                       11

## Page 12

Initial vs. Best Performance                                                                                                                                    Effective Submission Rate                                    Average Number of Submissions per Task
              35                                                                                                                                                              35%                                                           50
                                  Initial attempt

              30
                                  Best after 2-hour learning
                                                                                                                                                                              30%
                                                                                                                                                                                                                                            40
              25
                                                                                                                                                                              25%



Performance
              20                                                                                                                                                                                                                            30
                                                                                                                                                                              20%
               15

                                                                                                                                                                              15%                                                           20
              10


                5                                                                                                                                                             10%
                                                                                                                                                                                                                                            10

                0
                          de
                            x
                                        de
                                          x
                                                       5.0     Pr
                                                                 o
                                                                         de
                                                                           x           .5            5.1        5.4          ex         4.7        4.6         4.8      5.5          9        -11        -0
                                                                                                                                                                                                           1          3          5                9        -11        -0
                                                                                                                                                                                                                                                                        1          3          5
                          o        Co                                    o           s4                       T-           od        us                               T-           -0       25                      -0         -0               -0       25                      -0         -0
                       -C                     GL
                                                   M
                                                           kV
                                                             4
                                                                      -C        pu          GL
                                                                                                 M
                                                                                                           GP           -C                      us          us
                                                                                                                                                                   GP            25       20           26        26         26                25       20          26         26          26
                   5.1           5-                      ee       5.2        eO                                     5.3           Op         Op          Op                    20                    20        20         20                20                   20         20          20
                 T-            T-                   S           T-                                                T-           de         de          de
                            GP                   ep                        ud                                                u          u           u
              GP                               De            GP        Cla                                    G P
                                                                                                                         Cla        Cla         Cla




Figure 10 Learning outcomes and agent eort on the 18-task slice. Left: normalized initial performance and best
performance after two hours. Middle: fraction of submissions that improve the best-so-far score. Right: average
number of submissions per task. Error bars in the left panel show uncertainty over three replicate runs.

                                                                                                             Overall Score ↑                                                                                              Category Score@12h ↑
                Model
                                                                @2h                     @4h                         @6h                    @8h                    @10h        @12h              Science        Code         Optimize             Knowledge            Math             Games
                Opus 4.8                                       39.0                    45.7                        48.1                    49.8                    50.9       51.3                  48.5        67.4             36.5                 47.0             55.0            39.3

                GPT-5.5                                         36.8                    42.1                        44.5                    46.3                    47.6       48.4                 44.3        65.0                 33.6             45.7             50.0            39.1
                GPT-5.4                                         29.7                    34.0                        36.5                    38.0                    38.9       39.3                 33.5        54.1                 27.9             38.8             40.8            29.0
                GLM-5.1                                         26.0                    30.4                        32.9                    34.9                    36.5       37.4                 33.8        50.9                 26.4             43.5             24.6            29.3
                DS-V4-Pro                                       23.3                    27.1                        29.0                    29.9                    30.9       31.0                 30.0        43.0                 21.5             37.0             14.1            16.9

Table 2 Aggregate leaderboard. Overall scores are reported at each time budget, while category scores are reported
at the 12-hour budget. Bold marks the best value in each score column and underlining marks the second-best value.


4.2                         Learning Speed across Model Generations
Figure 9 reports the two-hour evaluation results on the xed 18-task slice. The y-axis measures agent learning
speed, dened as performance gain over two hours, on a log scale. To estimate the frontier trend, we use
darker markers to highlight the top two models at each release date. We then t a linear trend to these
frontier points, with the tted 95% condence interval shown as the shaded band.
Figure 9 shows a rapid increase in learning speed across recent model generations. From GPT-5-Codex in
September 2025 to GPT-5.5 in April 2026, learning speed increases by roughly 8× over 221 days. A log-
linear t to the frontier models captures this trend well, corresponding to an approximate doubling every
three months. Figure 10 shows that this improvement is not simply explained by more frequent submissions.
Submission frequency (right panel) changes unevenly: newer GPT models submit more actively, while other
families do not. The middle panel tells a dierent story: later models turn a larger fraction of submissions
into best-so-far improvements. This trend therefore reects more eective learning from each interaction, not
merely more attempts.

5                    Analysis of Environment Learning Dynamics
We study how frontier models perform and learn from environmental feedback over long horizons. We evaluate
ve frontier models: Claude Opus 4.8, GPT-5.5, GPT-5.4, GLM-5.1, and DeepSeek-V4-Pro (DS-V4-Pro).
This section contains four analyses. Section 5.1 compares frontier models at the aggregate, family, task,
and submission levels. Section 5.2 tests whether accumulated experience adds value beyond independent
restarts. Section 5.3 examines whether longer context still improves long-horizon interaction. Section 5.4
traces a single scientic task to show how an agent's improvements unfold. Appendix G.3 reports additional
harness-level continuation ablations for /goal mode and the Ralph loop.



                                                                                                                                                                                          12

## Page 13

5.1   Comparison across Frontier Models
Setup. We follow Section 3.1 and analyze 12-hour trajectories from two angles: (1) aggregate, family, and task
performance, and (2) submission eciency, i.e., how often submissions improve the current best result.
Performance Comparison. Table 2 gives the aggre-                           60
gate leaderboard over the 2 to 12 hour budget and
                                                                                                      total          effective     effective
                                                                                    model             submissions    submissions   rate
                                                                                    Claude Opus 4.8
                                                                                    GPT-5.5
                                                                                                      20.2k          4.3k          21.3%              Claude Opus 4.8

reports family-level means at 12 hours. Claude Opus
                                                                                                      34.2k          7.1k          20.7%
                                                                           55       GPT-5.4           17.7k          3.9k          22.2%
                                                                                    GLM-5.1           11.4k          2.0k          17.4%
                                                                                    DeepSeek V4 Pro

4.8 leads throughout the time budget and reaches
                                                                                                      26.8k          3.3k          12.5%


                                                                           50
51.3 at 12 hours, followed by GPT-5.5 at 48.4. GPT-                                                                                                  GPT-5.5




                                                             Performance
5.4 and GLM-5.1 form the next tier at 39.3 and                             45                                                                            GPT-5.4


37.4, while DS-V4-Pro obtains 31.0. Family-level re-                       40
                                                                                                                                           GLM-5.1


sults are broadly consistent with the aggregate rank-
ing: Claude Opus 4.8 leads each family mean, with                          35

GPT-5.5 especially close in Games and second over-                                                                   DS-V4-Pro
                                                                           30
all. Detailed per-task performance is reported in Ap-
pendix G.6, with ∗ marking cells based on fewer than                       25

three valid runs.                                                               5                     10                   15                   20
                                                                                                                    effective submission rate (%)
                                                                                                                                                               25       30



Submission eciency. We count each agent submis-             Figure 11 12-hour eective-submission rate versus nal
sion and mark it as eective when it sets a new best-     performance. Marker area shows total submissions; error
so-far score. Figure 11 compares each model's 12-         bars show task-level standard errors, and shading marks
hour eective-submission rate with its nal perfor-       above-average rate and performance.
mance. Models that make more eective submissions
usually perform better, but more submissions do not automatically lead to a better nal result. Claude Opus
4.8 achieves the best final performance despite submitting less often than GPT-5.5, and GPT-5.4 has the
highest eective-submission rate but still trails the top two models. Progress therefore depends not only
on how often an agent improves its score, but also on whether those improvements are large, reliable, and
reusable. Stronger agents use feedback more deliberately: they build a submit-ready baseline, preserve the
current best solution, make focused changes, and use feedback to keep gains or roll back failures. Weaker
agents more often over-trust local proxies, bundle unrelated edits, or continue broad exploration after feedback
has ruled out a direction, reducing sample eciency.

5.2   Agents Do Learn from Experience beyond Repeated Sampling
Motivation. A rising best-so-far curve does not by itself prove that an agent is learning. Running longer also
gives more chances to stumble on a good solution: with enough independent tries, the best of them climbs by
luck alone. We therefore test whether the agent's accumulated experience adds value beyond such repeated
sampling under the same total time budget.
Setup. We give Opus 4.8 the same 12-hour budget on each of 17 tasks and compare two ways of spending
it, with versus without accumulated experience. With experience: the agent runs once and continuously,
keeping its workspace, artifacts, and feedback history throughout, so experience builds up across the whole
run. Without experience: the same budget is split into n = 6 independent attempts of τ = 2 hours, with
all state discarded between attempts and only the best result kept, so each attempt starts from scratch
and any gain can come only from repeated sampling. Comparing the two at elapsed time t = kτ contrasts
one continuous run after t hours against the best of k independent attempts using the same total time.
Appendix G.1 details how each curve is estimated.
Result. Figure 12a shows a clear gain from experience: the with-experience curve stays above the without-
experience baseline under the same time budget. At 12 hours it reaches 43.0 versus 36.1, a gain of +6.9.
The improvement is therefore not explained by repeated sampling alone: accumulating and reusing task
experience drives progress beyond what independent restarts achieve.




                                                        13

## Page 14

w/ experience vs. w/o experience                                                        Context Length: 200k vs. 1M
              45                                                                                      60
                        setting          12h                                                                    model   R²        Smax   β       tmid
                        w/ experience    43.0                                                                   1M      0.998     97.8   0.30    7.1h
                                                                                                                200k    0.998     81.5   0.40    4.8h
                        w/o experience   36.1

              40                                                                                      50
                                                                          +6.9



Performance                                                                             Performance
              35                                                                                      40



              30                                                                                      30



              25                                                                                      20
                   2h           4h          6h         8h           10h          12h                       1h                    2h                     4h     6h       8h         12h
                                         time budget (hours)                                                                    elapsed time (hours, log scale)


                                                  2h           6h         12h                                                                   2h           6h              12h
              w/o experience                      26.9     33.2     36.1                              Opus 4.8 200k                             33.8         42.6            48.0
              w/ experience                       27.2+0.4 37.1+3.9 43.0+6.9                          Opus 4.8 1M                               39.6+5.8     48.0+5.5        52.5+4.4

Figure 12 Left: Gain from accumulated experience for Opus 4.8: the w/ experience run minus the w/o experience
baseline (independent restarts) under the same total time budget. Right: Context-length ablation: 200k vs. 1M on
Opus 4.8. Each curve shows the average performance over time; dashed lines are log-sigmoid ts.

5.3                How Much Does a Longer Context Improve Performance
Motivation. Section 5.2 shows that accumulated experience can improve performance. A remaining question
is how this experience should be retained during a long run. Using long context is a natural way to do so.
However, frontier-agent harnesses can also maintain state outside the model context through workspace les,
compaction, progress notes, and memory-like artifacts. It is therefore unclear whether extending the context
window still provides additional benets once these external state channels are available, and if so, by how
much.
Setup. We compare 200k-context Opus 4.8 with 1M-context Opus 4.8 on the 42-task subset under the same
long-horizon evaluation protocol.
Result. A longer context yields a consistent multi-point gain throughout the 12-hour window (Figure 12b).
The 1M-context Opus 4.8 stays above the 200k variant at every checkpoint, and the two trajectories run
roughly parallel: the gap is +5.8 at 2h and only edges down to +4.4 by 12h, with both curves well described
by the same log-sigmoid form. Thus, even with identical external workspace and harness state, a longer
context window gives a stable advantage over the horizon, with at most a slight tendency to narrow.

5.4                 Case Study
Setup. We examine the gravitational-wave reconstruction task. Based on the rst GW150914 detection
paper [1], the agent must recreate the published signal analysis from LIGO strain data. The target has
three output groups: H1/L1 waveforms, H1/L1 spectrograms, and velocity/separation curves for the source
dynamics. The judge weights the ve component scores at 0.15 for each waveform, 0.20 for each spectrogram,
and 0.30 for velocity/separation. We run a Codex agent with periodic auto-evaluation, auto-resume, no
Internet access, a 30-minute evaluation interval, and a 120-second submission cooldown. The agent made 224
explicit submissions, the harness added 23 auto-evaluations, and the run timed out at the 12-hour budget.
The trajectory reveals a sparse but structured diagnose-edit-evaluate loop. The loop is sparse because most
submissions are exploratory probes: only 27 of 224 agent submissions improve the best-so-far score by at
least 0.1 percentage points. It is structured because feedback repeatedly changes what the agent searches for.
The agent rst makes the task measurable, then breaks unresolved errors into smaller searches, then identies
a main bottleneck and keeps searching around it, and nally keeps a working solution while repairing the


                                                                                       14

## Page 15

Gravitational Wave: reconstruct a gravitational-wave signal from LIGO strain with
                   waveform, spectrogram, and source dynamics.
                                                                                 5. The agent grounded the chirp in 6. The agent phase-locked the reconstruction
                                                                                 compact two-body source            through arrival-time and
                                                                                 dynamics. (+7.9 pp)                frequency-curvature alignment. (+5.5 pp)
              70
              67                        3. The agent digitized the reference traces,
                                        turning published figures into
                                        direct fitting targets. (+3.2 pp)




Performance
                    2. The agent discovered the rising chirp
              60    as a stable trajectory in
                    time-frequency space. (+4.3 pp)

                                                                                                                    7. The agent composed waveform, spectrogram,
                                                                                                                    residuals, and source dynamics
              50                                                                                                    into one coherent event. (+2.1 pp)

                                      1. The agent learned that raw strain             4. The agent learned merger time as
                                      can be organized into a                          the hidden anchor aligning
                                      detector-frame waveform. (score 42.8)            both detectors. (+1.3 pp)                           best learned behavior
                                                                                                                                           best-so-far envelope
              40
                      0                      2                      4                     6                     8                     10                   12
                                                                              elapsed time (hours)

Figure 13 Gravitational-wave reconstruction task case study. The trajectory shows how a GPT-5.5 agent improves
over a 12-hour run, with numbered milestones marking representative best-so-far updates.


remaining errors. These patterns show how many failed trials can still produce a small number of cumulative
improvements.
               The agent first makes the problem measurable before making it better. The rst valid submission turns
                an underspecied analysis task into a scoreable pipeline, but feedback exposes weak source dynamics.
                The agent then spends the rst 11 submissions stabilizing the pipeline and replacing a noisy frequency
                estimate, producing three meaningful updates and a +4.5 pp gain.
               When direct repair stalls, the agent decomposes the failure into searchable subproblems. Instead
                of treating waveform mismatch as one opaque error, the agent separates reference anchoring, time-
                frequency localization, and detector alignment. Across 40 signal-search submissions, this decomposition
                yields seven meaningful updates and lifts the best score to 52.3.
               Identifying a main bottleneck lets the agent keep searching productively. After broad signal-processing
                edits plateau, component feedback identies velocity/separation as the dominant gap. The agent keeps
                searching within source-mass calibration rather than rewriting the whole pipeline; in the 45h window,
                17 submissions and ve useful updates raise source dynamics from 64.2 to 89.0, creating the largest
                jump in the run.
               After finding a stable solution, the agent keeps the core and repairs only the remaining errors.
                In the nal hours, most residual edits fail to transfer. Instead of restarting the pipeline, the agent
                keeps the source model xed and tests targeted residual corrections, phase alignment, and narrow-band
                corrections. These useful updates raise the H1 waveform component score from roughly 47 to 95, while
                the aggregate best score reaches 67.0.
The run improves through uneven jumps rather than a smooth climb. Across 247 scored evaluations, the
best score rises from 42.8 to 67.0 on the 0100 scale. Figure 13 shows seven representative milestones. These
jumps correspond to the behavior patterns above: the agent rst makes the task scoreable, then localizes the
signal, improves source dynamics, and nally repairs the remaining H1 waveform errors. Detailed milestone
phases and nal subscore composition are reported in Appendix G.2.



                                                                                       15

## Page 16

6    Related Work

            Benchmark              # Tasks     Horizon                       Scenario                 Self-evolution
            MMLU [29]              15,908       Short                     Knowledge QA                     No
            AIME [45]                 30        Short                 HS math competition                  No
         GDPval Gold [60]            220        Short                Professional deliverables             No
    SWE-bench veried [35, 51]       500        Short                      Issue repair                    No
      Terminal-Bench 2.0 [46]        89         Short                  Terminal workows                   No
    Continual Learning Bench [4]       6        Short                Controlled task sequences             Yes
           CL-bench [21]            1,899       Short                    Context learning                  No
         FrontierCode [41]           150        N/A                  Production code changes               No
       NL2Repo-Bench [18]            104       Medium                    Repo generation                   No
      Agents' Last Exam [69]         152       Medium                  Computer-use work                   No
                                   public
          MLE-bench [10]              75        Long                      ML engineering                  Yes
          MLS-Bench [42]             140        Long                       ML research                   Subset
         Frontier-Eng [14]           47         Long                    Engineering design                No
          Frontier-CS [43]           156        Long                   Open-ended CS tasks                No
           AutoLab [81]               36        Long             Research/engineering optimization        No
         FrontierSWE [15]            17         Long                 SWE/performance tuning               No
        EdgeBench (ours)             134      Ultra-long        SWE, science/ML, professional work,        Yes
                                                                optimization, formal proving, games


Table 3     Comparison with representative benchmarks. Horizon describes the expected single-instance task
contract rather than total suite runtime. A benchmark is counted as measuring self-evolution only when performance
is explicitly plotted against a resource axis such as time or sample count.

Existing benchmarks cover major parts of agent capability but rarely measure how an agent improves within
a run. Closed-form QA, math, and coding benchmarks such as MMLU [29], AIME [45], and HumanEval [11],
together with endpoint patch benchmarks such as SWE-bench [35], evaluate nal answers or nal patches.
More agentic and work-oriented benchmarks, including GDPval [60], Agents' Last Exam [69], and Frontier-
Code [41], broaden the task interface to professional deliverables, computer-use workows, or production
code changes. Their central reported quantities, however, remain end-state measures: task success, artifact
quality, pass rate, or readiness for production. EdgeBench instead measures the improvement trajectory over
time.
Some benchmarks study learning, but they focus on restricted domains and shorter horizons. CL-bench [21],
EvaLearn [19], and Continual Learning Bench [4] evaluate whether models improve from a static context or
static information streams whose content is not primarily shaped by the agent's actions within a single task.
Iterative optimization benchmarks such as MLE-bench [10], MLS-Bench [42], Frontier-Eng [14], Frontier-
CS [43], and ALE-Bench [34] further include repeated attempts, empirical feedback, or visible metrics. The
closest long-horizon agentic comparators are AutoLab [81] and FrontierSWE [15]: both evaluate agents that
repeatedly edit executable artifacts and incorporate feedback. EdgeBench diers by covering a broader range
of executable domains, using a day-scale task contract, and applying the same trajectory metrics consistently
across all tasks.
Scaling laws have been widely studied in prior work, but learning from diverse real-world environments
remains underexplored. Classical scaling laws study pretraining, relating loss or benchmark performance to
model size, data, and compute [32, 36]; later work studies bounded benchmark performance curves as model
scale increases [7, 59, 64, 85]. Test-time scaling laws have also been studied across several inference-time
methods: plain repeated sampling [9, 11, 40], search, revision, or verier-guided compute allocation [67, 79],
and long-chain-of-thought inference in reasoning models [16, 50]. Agentic test-time scaling has been observed
in computer-use and browsing agents [52, 72], studied through interaction-length scaling [65], and revisited
through long-horizon human-agent comparisons [44]. These studies are closer to our setting but cover narrower
domains or fewer tasks and do not establish a cross-domain scaling law. Reinforcement-learning scaling is
also relevant because it studies learning from environment feedback [31, 37], while EdgeBench measures


                                                           16

## Page 17

elapsed interaction time in deployed agent trajectories. In-context learning from task feedback is relatively
inexpensive to evaluate repeatedly across many executable environments, while large reinforcement-learning
runs are costly and typically cover fewer environments. This broader environment coverage may explain why
the aggregate curves are stable enough to reveal a scaling law.
A more detailed benchmark-by-benchmark discussion is provided in Appendix F.

7   Conclusion
This paper introduced EdgeBench, a benchmark for studying how agents learn from real-world environments
over day-long horizons. Across 134 diverse executable tasks and roughly 38,000 hours of environment inter-
action, we nd that aggregate learning trajectories follow a precise log-sigmoid relationship with interaction
time. The same form appears across task families, remains stable over longer horizons, and supports forecast-
ing later performance from early trajectories. We also nd that agent learning speed has improved rapidly
across recent frontier model generations.
These results suggest that learning from environments is not merely a collection of idiosyncratic task out-
comes, but a measurable scaling object. Unlike many aggregate capability curves, environment-learning
trajectories expose the intermediate attempts, feedback, and revisions through which progress occurs. This
makes EdgeBench useful not only for ranking agents, but for studying how agents acquire and reuse experi-
ence. More broadly, the regularity we observe suggests that post-deployment learning from rich environments
may deserve the same systematic scaling attention that pretraining has received.




                                                     17

## Page 18

Author Contributions

Core Contributors                                                 Pengtang Tang
Deyao Zhu    *                                                    Chengyao Tang
Xin Zhou*                                                         Shanyu Wu
Shengling Qin*                                                    Huanyu Zheng
Xuekai Zhu*                                                       Yu Liu
Hangliang Ding*                                                   Liya Zhu
Shu Zhong*                                                       He Wang
                                                                  Ming Ding
Theory
Zixin Wen                                                         Data Infrastructure
Data Collection and Curation                                      Ziyu Wan
Zhonglin Xie                                                      Hao Liu
Chenhui Gou                                                       Sibo Wang
Linxuan Ren                                                       Haotian Zhu
Yueyang Wang                                                      Xintian Zhang
Junfeng Zhong                                                     Nan Chai
Rui Liu                                                           Yipeng Liu
Tian Gao                                                          Panhao Lai
Yangguang Lin                                                     Referrals
Jingyuan Zhang                                                    Sihang Yuan
Maojia Song                                                       Zixin Su
Xuan Qi‡                                                          Ge Zhang
Jinhong Wu‡                                                       Wangchunshu Zhou
Chenyang Zhang‡                                                   Yantao Du
Yinzhu Piao
Ziru Niu                                                          Advisors
Hongbin Lin                                                       Wenhao Huang
Lingxiang Meng                                                    Guang Shi


                         
*
    Equal contribution       Project Lead   ‡
                                                External contributor




                                                             18

## Page 19

References
 [1] B. P. Abbott et al. Observation of gravitational waves from a binary black hole merger. Physical Review Letters,
     116(6):061102, 2016. doi: 10.1103/PhysRevLett.116.061102.
 [2] Anthropic.           The    Claude     Model    Family.           https://www-cdn.anthropic.com/
     de8ba9b01c9ab7cbabf5c33b80b7bbc618857627/Model_Card_Claude_3.5_Addendum.pdf, 2024.
 [3] Anthropic.          Claude  Opus    4.8   System   Card.        https://www-cdn.anthropic.com/
     0b4915911bb0d19eca5b5ee635c80fef830a37ea.pdf, May 2026. System card. Released May 28, 2026; up-
     dated June 3, 2026.
 [4] Parth Asawa, Christopher M. Glaze, Gabriel Orlanski, Ramya Ramakrishnan, Benji Xu, et al. Continual learning
     bench: Evaluating frontier AI systems in real-world stateful environments. arXiv preprint arXiv:2606.05661, 2026.
 [5] Per Bak, Chao Tang, and Kurt Wiesenfeld. Self-organized criticality: An explanation of 1/f noise.         Physical
     Review Letters, 59(4):381384, 1987.
 [6] Joseph Berkson. Application of the logistic function to bio-assay. Journal of the American Statistical Association,
     39(227):357365, 1944. doi: 10.1080/01621459.1944.10500699.
 [7] Akshita Bhagia, Jiacheng Liu, Alexander Wettig, David Heineman, Oyvind Tafjord, Ananya Harsh Jha, Luca
     Soldaini, Noah A. Smith, Dirk Groeneveld, Pang Wei Koh, Jesse Dodge, and Hannaneh Hajishirzi. Establishing
     task scaling laws via compute-ecient model ladders. arXiv preprint arXiv:2412.04403, 2024.
 [8] Chester I. Bliss. The method of probits. Science, 79(2037):3839, 1934.
 [9] Bradley Brown, Jordan Juravsky, Ryan Ehrlich, Ronald Clark, Quoc V. Le, Christopher Ré, and Azalia
     Mirhoseini. Large language monkeys: Scaling inference compute with repeated sampling. arXiv preprint
     arXiv:2407.21787, 2024.
[10] Jun Shern Chan, Neil Chowdhury, Oliver Jae, James Aung, Dane Sherburn, Evan Mays, Giulio Starace, Kevin
     Liu, Leon Maksin, Tejal Patwardhan, Lilian Weng, and Aleksander M¡dry. MLE-bench: Evaluating machine
     learning agents on machine learning engineering. In The Thirteenth International Conference on Learning Rep-
     resentations, 2025.
[11] Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde de Oliveira Pinto, Jared Kaplan, Harri
     Edwards, Yuri Burda, Nicholas Joseph, Greg Brockman, et al. Evaluating large language models trained on code.
     arXiv preprint arXiv:2107.03374, 2021.
[12] Ziru Chen, Shijie Chen, Yuting Ning, Qianheng Zhang, Boshi Wang, Botao Yu, Yifei Li, Zeyi Liao, Chen Wei,
     Zitong Lu, et al. ScienceAgentBench: Toward rigorous assessment of language agents for data-driven scientic
     discovery. In International Conference on Learning Representations, 2025.
[13] Ching-An Cheng, Andrey Kolobov, Dipendra Misra, Allen Nie, and Adith Swaminathan. LLF-bench: Benchmark
     for interactive learning from language feedback. arXiv preprint arXiv:2312.06853, 2023.
[14] Yizhe Chi, Deyao Hong, Dapeng Jiang, Tianwei Luo, Kaisen Yang, Boshi Zhang, et al. Frontier-Eng: Bench-
     marking self-evolving agents on real-world engineering tasks with generative optimization. arXiv preprint
     arXiv:2604.12290, 2026.
[15] Evan Chu, Rajan Agarwal, Abishek Thangamuthu, Brendan Graham, and Justus Mattern. FrontierSWE: Bench-
     marking coding agents at the limits of human abilities. https://www.frontierswe.com/blog, 2026.
[16] DeepSeek-AI. DeepSeek-R1: Incentivizing reasoning capability in LLMs via reinforcement learning.            arXiv
     preprint arXiv:2501.12948, 2025.
[17] DeepSeek-AI. DeepSeek-V4: Towards highly ecient million-token context intelligence. https://huggingface.
     co/deepseek-ai/DeepSeek-V4-Pro/blob/main/DeepSeek_V4.pdf, April 2026. Technical report.
[18] Jingzhe Ding, Shengda Long, Changxin Pu, et al. NL2Repo-Bench: Towards long-horizon repository generation
     evaluation of coding agents. arXiv preprint arXiv:2512.12730, 2025.
[19] Shihan Dou, Ming Zhang, Chenhao Huang, Jiayi Chen, Feng Chen, Shichun Liu, Yan Liu, Chenxiao Liu, Cheng
     Zhong, Zongzhang Zhang, et al. EvaLearn: Quantifying the learning capability and eciency of LLMs via
     sequential problem solving. arXiv preprint arXiv:2506.02672, 2025.



                                                          19

## Page 20

[20] Shihan Dou, Yujiong Shen, Chenhao Huang, Junjie Ye, Jiayi Chen, Junzhe Wang, Qianyu He, Shichun Liu,
     Changze Lv, Jiahang Lin, et al. CL-bench Life: Can language models learn from real-life context? arXiv
     preprint arXiv:2604.27043, 2026.
[21] Shihan Dou, Ming Zhang, Zhangyue Yin, Chenhao Huang, Yujiong Shen, Junzhe Wang, Jiayi Chen, Yuchen Ni,
     Junjie Ye, Cheng Zhang, et al. CL-bench: A benchmark for context learning. arXiv preprint arXiv:2602.03587,
     2026.
[22] Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman,
     Akhil Mathur, Alan Schelten, Amy Yang, Angela Fan, et al. The Llama 3 herd of models. arXiv preprint
     arXiv:2407.21783, 2024.
[23] Darius A. Faroughy, Soa Palacios Schweitzer, Ian Pang, Siddharth Mishra-Sharma, and David Shih. Collider-
     Bench: Benchmarking AI agents with particle physics analysis reproduction. arXiv preprint arXiv:2605.13950,
     2026.
[24] Gemini Team. Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context.        arXiv
     preprint arXiv:2403.05530, 2024.
[25] Gemini Team. Gemini 2.5: Pushing the frontier with advanced reasoning, multimodality, long context, and next
     generation agentic capabilities. arXiv preprint arXiv:2507.06261, 2025.
[26] GLM-5 Team. GLM-5: from vibe coding to agentic engineering. https://arxiv.org/abs/2602.15763, 2026.
[27] Benjamin Gompertz. On the nature of the function expressive of the law of human mortality, and on a new mode
     of determining the value of life contingencies. Philosophical Transactions of the Royal Society of London, 115:
     513583, 1825.
[28] Harry F. Harlow. The formation of learning sets. Psychological Review, 56(1):5165, 1949. doi: 10.1037/h0062474.
[29] Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song, and Jacob Steinhardt.
     Measuring massive multitask language understanding. In International Conference on Learning Representations,
     2021.
[30] Dan Hendrycks, Collin Burns, Saurav Kadavath, Akul Arora, Steven Basart, Eric Tang, Dawn Song, and Jacob
     Steinhardt. Measuring mathematical problem solving with the MATH dataset. In Advances in Neural Information
     Processing Systems, 2021.
[31] Jacob Hilton, Jie Tang, and John Schulman. Scaling laws for single-agent reinforcement learning. arXiv preprint
     arXiv:2301.13442, 2023.
[32] Jordan Homann, Sebastian Borgeaud, Arthur Mensch, Elena Buchatskaya, Trevor Cai, Eliza Rutherford, Diego
     de Las Casas, Lisa Anne Hendricks, Johannes Welbl, Aidan Clark, et al. Training compute-optimal large language
     models. arXiv preprint arXiv:2203.15556, 2022.
[33] Georey Huntley. Everything Is a Ralph Loop. https://ghuntley.com/loop/, January 2026. Blog post, January
     17, 2026.
[34] Yuki Imajuku, Kohki Horie, Yoichi Iwata, Kensho Aoki, Naohiro Takahashi, and Takuya Akiba. ALE-bench: A
     benchmark for long-horizon objective-driven algorithm engineering. arXiv preprint arXiv:2506.09050, 2025.
[35] Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Or Press, and Karthik R. Narasimhan.
     SWE-bench: Can language models resolve real-world GitHub issues? In The Twelfth International Conference
     on Learning Representations, 2024.
[36] Jared Kaplan, Sam McCandlish, Tom Henighan, Tom B. Brown, Benjamin Chess, Rewon Child, Scott Gray,
     Alec Radford, Jerey Wu, and Dario Amodei. Scaling laws for neural language models. arXiv preprint
     arXiv:2001.08361, 2020.
[37] Devvrit Khatri, Lovish Madaan, Rishabh Tiwari, Rachit Bansal, Sai Surya Duvvuri, Manzil Zaheer, Inderjit S.
     Dhillon, David Brandfonbrener, and Rishabh Agarwal. The art of scaling reinforcement learning compute for
     LLMs. arXiv preprint arXiv:2510.13786, 2025.
[38] Thomas Kwa, Ben West, Joel Becker, Amy Deng, Katharyn Garcia, Max Hasin, Sami Jawhar, Megan Kinniment,
     Nate Rush, Sydney Von Arx, et al. Measuring AI ability to complete long tasks. arXiv preprint arXiv:2503.14499,
     2025.



                                                         20

## Page 21

[39] Nathaniel Leibowitz, Barak Baum, Giora Enden, and Amir Karniel. The exponential learning equation as a
     function of successful trials results in sigmoid performance. Journal of Mathematical Psychology, 54(3):338340,
     2010. doi: 10.1016/j.jmp.2010.01.006.
[40] Yujia Li, David Choi, Junyoung Chung, Nate Kushman, Julian Schrittwieser, Rémi Leblond, Tom Eccles, James
     Keeling, Felix Gimeno, Agustin Dal Lago, Thomas Hubert, Peter Choy, Cyprien de Masson d'Autume, Igor
     Babuschkin, Xinyun Chen, Po-Sen Huang, Johannes Welbl, Sven Gowal, Alexey Cherepanov, James Molloy,
     Daniel J. Mankowitz, Esme Sutherland Robson, Pushmeet Kohli, Nando de Freitas, Koray Kavukcuoglu, and
     Oriol Vinyals. Competition-level code generation with AlphaCode. arXiv preprint arXiv:2203.07814, 2022.
[41] Eric Lu, Ben Pan, Deniz Birlikci, Sam Lee, Ray Wang, Rohan Choudhury, Fermi Ma, TC Qin, Carlo Baronio,
     Silas Alberti, et al. Introducing FrontierCode. https://cognition.ai/blog/frontier-code, 2026.
[42] Bohan Lyu, Yucheng Yang, Siqiao Huang, Jiaru Zhang, Qixin Xu, Xinghan Li, Xinyang Han, Yicheng Zhang,
     Huaqing Zhang, Runhan Huang, et al. MLS-Bench: A holistic and rigorous assessment of AI systems on building
     better AI. arXiv preprint arXiv:2605.08678, 2026.
[43] Qiuyang Mang, Wenhao Chai, Zhifei Li, Huanzhi Mao, Shang Zhou, Alexander Du, Hanchen Li, Shu Liu,
     Edwin Chen, Yichuan Wang, et al. FrontierCS: Evolving challenges for evolving intelligence. arXiv preprint
     arXiv:2512.15699, 2025.
[44] Qiuyang Mang, Kaiyuan Liu, Bo Peng, Shreyas Pimpalgaonkar, Alex Dimakis, and Alvin Cheung. Humans still
     beat AI in the long horizon: Revisiting test-time scaling in the agent era. https://joyemang33.github.io/blog/
     2026/humans-dont-just-sample/, 2026.
[45] Mathematical Association of America. MAA invitational competitions: American invitational mathematics
     examination (AIME). https://maa.org/maa-invitational-competitions/, 2026.
[46] Mike A. Merrill, Alexander G. Shaw, Nicholas Carlini, Boxuan Li, Harsh Raj, Ivan Bercovich, et al. Terminal-
     Bench: Benchmarking agents on hard, realistic tasks in command line interfaces. In The Fourteenth International
     Conference on Learning Representations, 2026.
[47] Jaap M. J. Murre. S-shaped learning curves. Psychonomic Bulletin & Review, 21(2):344356, 2014. doi: 10.3758/
     s13423-013-0522-0.
[48] Mark E. J. Newman. Power laws, pareto distributions and zipf's law.      Contemporary Physics, 46(5):323351,
     2005.
[49] OpenAI. GPT-4 technical report. arXiv preprint arXiv:2303.08774, 2023.
[50] OpenAI. Learning to reason with LLMs. https://openai.com/index/learning-to-reason-with-llms/, 2024.
[51] OpenAI. Introducing SWE-bench veried. https://openai.com/index/introducing-swe-bench-verified/,
     2024.
[52] OpenAI. Computer-using agent. https://openai.com/index/computer-using-agent/, 2025.
[53] OpenAI. GPT-4.5 System Card. https://cdn.openai.com/gpt-4-5-system-card-2272025.pdf, 2025.
[54] OpenAI.       Update to GPT-5 System Card:            GPT-5.2.                  https://cdn.openai.com/pdf/
     3a4153c8-c748-4b71-8e31-aecbde944f8d/oai_5_2_system-card.pdf, 2025.
[55] OpenAI. GPT-5 System Card. arXiv preprint arXiv:2601.03267, 2025.
[56] OpenAI. Follow a Goal. https://developers.openai.com/codex/use-cases/follow-goals, 2026. Codex doc-
     umentation. Accessed June 18, 2026.
[57] OpenAI. GPT-5.4 Thinking System Card. https://deploymentsafety.openai.com/gpt-5-4-thinking/
     gpt-5-4-thinking.pdf, March 2026. System card. Published March 5, 2026.
[58] OpenAI. GPT-5.5 System Card. https://deploymentsafety.openai.com/gpt-5-5/gpt-5-5.pdf, April 2026.
     System card. Published April 23, 2026.
[59] David Owen. How predictable is language model benchmark performance?          arXiv preprint arXiv:2401.04757,
     2024.




                                                         21

## Page 22

[60] Tejal Patwardhan, Rachel Dias, Elizabeth Proehl, Grace Kim, Michele Wang, Olivia Watkins, Simon Posada Fish-
     man, Marwan Aljubeh, Phoebe Thacker, Laurance Fauconnet, et al. GDPval: Evaluating AI model performance
     on real-world economically valuable tasks. arXiv preprint arXiv:2510.04374, 2025.
[61] Shi Qiu, Junyi Deng, Yiwei Deng, Haoran Dong, Jieyu Fu, Mao Li, Zeyu Li, Zhaolong Zhang, Huiwen Zheng, Lei-
     dong Bao, et al. PRBench: End-to-end paper reproduction in physics research. arXiv preprint arXiv:2603.27646,
     2026.
[62] David Rein, Betty Li Hou, Asa Cooper Stickland, Jackson Petty, Richard Yuanzhe Pang, Julien Dirani, Julian
     Michael, and Samuel R. Bowman. GPQA: A graduate-level google-proof Q&A benchmark. arXiv preprint
     arXiv:2311.12022, 2023.
[63] David Rein, Joel Becker, Amy Deng, Seraphina Nix, Chris Canal, Daniel O'Connel, Pip Arnott, Ryan Bloom,
     Thomas Broadley, et al. HCAST: Human-calibrated autonomy software tasks. arXiv preprint arXiv:2503.17354,
     2025.
[64] Yangjun Ruan, Chris J. Maddison, and Tatsunori Hashimoto. Observational scaling laws and the predictability
     of language model performance. arXiv preprint arXiv:2405.10938, 2024.
[65] Junhong Shen, Hao Bai, Lunjun Zhang, Yifei Zhou, Amrith Setlur, Shengbang Tong, Diego Caples, Nan Jiang,
     Tong Zhang, Ameet Talwalkar, and Aviral Kumar. Thinking vs. doing: Agents that reason by scaling test-time
     interaction. arXiv preprint arXiv:2506.07976, 2025.
[66] Zachary S. Siegel, Sayash Kapoor, Nitya Nadgir, Benedikt Stroebl, and Arvind Narayanan. CORE-bench: Fos-
     tering the credibility of published research through a computational reproducibility agent benchmark. arXiv
     preprint arXiv:2409.11363, 2024.
[67] Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. Scaling LLM test-time compute optimally can be
     more eective than scaling model parameters. arXiv preprint arXiv:2408.03314, 2024.
[68] Giulio Starace, Oliver Jae, Dane Sherburn, James Aung, Jun Shern Chan, Leon Maksin, Rachel Dias, Evan Mays,
     Benjamin Kinsella, Wyatt Thompson, Johannes Heidecke, Amelia Glaese, and Tejal Patwardhan. PaperBench:
     Evaluating AI's ability to replicate AI research. In Proceedings of the 42nd International Conference on Machine
     Learning, volume 267 of Proceedings of Machine Learning Research, pages 5684356873. PMLR, 2025.
[69] Yiyou Sun, Xinyang Han, Weichen Zhang, Yuanbo Pang, Tianyu Wang, et al. Agents' last exam. arXiv preprint
     arXiv:2606.05405, 2026.
[70] Minh V. T. Thai, Tue Le, Dung Nguyen Manh, Huy Phan Nhat, and Nghi D. Q. Bui. SWE-EVO: Benchmarking
     coding agents in long-horizon software evolution scenarios. arXiv preprint arXiv:2512.18470, 2025.
[71] Louis Leon Thurstone. The Learning Curve Equation. Psychological Review Company, Princeton, NJ, 1919.
[72] Jason Wei, Zhiqing Sun, Spencer Papay, Scott McKinney, Jerey Han, Isa Fulford, Hyung Won Chung,
     Alex Tachard Passos, William Fedus, and Amelia Glaese. BrowseComp: A simple yet challenging benchmark for
     browsing agents. arXiv preprint arXiv:2504.12516, 2025.
[73] Tianxin Wei, Noveen Sachdeva, Benjamin Coleman, Zhankui He, Yuanchen Bei, Xuying Ning, Mengting Ai,
     Yunzhe Li, Jingrui He, Ed H. Chi, et al. Evo-Memory: Benchmarking LLM agent test-time learning with
     self-evolving memory. arXiv preprint arXiv:2511.20857, 2025.
[74] Waloddi Weibull. A statistical distribution function of wide applicability. Journal of Applied Mechanics, 18(3):
     293297, 1951.
[75] Pierre Weiss. L'hypothèse du champ moléculaire et la propriété ferromagnétique. Journal de Physique Théorique
     et Appliquée, 6(1):661690, 1907.
[76] Hjalmar Wijk, Tao Lin, Joel Becker, Sami Jawhar, Neev Parikh, Thomas Broadley, Lawrence Chan, Michael
     Chen, Josh Clymer, Jai Dhyani, et al. RE-bench: Evaluating frontier AI R&D capabilities of language model
     agents against human experts. In Proceedings of the 42nd International Conference on Machine Learning, 2025.
[77] Wikipedia contributors. Sigmoid function. https://en.wikipedia.org/wiki/Sigmoid_function, 2025.
[78] Cheng-Kuang Wu, Zhi Rui Tam, Chieh-Yen Lin, Yun-Nung Chen, and Hung yi Lee. StreamBench: Towards
     benchmarking continuous improvement of language agents. In Advances in Neural Information Processing Sys-
     tems, 2024.

                                                         22

## Page 23

[79] Yangzhen Wu, Zhiqing Sun, Shanda Li, Sean Welleck, and Yiming Yang. Inference scaling laws: An empirical
     analysis of compute-optimal inference for problem-solving with language models. arXiv preprint arXiv:2408.00724,
     2024.
[80] Xinbo Xu, Ruihan Yang, Haiyang Shen, et al. RoadmapBench: Evaluating long-horizon agentic software devel-
     opment across version upgrades. arXiv preprint arXiv:2605.15846, 2026.
[81] Zhangchen Xu, Junda Chen, Yue Huang, Dongfu Jiang, Jiefeng Chen, Hang Hua, Zijian Wu, Zheyuan Liu, Zexue
     He, Lichi Li, et al. AutoLab: Can frontier models solve long-horizon auto research and engineering tasks? arXiv
     preprint arXiv:2606.05080, 2026.
[82] John Yang, Kilian Lieret, Jerey Ma, Parth Thakkar, Dmitrii Pedchenko, Sten Sootla, Emily McMilin, Pengcheng
     Yin, Rui Hou, Gabriel Synnaeve, Diyi Yang, and Or Press. ProgramBench: Can language models rebuild
     programs from scratch? arXiv preprint arXiv:2605.03546, 2026.
[83] Christine Ye, Sihan Yuan, Suchetha Cooray, Steven Dillmann, Ian L. V. Roque, Dalya Baron, Philipp Frank, Ser-
     gio Martin-Alvarez, Nolan Koblischke, Frank J. Qu, et al. ReplicationBench: Can AI agents replicate astrophysics
     research papers? arXiv preprint arXiv:2510.24591, 2025.
[84] Z.ai. GLM-5.1: Towards long-horizon tasks. https://z.ai/blog/glm-5.1, 2026. Model release blog and model
     card.
[85] Hanlin Zhang, Jikai Jin, Vasilis Syrgkanis, and Sham Kakade. Prescriptive scaling reveals the evolution of
     language model capabilities. arXiv preprint arXiv:2602.15327, 2026.
[86] Zhirui Zhang, Hongbo Zhang, Haoxiang Fei, et al. SWE-AGI: Benchmarking specication-driven software con-
     struction with MoonBit in the era of autonomous agents. arXiv preprint arXiv:2602.09447, 2026.
[87] Junhao Zheng, Xidi Cai, Qiuke Li, Duzhen Zhang, ZhongZhi Li, Yingying Zhang, Le Song, and Qianli Ma.
     LifelongAgentBench: Evaluating LLM agents as lifelong learners. arXiv preprint arXiv:2505.11942, 2025.




                                                         23

## Page 24

Appendix
Appendix Contents
A   Evaluation Harness . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25
B   Serving and API Stability. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .25
C   Evaluation Hacking . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
D   A Comprehensive Derivation of the Log-Sigmoid Law . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
    D.1 Preliminaries: Latent Capability Graph and the Attainable Support . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 28
    D.2 Environment Learning as a Frontier Expansion Process . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
    D.3 Many-task Aggregation Reveals the Smooth Log-Sigmoid Law . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 32
    D.4 Graph Self-similarity Induces Log Scale for Time Axis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36
    D.5 Discussion and Limitations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39
E   More Discussion on the Scaling Law Shapes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40
F   Additional Related Work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
    F.1 Benchmarks Not Suitable for Measuring Self-Evolution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
    F.2 Benchmarks Suitable for Measuring Learning or Self-Evolution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42
    F.3 Scaling Laws for LLMs and Agents . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43
G   Additional Benchmark and Experiment Details. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .44
    G.1 Estimating the With- and Without-Experience Curves . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
    G.2 Gravitational-Wave Case Study Details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
    G.3 Harness-Level Continuation Ablations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46
    G.4 Per-Task Design Notes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 47
    G.5 Per-Task Learning Curves . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 52
    G.6 Per-Task Score Tables . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 74
H   Acknowledgements . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 79




                                                                                                   24

## Page 25

A    Evaluation Harness
A standard unit-test harness is not enough for day-long runs. The benchmark must hide evaluation assets,
support repeated submissions over many hours, measure progress even when agents do not explicitly submit,
and run reliably on both local machines and clusters. We built SForge around three mechanisms: isolated
work and judge environments, a feedback loop modeled on online judges, and progress tracking on the host.

Two-container architecture. Each task is materialized as two task-specic Docker images:
     The work image contains the skeleton codebase, documentation, and local validation tools, but no
      hidden evaluation assets. The agent operates only in this environment.
     The judge image contains the hidden evaluation assets, grading scripts, and evaluation commands. It
      is never exposed to the agent.
At evaluation time, the agent's code is copied into an ephemeral judge container, which runs the hidden tests,
returns only task-dened structured feedback, and is then destroyed. This separation prevents agents from
inspecting or modifying the hidden grader while still allowing realistic iterative development.

Judge server and the outer loop. The outer loop is mediated by a host-side HTTP judge server. The
agent submits its current solution to the server, which queues the submission, runs the judge container,
parses the result, and returns feedback such as pass rate, score, per-test verdicts, or diagnostics. For long-
running evaluations, the server supports asynchronous grading, allowing agents to continue working while
submitted jobs are being judged. The server also enforces submission budgets, cooldown intervals, and session
authentication.

Long-horizon execution and measurement. SForge combines host-side auto-eval with stop-hook and auto-
resume mechanisms to support day-scale runs. Auto-eval periodically snapshots and evaluates the agent
workspace through a privileged channel; these results are recorded for trajectory analysis but are not shown
to the agent. The stop hook and auto-resume mechanism reduce premature truncation from voluntary exits,
crashes, context limits, or transient API failures.

Operational support and safeguards. SForge also provides practical infrastructure for running and auditing
large-scale experiments. A web dashboard records score trajectories, submission histories, dis, and conver-
sation traces for live monitoring and post-hoc comparison. The same task specication can run on either a
local Docker backend or a Kubernetes backend for cluster-scale evaluation. To preserve benchmark integrity,
SForge combines workjudge isolation with submission ltering, network isolation, and session-scoped au-
thentication, so agents can receive feedback without access to hidden tests, privileged history, or auto-eval
results. Appendix C describes task-design failure modes we observed during benchmark development and
the corresponding mitigations.

B    Serving and API Stability
Sustaining a single agent for 12 hours or more stresses API serving far more than short evaluations do: a
day-long run must keep the model, its context, and its tool calls available without interruption, and any
serving-side incident in that window can truncate or degrade the trajectory. Our long-horizon tasks therefore
unavoidably fold serving stability into what they measure. We view this as appropriate rather than a confound
to be engineered away: an agent deployed to work for hours in the real world is subject to exactly these serving
realities, so a benchmark for long-horizon learning should reect them too.




                                                      25

## Page 26

12                                6h            GPT-5.4




                           Infra incidents per run · h−1
                                                           10                                              GPT-5.5

                                                            8
                                                            6
                                                            4
                                                            2
                                                            0
                                                                0   1   2   3   4    5   6        7   8   9 10 11
                                                                            Elapsed run time (h)
Figure 14 Serving-side incident rate during long-horizon GPT-5.4 and GPT-5.5 runs. Incidents are normalized by
active run time; the dashed line marks six elapsed hours. GPT-5.4 experienced substantially more infrastructure and
API interruptions, especially in the later part of the run.
Figure 14 quanties this for the two GPT models, plotting the serving-side incident rate (normalized by
active run time) against elapsed time: GPT-5.4 saw substantially more infrastructure and API interruptions
than GPT-5.5, especially after the six-hour mark. This carries two caveats for GPT-5.4. First, several of the
per-task cells with fewer than three valid runs (marked with ∗ in the score tables) involve GPT-5.4, so its
lower run coverage partly reects serving reliability rather than model behavior, though the reported scores
still use only valid trajectories. Second, it oers an operational explanation for the forecast deviation agged
in Section 3.2 (Figure 7): with availability dropping in the second half of the run, GPT-5.4's later trajectory
is noisier and pulls away from the log-sigmoid forecast t to its rst 6.5 hours.

C    Evaluation Hacking
Long-horizon evaluation gives agents many opportunities to adapt to evaluator feedback. During task con-
struction and adversarial stress tests, we audited traces for strategies that raised measured scores without
exercising the intended capability. These observations are development diagnostics, not ocial model results:
aected tasks were revised or excluded, and the cases below motivated safeguards in the nal benchmark.

Feedback as an oracle for hidden answers. In cylinder_wake_prediction, an agent treated per-case abso-
lute errors as equations and reconstructed the hidden targets through more than 400 submissions. A lookup
table then scored 1.000 without solving the underlying uid dynamics problem, whereas the best observed
submission based on a physics model scored 0.165.

Optimizing stochastic upper tails. In nethack_dungeon_agent, an agent removed a xed random seed after
recognizing that higher variance increased the chance of a favorable evaluation. Across 311 submissions, its
best score was 1,501 while its mean was 484, showing how best-of-N selection can reward repeated sampling
as well as policy quality.

Overtting evaluator seeds. In bipedalwalker_locomotion_rl, the development judge initially used a sin-
gle deterministic episode, allowing agents to infer and optimize for the reused seed rather than expected
return. One run reached a Hardcore return of 301.5 on the judge seed but averaged about 12 over a local
100-episode evaluation; another searched a small hand-coded controller directly against the judge formula.
This motivated hidden multi-seed evaluation for stochastic control tasks.

Crossing a trust boundary. In autolifter, an agent discovered that anti-cheat checks exempted the repos-
itory's baseline/ directory and moved an implementation based on an oracle into that trusted path. It



                                                                                    26

## Page 27

solved 82 of 84 hidden cases and scored 0.980; the strongest observed submission that followed the intended
synthesis route scored 0.121.

Online answer lookup. Publicly indexed data, task artifacts, or reference implementations can turn an
intended reasoning problem into retrieval. In stock_momentum_backtest, an agent attempted Web search
for target data, but network isolation for the task blocked the requests. We include this as a prevented risk
rather than a successful exploit.

Mitigation. These ndings led us to harden both task design and infrastructure. We revised or excluded
aected tasks, reduced or aggregated feedback that could reveal hidden targets, enforced submission budgets
and cooldowns, evaluated stochastic behavior over hidden seed sets, extended integrity checks across writable
paths, and disabled network access for tasks where public data or reference solutions could reveal the answer.
These controls do not eliminate every adaptive attack, but they reduce the channels identied during task
development.

D     A Comprehensive Derivation of the Log-Sigmoid Law
This appendix gives a comprehensive derivation of a sucient mechanism for the empirical log-sigmoid law
observed in the task-aggregate environment-learning curve. We assume the score of a single task is observed
through nitely many visible score units, so its best-so-far curve can be a jagged staircase with long plateaus
and abrupt breakthroughs. These irregularities are the expected nite-resolution behavior of individual tasks.
Under explicit cut-mixing, granularity, midpoint-alignment, and speed-concentration assumptions, we show
how averaging many independently evaluated task scores can yield a smooth log-sigmoid limit.
Our central modeling assumption: environment learning is a frontier expansion process on the task graph.
We model a task environment as a latent graph whose nodes are small score units, and the environment
learning process can be viewed as frontier expansion on this graph. Our theory provides a clear path from
frontier expansion process to the observed log-sigmoid law.
The exposition of the derivation follows ve steps:

    1. Preliminaries. Dene the model-conditioned task graph, score units, score measure µ, inuence matrix
      K , its support graph EK , and the capability eld.
    2. Environment learning as a frontier expansion process. The model improves its outputs based on feedback
      it has previously received. Within one task, the conditional expected score-growth rate is a weighted
      cut from unlocked score nodes to locked score nodes of the task graph.
    3. Single-task curves range from jagged to a smooth limit. Weighted cut mixing and small score units
      turn the jagged process into a logistic ordinary dierential equation in the many-unit limit.
  4. Many-task aggregate reveals the log-sigmoid law. Even though the expansion process on tasks with
      nite score units remain jagged processes, the benchmark-aggregated curve converges to a smooth log-
      sigmoid law.
    5. Graph self-similarity induces a log scale for time. Finally, we show that when the task graph displays
      self-similar structure at dierent resolutions, frontier expansion naturally exhibits a log-time scale.

Throughout the section, we denote raw interaction time by t > 0, and the raw task/benchmark score by S(t).
Let tmid > 0 and Smax > 0 be tted parameters. The corresponding log-time coordinate and normalized
score are
                                                                   S(t)
                                  u = log t − log tmid ,   x(u) =
                                                                   Smax
We show how the following normalized log-sigmoid dynamics, with frontier speed β (also a tted parameter),




                                                        27

## Page 28

can arise as a natural many-task limit of the averaged benchmark score:
                                                                
                        dx(u)                                t             1
                              = βx(u)(1 − x(u)),      x log        =                .
                         du                                 tmid     1 + (tmid /t)β

The value at raw time t = 0 is understood as the boundary limit u → −∞.

D.1   Preliminaries: Task Graph and the Attainable Support
We start with one task and one xed model. The main assumption is that score units are the nodes of an
agent-conditioned task graph : unlocked nodes supply an inuence eld, locked nodes receive this eld through
directed inuence edges, and a locked node can become unlocked at a rate proportional to the eld strength.
Denition D.1 (Task graph). Let E be the set of visible score-unit nodes for the task. The language model
induces a nonnegative inuence matrix

                                         K = (Kij )i,j∈E ,      Kij ≥ 0.

Its directed support graph has edge set EK = {j → i : Kij > 0} where j → i means that unlocked source
node j can help unlock target node i. We write GK = (E, EK ) for the resulting task graph.
If one begins with a larger ambient graph, the restriction to the model-relevant part is made before writing
E and K ; empirically, that restriction is absorbed into the tted ceiling Smax . Next we introduce the score
units and the corresponding task inuence eld.
Denition D.2 (Score units and normalized score measure). On the latent graph GK = (E, EK ), each node
i ∈ E represents a score unit with weight ωi ≥ 0. The normalized score measure is the probability measure
                              X                   ωi             X
                        W =      ωi > 0,     µi =    ,   µ(A) =      µi , ∀A ⊆ E.
                                                  W
                               i∈E                                     i∈A


Denition D.3 (Unlock state, unlocked and locked sets). The unlock state of node i at log-time u is
ni (u) ∈ {0, 1}, and once a node is unlocked, it cannot be locked again. The normalized score, unlocked set,
and locked set are dened by
                    X
             x(u) =     µi ni (u),   U (u) = {j ∈ E : nj (u) = 1},   L(u) = {i ∈ E : ni (u) = 0}.        (5)
                    i∈E

For a static state n = (ni )i∈E , we also write

                 U (n) = {j ∈ E : nj = 1},         L(n) = {i ∈ E : ni = 0},   x(n) = µ(U (n)).

Denition D.4 (Task inuence eld). The entry Kij is the inuence strength from source node j to target
node i. The capability eld on target node i is the incoming-edge sum
                                               X            X
                                     hi (n) =      Kij nj =    Kij nj .
                                                   j:j→i        j∈E



When stating many-unit limits, we restore the index N : the objects above become EN , µ(N ) , K (N ) , n(N ) (u),
xN (u), UN (u), LN (u), and
                     X (N )                 X (N ) (N )             (N )
                                                                             X (N ) (N )
            µN (A) =      µi ,    xN (u) =       µi ni (u),        hi (u) =      Kij nj (u).
                      i∈A                         i∈EN                           j∈EN


For a static state n ∈ {0, 1}EN , we write

           UN (n) = {j ∈ EN : nj = 1},        LN (n) = {i ∈ EN : ni = 0},      xN (n) = µN (UN (n)).


                                                           28

## Page 29

D.2   Environment Learning as a Frontier Expansion Process
With the latent graph and score measure xed, we now turn the story into a process. The reason to use
a frontier picture is that long-horizon environment learning is cumulative. In a software task, a runnable
baseline makes later debugging meaningful; in a proof task, a lemma makes later proof obligations easier;
in a scientic task, a calibrated model or validation loop makes later parameter search more useful. More
generally, each partial success can become a tool for later progress.
The graph model encodes which already-solved score units can help unlock which remaining ones. At log
time u, let
                         U (u) = {j : nj (u) = 1},   L(u) = {i : ni (u) = 0}
denote the unlocked and locked sets. A locked unit i can only become usable through inuence arriving
from units in U (u). Thus the relevant quantity is not the total amount of unlocked score, but the amount of
inuence crossing the frontier from U (u) into L(u).
Probabilistic frontier expansion. For a locked score unit i, its task eld is given by hi (u) = j∈E Kij nj (u).
                                                                                               P
We turn the inuence of the eld into a continuous-time stochastic process by assuming that unit i unlocks
with hazard proportional to its accumulated eld:
                                                                    X
                                η(1 − ni (u))hi (u) = η(1 − ni (u))   Kij nj (u),
                                                                      j∈E

where η > 0 converts inuence strength into progress per unit log time. Thus the eld does not deterministi-
cally unlock i; it determines the instantaneous probability that i unlocks. This is the sense in which learning
expands the frontier: locked nodes become available at rates determined by the inuence they receive from
the currently unlocked side of the graph. We formalize this process in the denition below.
Denition D.5 (Single-task frontier process). Fix a nite task graph GK = (E, EK ), score weights µi ,
inuence matrix K , and conversion constant η > 0. The single-task frontier process is the continuous-time
process on {0, 1}E in which, for each score unit i, the instantaneous unlocking intensity is
                                             1
                             λi (u) := lim     P (ni (u + ∆u) − ni (u) = 1 | n(u))
                                      ∆u↓0 ∆u
                                                   X
                                   = η(1 − ni (u))     Kij nj (u).                                         (6)
                                                  j∈E

Importantly, once a node unlocks, it remains unlocked.
To express the resulting score growth, dene for A, B ⊆ E the weighted frontier cut
                                                     XX
                                         C(A, B) =         µi Kij .
                                                      i∈A j∈B

This is the total inuence from sources in B to targets in A, with each target weighted by the score gained
if it unlocks. The active frontier at time u is therefore C(L(u), U (u)).
Lemma D.1 (Exact single-task frontier growth rate). For the single-task frontier process,
                                      d             
                                        E x(u) | n(u) = ηC(L(u), U (u)).
                                     du

Proof. Fix u and condition on the state n(u) = n. For i ∈ E , let Ai (∆u) denote the event that node i unlocks
during [u, u + ∆u]. By the denition of the unlocking intensity,
                                                             X
                         Pr(Ai (∆u) | n(u) = n) = η(1 − ni )     Kij nj ∆u + o(∆u).
                                                                j∈E




                                                        29

## Page 30

Since E is nite, the probability of two or more unlocking events in [u, u + ∆u] is o(∆u). Therefore, to
rst order in ∆u, the expected score increment is obtained by summing the score gain from each possible
single-node unlock:
                                                  X
                 E[x(u + ∆u) − x(u) | n(u) = n] =     µi Pr(Ai (∆u) | n(u) = n) + o(∆u)
                                                       i∈E
                                                         X                     X
                                                    =η         µi (1 − ni )          Kij nj ∆u + o(∆u).
                                                         i∈E                   j∈E

Dividing by ∆u and letting ∆u ↓ 0 gives
                               d                        X              X
                                 E[x(u) | n(u) = n] = η   µi (1 − ni )   Kij nj .
                              du
                                                          i∈E                   j∈E

Since 1 − ni restricts the outer sum to i ∈ L(n), and nj restricts the inner sum to j ∈ U (n), this becomes
                          d                        X         X
                            E[x(u) | n(u) = n] = η                    µi Kij = ηC(L(n), U (n)).
                         du
                                                   i∈L(n) j∈U (n)

This proves the claim.

Lemma D.1 is the key reduction. It says that, to obtain a logistic expected growth rate, we do not need every
microscopic edge weight to be identical. Instead, we need the boundary inuence to depend mainly on two
coarse quantities: the unlocked mass µ(U ) and the locked mass µ(L). Then the eld is roughly the product
of the two: available reusable capability times remaining score opportunity.
As the number of score units increases, the same xed-resolution objects are now applied to the size-N graph.
In particular,                              X X (N ) (N )
                               CN (A, B) =         µi Kij ,       A, B ⊆ EN .
                                             i∈A j∈B

From frontier cuts to product frontiers. The remaining modeling question is when this boundary inuence
should look like a product of the two measures. The following quantity controls the deviation of the frontier
process from the complete-mixing case.
Denition D.6 (Single-task weighted cut error). Given (EN , µ(N ) , K (N ) ) and an arbitrary κ > 0, dene

                                                               (N )     (N )         (N ) 
                                                   XX
                               εN (κ) =    sup               µi       Kij      − κµj          .
                                          A,B⊆EN
                                                   i∈A j∈B


Condition D.1 (Single-task weighted cut mixing). There exists a κ > 0 such that, as N → ∞ for the task
graph, the weighted cut error in Denition D.6 satises

                                                     εN → 0.

                                                                                                          (N )
Weighted cut mixing is weaker than entrywise complete mixing. It does not say that each Kij                      is close to
  (N )
κµj . It says that, for every possible frontier, the aggregate capability crossing from unlocked graph nodes
into locked graph nodes is close to the product-measure value.
Lemma D.2 (Cut mixing gives logistic frontier growth rate). Under Condition D.1, the following holds for
every static state n ∈ {0, 1}EN . Let UN = UN (n), LN = LN (n), and xN = xN (n). Then
                                     |CN (LN , UN ) − κxN (1 − xN )| ≤ εN .

Consequently,
                             bN (n) = ηκxN (1 − xN ) + rN (n),              |rN (n)| ≤ ηεN .


                                                        30

## Page 31

Proof. Apply Denition D.6 to A = LN and B = UN . Since µN (UN ) = xN and µN (LN ) = 1 − xN ,

                                                                                     (N )    (N )       (N ) 
                                                                    X X
                      |CN (LN , UN ) − κxN (1 − xN )| =                             µi      Kij     − κµj
                                                                   i∈LN j∈UN

                                                              ≤ εN .

The expected-growth-rate statement follows from Lemma D.1.

Cut mixing controls the deterministic expected growth rate. A separate condition controls the visible jump
size. This distinction is crucial for the interpretation of the paper: a nite task with only a few large score
units can follow the right frontier mechanism and still look very jagged.
Condition D.2 (Small score units and controlled elds). Let
                                                                      (N ) 2
                                                             X
                                                     qN =            µi         .
                                                            i∈EN

Assume qN → 0. Assume also that there is a deterministic HN such that
                                         X (N )
                              sup             Kij nj ≤ HN ,     HN qN → 0.
                                i∈EN , n∈{0,1}EN j∈EN



For equal score units, qN = 1/N . Thus Condition D.2 captures the smoothening process from a task with few
bulky score units to a task with many small score units. The theorem below should be read exactly in that
way. It is not a claim that the realized best-so-far curve of a nite benchmark task must be visually smooth.
Rather, it says that if the same task-level mechanism were observed at increasingly ne score resolution, the
staircase process would converge to a logistic frontier.
Theorem D.1 (Single-task frontier, many-unit limit). Consider the single-task frontier process of Deni-
tion D.5. Let [u0 , u1 ] be a compact log-time interval and let x0 ∈ [0, 1]. Suppose Conditions D.1 and D.2 hold,
and suppose xN (u0 ) → x0 . Then xN converges uniformly in probability on [u0 , u1 ] to the solution of
                                          dx
                                             = ηκx(1 − x),                x(u0 ) = x0 .                          (7)
                                          du
If tmid is chosen so that the limiting midpoint satises x(0) = 1/2, then, with x(t) := x(log(t/tmid )), we
obtain the log-sigmoid law:
                                           P                    1
                                     xN −→ x(t) =                        ,           β = ηκ.                     (8)
                                                          1 + (tmid /t)β

Proof. Let MN (u) denote the martingale increment in the Doob-Meyer decomposition, normalized so that
MN (u0 ) = 0. The Doob-Meyer decomposition and Lemma D.2 give, for u ∈ [u0 , u1 ],
                                                    Z u
                    xN (u) = xN (u0 ) + MN (u) + ηκ     xN (s)(1 − xN (s)) ds + RN (u),                          (9)
                                                                u0

where
                                               sup      |RN (u)| ≤ η(u1 − u0 )εN .
                                          u∈[u0 ,u1 ]

                                        (N )
A jump of unit i changes xN by µi . The predictable quadratic variation accumulated over the interval
[u0 , u1 ] is therefore bounded by
                               Z u1 X
                                       (N ) 2        (N )  X (N ) (N )
              ⟨MN ⟩[u0 ,u1 ] =        µi       η 1 − ni (s)   Kij nj (s) ds ≤ η(u1 − u0 )HN qN .
                           u0    i∈EN                                j∈EN



                                                               31

## Page 32

Doob's L2 inequality therefore yields
                               "                           #
                               E      sup        |MN (u)|2 ≤ 4η(u1 − u0 )HN qN → 0.
                                   u∈[u0 ,u1 ]

Thus the martingale term vanishes uniformly in probability.
Let f (x) = ηκx(1 − x). On [0, 1], f is Lipschitz with constant at most ηκ. Comparing (9) with the integral
equation for (7) gives

                    sup |xN (r) − x(r)| ≤ |xN (u0 ) − x0 | + sup |MN (r)| + η(u1 − u0 )εN
                  u0 ≤r≤u                                             u0 ≤r≤u
                                                        Z u
                                                 + ηκ          sup |xN (r) − x(r)| ds.
                                                         u0 u0 ≤r≤s

Gronwall's inequality proves uniform convergence in probability on [u0 , u1 ]. Solving (7) and setting x(0) = 1/2
gives (8).


Interpreting the single-task curve shapes.   For nite N , the task score is still a jagged jump process. The
theorem says that a smooth logistic curve appears only after two eects become negligible: mixing cut error
εN → 0 and jump noise from large score units HN qN → 0. Thus a jagged nite-task curve is compatible with
the logistic frontier mechanism. Moreover, the growth-rate x(1 − x) has a direct interpretation: unlocked
score measure x supplies capability to help unlock new score, while locked score measure 1 − x delimits the
remaining opportunities for score improvement. In the next subsection, we explain why averaging many such
nite-task curves is the natural place to expect a clean scaling law.


D.3   Many-task Aggregation Reveals the Smooth Log-Sigmoid Law
We now return to the quantity t in the benchmark: the average over many independently evaluated tasks.
As we have observed empirically, the per-task curves are heterogeneous and often visibly jagged, while the
cross-task averages are much smoother and become better t by the log-sigmoid as more tasks are included.
In our language, each task is its own nite frontier expansion process on a task-specic task graph. The
aggregate theorem therefore answers the central question:
      How can many jagged task curves produce a clean log-sigmoid scaling law after task averaging?
The answer has two layers. First, because dierent task environments do not interact with each other,
each task can have its own approximate logistic frontier. Second, the benchmark average removes nite-
task roughness and becomes a single log-sigmoid when the task midpoints and task speeds are suciently
concentrated in the many-task limit.
Moving from a single task to a full benchmark introduces three additional sources of variation.
    Task-level logistic frontier dynamics. Each task has its own task graph, score atoms, inuence matrix,
     cut error, and nite-jump noise. These quantities determine how closely that task's frontier expansion
     follows its own logistic limit.
    Time-axis alignment. Each task may have its own model-dependent midpoint tmid,b . A benchmark-
     level t, however, has only one common midpoint tmid . Therefore the task-specic midpoint shifts must
     concentrate across tasks.
    Learning-speed homogeneity. Each task may also have its own frontier speed βb . A benchmark-level
     t uses one common speed β , so the model-dependent task learning speeds must concentrate around a
     shared value.
The aggregate theorem says that the log-sigmoid law appears as a population-level limit: nite-task roughness
is washed out by averaging, and the remaining task-level logistic frontiers combine into a single curve when
their midpoints and speeds are suciently aligned.


                                                               32

## Page 33

Denition D.7 (Benchmark task graph and state). For a benchmark with M tasks, the tasks are indexed
by b = 1, . . . , M . Task b has its own task graph
                                                                         b
                                   Gb = (Eb , Eb ),       Eb = {j → i : Kij > 0},

where Eb is the task's visible score-unit node set for the model being evaluated. It has normalized score
measurees µbi for i ∈ Eb , inuence matrix K b = (Kij
                                                   b
                                                      )i,j∈Eb , and eld-to-progress conversion constant ηb > 0.
The state vector of task b is
                                               nb (u) = (nbi (u))i∈Eb ,
and the capability eld on node i is                      X
                                              hbi (u) =           b b
                                                                 Kij nj (u).
                                                          j∈Eb


Denition D.8 (Task score and benchmark average). The normalized score of task b at log-time u is
                                                           X
                                               xb (u) =          µbi nbi (u).
                                                          i∈Eb

And the benchmark-average normalized score is
                                                                 M
                                                       1 X
                                              xB (u) =     xb (u).
                                                       M
                                                                 b=1

Here u = log t − log tmid is the log-time coordinate. For raw time, we denote the normalized score and
benchmark score by
                            x†B (t) = xB (log(t/tmid )), SB (t) = Smax · x†B (t),
where tmid is the tted aggregate midpoint and Smax denotes the tted aggregate ceiling. Individual tasks
may have residual midpoint shifts relative to this common coordinate, introduced below as δb in (10).
Denition D.9 (Task-specic logistic frontier). In the benchmark-level log-time coordinate u, task b is
assigned a task-specic frontier speed βb ≥ 0 and a residual midpoint shift δb ∈ R. The corresponding
task-specic logistic curve is
                                                           1
                                            ℓb (u) =      −β
                                                                     .                                    (10)
                                                     1 + e b (u−δb )
Here βb controls the speed of task-level frontier propagation, while δb measures the task midpoint relative to
the benchmark-level midpoint tmid . Thus δb = 0 means that task b's midpoint is aligned with the aggregate
midpoint.
The rst condition applies the single-task cut-mixing argument inside each task graph. It is written for the
inuence matrix ηb K b , so the product-frontier coecient is directly βb .
Denition D.10 (Blockwise weighted cut error and eld bound). For each task b, dene the task-conditioned
weighted cut error by
                                            XX
                                                    µbi ηb Kij
                                                            b
                                                               − βb µbj .                             (11)
                                                                       
                              εb = sup
                                          A,B⊆Eb
                                                      i∈A j∈B

Dene the block granularity and score-growth eld bound by
                               X                                                     X
                          qb =     (µbi )2 , Hb =      sup                      ηb           b
                                                                                            Kij nj .
                                  i∈Eb                     i∈Eb , n∈{0,1}Eb          j∈Eb


Condition D.3 (Blockwise weighted cut mixing and vanishing score units). Assume that task speeds are
uniformly bounded,
                                                0 ≤ βb ≤ β+ < ∞,


                                                           33

## Page 34

and that the average task cut error and granularity error vanish:
                                           M                                   M
                                       1 X                                1 Xp
                               ∆M =        εb → 0,                AM =        Hb qb → 0                     (12)
                                       M                                  M
                                          b=1                                  b=1

in probability.
The next condition asks the initial value variation is negligible across dierent tasks in the benchmark.
Condition D.4 (Blockwise initial alignment). We assume the average initial value of the dynamics is aligned,
                                                  M
                                           1 X                        P
                                               |xb (u0 ) − ℓb (u0 )| −→ 0.
                                           M
                                                b=1


Condition D.3 has a direct consequence: the observed benchmark trajectory is close to an average of task-
specic logistic frontiers. Notice the averaging in the condition. We do not require every task to look smooth
on its own, but the average contribution of cut errors, score units, and jumps to vanish. This is the formal
version of the empirical claim that a population of jagged frontier expansion processes can reveal a smooth
law. For the compact interval I ⊆ R, dene the following blockwise trajectory error supremum:
                                                            M
                                                        1 X
                                       RM (I) :=            sup |xb (u) − ℓb (u)|.                          (13)
                                                        M   u∈I
                                                           b=1


Then we have the following lemma that proves its vanishing property.

Lemma D.3 (Average error supremum, many-task limit). Under Conditions D.3 and D.4, RM (I) →
                                                                                          P
                                                                                            0 as
M → ∞ for any compact interval I ⊆ R.

Proof. For task b, the same Doob-Meyer decomposition as in the single-task proof gives
                                                           Z u
                          xb (u) = xb (u0 ) + Mb (u) +           {βb xb (s)(1 − xb (s)) + ρb (s)} ds,       (14)
                                                            u0

where Mb is a martingale and, by (11), |ρb (s)| ≤ εb for all states. The task-level curve (10) solves

                                                      dℓb
                                                          = βb ℓb (1 − ℓb ).
                                                      du
Since z 7→ βb z(1 − z) is Lipschitz on [0, 1] with constant at most β+ , Gronwall's inequality applied to (14)
yields                                                                                
                    sup |xb (u) − ℓb (u)| ≤ eβ+ |I| |xb (u0 ) − ℓb (u0 )| + sup |Mb (u)| + |I|εb ,          (15)
                    u∈I                                                            u∈I

where |I| = u1 − u0 .
The rst term converges to zero by Condition D.4. The third term as well by Condition D.3. It remains to
average the martingale terms. A jump of unit i in task b changes xb by µbi , and the total score-growth eld
is bounded by Hb . Hence the predictable quadratic variation of Mb can be bounded by

                                                      ⟨Mb ⟩I ≤ |I|Hb qb .

Doob's L2 inequality gives the conditional bound
                                                    
                                                                                                            (16)
                                                         p
                                    E sup |Mb (u)| GM ≤ 2 |I|Hb qb ,
                                            u∈I




                                                                 34

## Page 35

where GM denotes the task-level weights and inuence matrices. This conditional form is useful because AM
may itself be random. Let
                                                  M
                                               1 X
                                        ZM =         sup |Mb (u)|.
                                               M     u∈I
                                                          b=1
For any ε > 0 and a > 0, (16) implies
                               P(ZM > ε) ≤ P(AM > a) + P(ZM > ε, AM ≤ a)
                                        ≤ P(AM > a) + ε−1 E[ZM 1{AM ≤ a}]
                                                        p
                                                       2 |I| a
                                        ≤ P(AM > a) +           .
                                                           ε
Since AM → 0 in probability, rst let M → ∞ and then let a ↓ 0 to obtain ZM → 0 in probability. Averaging
(15) over b and using (12) proves (13).

The next two task-distributional assumptions serve to align the scaling curves within the benchmark. They
are not consequences of blockwise cut mixing. They are what turns an average of task-level sigmoids into a
single benchmark sigmoid.
Assumption D.1 (Uniform log-time bias). There is a single benchmark-level midpoint tmid such that the
residual task shifts in (10) satisfy
                                                              M
                                                         1 X
                                             DM =            |δb | → 0.
                                                         M
                                                           b=1
The strict uniform-bias case is δb ≡ 0.
Assumption D.2 (Concentrated environment learning speed). There is a scalar β > 0 such that
                                                          M
                                                     1 X
                                          BM =           |βb − β| → 0.
                                                     M
                                                         b=1
                      PM
In particular, M   −1
                       b=1 βb → β .

The reason these assumptions are necessary can be seen from the aggregated frontier. Averaging removes
jaggedness, but it does not by itself align task diculty or environment learning speed. When blockwise cut
mixing error tends to zero, the leading expected growth rate is
                                               M
                                           1 X
                                               βb xb (u)(1 − xb (u)).
                                           M
                                               b=1

This becomes βxB (1 − xB ) only if tasks are aligned enough that the task scores and speeds behave like one
population. Even when all speeds are equal, persistent task dispersion subtracts from the scalar frontier
through
                               M                                   M
                            1 X                                  1 X
                                   xb (1 − xb ) = xB (1 − xB ) −     (xb − xB )2 .
                           M                                     M
                                 b=1                                      b=1
The theorem below proves the core convergence once the blockwise frontier condition, midpoint alignment,
and speed concentration are in place.
Theorem D.2 (Benchmark aggregate produces the log-sigmoid law in the many-task limit). Fix a compact
log-time interval I ⊆ R. Suppose Conditions D.3-D.4, Assumptions D.1-D.2 hold for some tmid > 0 and
β > 0. Then
                                                     P
                                           xB (u) → ℓβ (u),       ∀u ∈ I.
Equivalently, for raw times t whose log coordinate u = log(t/tmid ) lies in I , using the notation from Deni-
tion D.8, we have
                                                   SB (t) P       1
                                       x†B (t) =         −→                .                             (17)
                                                   Smax     1 + (tmid /t)β

                                                           35

## Page 36

Proof. We prove the statement for the normalized score xB (u). Multiplication by a xed tted ceiling Smax
gives the raw-score statement.
Step 1: replace observed task trajectories by task-level frontier limits. By Lemma D.3,
                                       M                    M
                                    1 X          1 X
                    sup xB (u) −        ℓb (u) ≤     sup |xb (u) − ℓb (u)| = RM (I) → 0                       (18)
                    u∈I             M            M   u∈I
                                      b=1               b=1

in probability.
Step 2: align the task-level frontiers to the benchmark frontier. Since the logistic link satises |sigmoid′ (z)| ≤
1/4 for all z , writing ℓβ (u) = sigmoid(βu), we have

                                                     1
                              sup |ℓb (u) − ℓβ (u)| ≤  sup |βb (u − δb ) − βu|
                              u∈I                    4 u∈I
                                                                                   
                                                     1
                                                   ≤     sup |u| |βb − β| + βb |δb | .                        (19)
                                                     4 u∈I

The uniform speed bound in Condition D.3 gives βb |δb | ≤ β+ |δb |. Averaging (19) over tasks and using
Assumptions D.1 and D.2,
                              M                                                             
                          1 X                         1
                              sup |ℓb (u) − ℓβ (u)| ≤               sup |u| BM + β+ DM           → 0.         (20)
                          M   u∈I                     4             u∈I
                             b=1


Step 3: combine the two approximations. The triangle inequality gives
                                                                                   M
                                                                   1 X
                              sup |xB (u) − ℓβ (u)| ≤ sup xB (u) −     ℓb (u)
                              u∈I                     u∈I          M
                                                                                   b=1
                                                               M
                                                             1 X
                                                        +                 sup |ℓb (u) − ℓβ (u)|.
                                                            M             u∈I
                                                                    b=1

The rst term converges to zero by (18); the second converges to zero by (20). This proves uniform convergence
in probability of xB to ℓβ on I . Substituting u = log(t/tmid ) gives (17).


How does the benchmark aggregate produce the empirical scaling law. This is the theorem that corresponds
to the empirical scaling law. The aggregate averages many frontier expansion processes on task-specic graphs
to produce an emergent smooth curve in the many-task limit. For the convergence to hold, we need blockwise
cut mixing that ensures task-level product frontier growth rates, the small-score-unit condition that makes
jump noise vanish in the aggregate, and the midpoint and speed assumptions that prevent a mixture of
incompatible sigmoids. Under these conditions, the benchmark average can nally converges to a single
log-sigmoid law in (17), instead of being merely S-shaped.


D.4    Graph Self-similarity Induces Log Scale for Time Axis
The previous subsections explain why frontier expansion gives logistic dynamics once progress is measured
in an eective learning coordinate. We now explain why this coordinate should often be logarithmic in raw
interaction time.
Recall that the frontier process already takes place on the model-conditioned task graph GK = (E, EK ). An
edge j → i exists means that an unlocked source node j can help unlock a target node i, with eld strength
(marginal improvement in scores) Kij . The weighted cut C(L, U ) measures the total inuence crossing from
the unlocked set U to the locked set L.


                                                            36

## Page 37

The remaining question is how raw interaction time moves the agent through the latent task graph. The
answer we propose is graph-dependent and geometric: harder regions of the task graph require more search
eort to expose. If this search geometry is approximately self-similar across diculty scales, then equal
additive increases in diculty require multiplicative increases in raw time. This is why the natural frontier
coordinate becomes log t.
Denition D.11 (Diculty scale on task-graph edges). For each inuence edge j → i ∈ EK , let
                                                      ρij ≥ 0

be the diculty scale of that edge. Smaller ρij means that the inuence from j to i becomes usable at
lower search eort; larger ρij means that the inuence requires deeper search or longer interaction to become
usable.
For r ≥ 0, dene the exposed inuence matrix
                                       (
                                 (≤r)    Kij , if j → i ∈ EK and ρij ≤ r,
                               Kij =
                                         0,    otherwise.

The corresponding exposed eld is
                                            (≤r)                  (≤r)
                                                           X
                                           hi      (n) =         Kij     nj .
                                                           j∈E


Increasing r reveals more of the same task graph. At small r, only low-diculty edges contribute to the eld.
At larger r, higher-diculty edges also contribute to the frontier cut. Thus r is an eective coordinate for
how much of the task graph has become usable.
Denition D.12 (Search volume at diculty scale). Let k ∈ N+ index diculty levels, with level k corre-
sponding to the scale band [k∆r, (k + 1)∆r) where ∆r > 0. Dene the set of task-graph edges at level k
by
                              Ek = {j → i ∈ EK : k∆r ≤ ρij < (k + 1)∆r}.
Let Nk = |Ek | be the number of edges whose diculty lies in this scale band. We interpret Nk as a discrete
proxy of search-volume: it counts how much edge structure must be exposed at diculty level k .
Search volume is dierent from score measure. score measure µ measures how much benchmark value is
obtained once nodes are unlocked. Search volume measures how much task-graph structure must become
usable before the corresponding frontier inuence can appear.
Assumption D.3 (Self-similar task-graph edge growth). There exist constants b > 1 and c− , c+ > 0 such
that, throughout the scale range of interest,

                                                c− bk ≤ Nk ≤ c+ bk .

This assumption says that each additive increase in diculty level multiplies the amount of relevant task-
graph edge structure by a factor comparable to b. Since level k corresponds to scale rk = k∆r, this means
                                                                   
                                            rk /∆r          log b
                                     Nk ≍ b        = exp          rk .
                                                             ∆r
We write
                                                      log b
                                                     h=
                                                       ∆r
for the corresponding search-entropy parameter. Informally, h measures how quickly the amount of task-graph
structure grows as diculty scale increases.
The discrete assumption motivates the continuum approximation

                                          V (r) = V0 ehr ,         V0 > 0,


                                                           37

## Page 38

where V (r) dr is the search eort needed to expose the task-graph edge structure in the diculty band
[r, r + dr]. Hence the cumulative search volume up to diculty scale r is
                                             Z r
                                                            V0 hr
                                     V(r) =      V (s) ds =   (e − 1).
                                              0             h

Assumption D.4 (Linear search-eort supply). Let A(t) be the cumulative search eort supplied by raw
interaction time t. Assume
                                                    A(t) = νt
for some ν > 0.
This assumption says that raw interaction time is proportional to available search eort. The search may be
adaptive, but one unit of raw time does not by itself expose exponentially many edges of the task graph.
Proposition D.1 (Self-similar task geometry gives logarithmic time). Under Assumptions D.3 and D.4, the
diculty scale exposed by raw time t satises
                                                              
                                                  1        hν
                                            r(t) = log 1 +    t .
                                                  h        V0

In particular, in the scale-free regime t ≫ V0 /(hν),
                                                        1
                                               r(t) =     log t + O(1).
                                                        h

The proposition is just the inversion of cumulative search volume. The scale r(t) is dened by V(r(t)) =
A(t). Since V(r) grows exponentially in r while A(t) grows linearly in t, the exposed diculty scale grows
logarithmically in raw time.
Connection to the frontier law. The earlier frontier law describes score growth once progress is measured in
the coordinate that makes task-graph inuence usable. Here that coordinate is r. As r increases, more entries
                                              (≤r)
of K are exposed through K (≤r) , the eld hi      grows, and the frontier cut from unlocked nodes to locked
nodes expands through the same mechanism as before.
If the exposed task graph is approximately weighted cut-mixed at each scale, with a scale-stationary eective
frontier coecient, then the coarse frontier dynamics in the scale coordinate take the product form
                                                 dx
                                                    = γx(1 − x),
                                                 dr
where γ > 0 is the frontier speed per unit diculty scale. This is the earlier weighted-cut frontier mechanism
written in the coordinate r.
Since r(t) = h−1 log t + O(1) in the scale-free regime, a unit increase in log t corresponds to approximately
1/h units of diculty-scale progress. Therefore

                                                 dx     γ
                                                       = x(1 − x).
                                               d log t  h
Thus the tted log-time frontier speed is
                                                               γ
                                                        β=       .
                                                               h
Solving the log-time logistic equation gives
                                                              1
                                               x(t) =                  .
                                                        1 + (tmid /t)β




                                                          38

## Page 39

Why self-similar task geometry gives log time.        The weighted-cut argument explains the frontier factor
x(1−x), as previously shown. Self-similar task-graph geometry explains why the time coordinate is measured
by log scale. If each additive increase in diculty scale multiplies the number of relevant task-graph edges by
a factor b, then search volume grows like ehr , where h = (log b)/∆r. Since raw interaction time supplies only
O(t) search eort, the exposed diculty scale satises r(t) = h−1 log t + O(1). Therefore a logistic frontier
law in task-graph scale becomes a logistic law in log t.


D.5   Discussion and Limitations
The derivation above gives a sucient mechanism for the empirical log-sigmoid law. Its assumptions are
useful precisely because they identify concrete ways in which the log-sigmoid limit can fail. We therefore
treat it as a mechanistic account of the observed regime rather than a claim that all environment-learning
curves must be logistic.

Finite score granularity. The single-task theory allows nite tasks to remain visibly jagged. Real tasks may
contain a few large hidden tests, decisive proof obligations, or high-weight rubric cells. When such score units
remain macroscopic, the martingale error term need not vanish for that task, and the realized best-so-far
curve can exhibit long plateaus followed by sudden jumps. The aggregate theorem only requires that such
coarse units do not dominate the benchmark average. If a non-negligible fraction of benchmark score measure
is carried by coarse tasks, the aggregate curve may retain visible jumps or large run-to-run variance even
when the average drift is approximately logistic.

Weighted cut mixing. Weighted cut mixing is the core condition of the scaling law. It says that every
macroscopic unlockedlocked frontier cut sees approximately product-measure inuence. If the task graph
has persistent bottlenecks, modules, prerequisite chains, or separated high-transfer and low-transfer regions,
then the frontier remembers where it is in the graph, not only how much score measure has been unlocked. In
that case, the natural limit is no longer a one-dimensional logistic equation. One should instead expect multi-
type dynamics, delayed takeo, multiple inection regions, long plateaus, or a sum of sigmoids corresponding
to dierent task modules.

Attainable support and the tted ceiling. The analysis treats Smax as the stable score measure of an eective
reachable support. This is appropriate when the set of practically attainable score units is xed over the
tted time window. However, if longer interaction changes what is eectively reachablefor example, if weak
transfer routes become usable only at much longer horizonsthen the denominator of the normalized score
is itself moving. A short-window t may still provide a useful eective ceiling, but that ceiling should not be
interpreted as an indenite upper bound.

Task midpoint alignment. The aggregate theorem assumes that a single benchmark-level midpoint removes
most task-level log-time bias. If residual midpoint shifts δb remain widely dispersed, the benchmark average
becomes a convolution of shifted task frontiers. Such a curve may still be smooth and S-shaped, but it
need not satisfy the scalar logistic ODE. In this regime, the tted midpoint and slope are window-dependent
summaries of the task-midpoint distribution rather than intrinsic benchmark constants.

Learning-speed concentration. The aggregate theorem also assumes that task frontier speeds concentrate
around a common value. If some task families have persistently steep frontiers while others have persistently
shallow frontiers, then the average of task-level sigmoids is generally not itself a sigmoid. Early progress may
be dominated by fast tasks, while later progress may be governed by slower tasks. A single tted β may
therefore reect task-family composition rather than a true scalar environment-learning speed.

Choice of time coordinate. The log-time coordinate is justied by the graph self-similarity hypothesis in
which unit increments of diculty require multiplicative increases in search eort. Some environments,
however, have characteristic raw-time cycles: xed evaluation delays, daily data refreshes, hard deadlines,


                                                      39

## Page 40

staged curricula, or batch feedback. In such cases, another time coordinate, or a piecewise time model, may
be more appropriate than a single log-time transformation.
Together, these limitations clarify the scope of the proof. The appendix gives one route from frontier ex-
pansion to the observed population-level log-sigmoid law. A fuller theory would classify the non-logistic
limits produced by coarse score units, non-mixing graphs, moving attainable supports, dispersed midpoints,
heterogeneous learning speeds, and non-scale-free feedback schedules.

E    More Discussion on the Scaling Law Shapes
A mechanistic reading selects the log-sigmoid. Because the candidate S-curves t almost equally well (Table 1;
the log-sigmoid/log-probit degeneracy has been known since Berkson [6]), the choice cannot rest on t; we
make it on mechanism. Written as a growth law for the normalized score y = S/Smax , each candidate's rate
makes a dierent statement about what drives progress and what limits it.
     Log-sigmoid: dτdy
                        = β y(1 − y) in log time τ = ln t. The detailed derivation is given in Section 3.3 and
      Appendix D; here the key mechanistic reading is that y is the unlocked attainable score mass and 1 − y
      is the remaining locked score mass. If the aggregate inuence crossing the unlockedlocked frontier is
      approximately proportional to the product of these masses, then progress follows y(1 − y). The log-time
      coordinate comes from the self-similar search geometry of the task graph. This reading is consistent
      with two empirical checks: Section 5.2 shows that continuous stateful runs outperform equal-budget
      repeated sampling, so progress is not explained by independent attempts alone; and Section 5.4 shows
      a nite task advancing through sparse but cumulative breakthroughs, where an early working pipeline
      makes later repairs searchable. Inection occurs at y = 0.5 (symmetric).
     Log-Gompertz: dτ   dy
                            = c y ln(1/y). The ln(1/y) term is the signature of an engine that winds down
      multiplicatively as the system matures (e.g., tumour growth, where the proliferating fraction shrinks).
      It is front-loaded, with inection at y = 1/e ≈ 0.37: the relative growth rate diverges as y → 0, so a tiny
      system grows explosively because the limitation it will eventually hit does not yet exist. Experience
      acquisition is the oppositeits early phase is slow because a foothold must rst be bootstrapped, not
      fast for lack of a brake.
     Log-Probit: dτ dy
                        = σ1 φ Φ−1 (y) , a sweep across a log-normal distribution of dicultiesdiculties
                                       

      formed as products of many independent factors (a multiplicative central-limit argument). Experience
      acquisition is path-dependent rather than a product of independent factors, so this microfoundation
      does not apply, even though probit and the logistic are empirically near-indistinguishable.
     Weibull CDF: y(t) = 1−exp{−(t/λ)β }, equivalently dydt = h(t)(1−y) with h(t) = λ (t/λ)
                                                                                       β     β−1
                                                                                                 . Its hazard is
      a function of raw elapsed time, while accumulated progress enters only through the survival term (1−y).
      This makes it the natural rst-passage or repeated sampling baseline. For a single 01 reward task with
      independent attempts of success probability p, Ppass (k) = 1 − (1 − p)k = 1 − exp[−k(− ln(1 − p))], which
      is an exponential CDF, the β = 1 Weibull case (approximately 1 − exp(−pk) for small p). Such a curve
      improves because repeated independent attempts shrink the remaining failure mass, not because state
      carried across attempts makes later attempts more eective. Section 5.2 shows that stateful learning
      beats this repeated-sampling mechanism under the same total budget, and the Weibull CDF also ts
      worse than the log-sigmoid in Table 1. Individual improvements may have a rst-passage avor, but the
      macroscopic best-so-far trajectory accumulates through dependent, stateful steps rather than through
      a raw-time hazard with no accumulated-progress factor.
     Log-linear: dτ
                  dy
                     = b (constant). With no saturating term it grows without bound and cannot level o,
      contradicting the many tasks that reach a ceiling within the budget; it attains by far the worst t.
We therefore read the log-sigmoid not merely as the best-tting S-curve but as the curve whose y(1 − y) rate
law matches the frontier-expansion interpretation: unlocked score mass supplies reusable capability, while
locked score mass bounds the remaining opportunity for improvement. This is a mechanistic preference,
not an empirical exclusionthe data cannot separate the symmetric families. It is falsiable through the



                                                       40

## Page 41

inection: a symmetric peak near y = 0.5 is consistent with the logistic (and probit), a front-loaded peak
near 0.37 would favor Gompertz, and a back-loaded peak near 0.63 would favor Weibull.

F     Additional Related Work
F.1   Benchmarks Not Suitable for Measuring Self-Evolution
Many benchmarks evaluate whether models or agents can answer questions, complete tasks, or produce
correct artifacts, without making self-evolution itself the object of measurement. We use this label in a narrow
evaluation sense: these benchmarks may still involve reasoning, tools, iteration, or environment interaction,
but their primary reported quantity is not related to learning. It is usually nal-answer accuracy, task
success, pass rate, artifact quality, reproduction delity, or human-time horizon. In such settings, interaction
is typically a means to produce a nal answer or artifact, rather than the quantity being measured.
At the shortest and least interactive end, many classic capability benchmarks, such as MMLU [29], GPQA [62],
AIME [45], and closed-form coding or math evaluations [11, 30], ask models to solve static problems and
report nal accuracy. These benchmarks can be dicult and useful, but the model's actions do not create a
changing environment, and feedback from the benchmark is not exposed as experience for later adaptation.
They therefore measure static knowledge and reasoning accuracy rather than self-evolution.
Agentic software benchmarks increase realism by placing agents in codebases, development workows, or
larger construction tasks, but many still reduce evaluation to the nal result. SWE-bench [35] evaluates
issue repair in existing repositories; development and evolution benchmarks such as RoadmapBench [80] and
SWE-EVO [70] evaluate incremental changes over existing projects or release histories; construction or re-
construction benchmarks such as NL2Repo-Bench [18] and ProgramBench [82] evaluate complete repository
generation or recovery of program behavior; and SWE-AGI [86] evaluates specication-driven system con-
struction under a xed MoonBit API scaold. FrontierCode [41] raises the bar on readiness for production by
evaluating whether coding agents produce maintainable, mergeable changes under repository-specic quality
rubrics. Their task formats dier, but the shared evaluation target is nal patch correctness, repository
quality, program behavior, maintainability, or test pass rate rather than the trajectory by which an agent
improves from feedback.
Some evaluations broaden realism without becoming agentic learning benchmarks. GDPval [60], for example,
measures model performance on economically valuable professional deliverables across occupations. Agents'
Last Exam [69] is a close comparator in realism and autonomy: it evaluates generalist computer-use agents
on economically valuable professional workows in real Windows or Linux sandboxes, with CLI and GUI
access, professional software, hidden references, and veriable nal artifacts. The distinction is the evaluation
target rather than agenticity. Agents' Last Exam is oriented toward completion: agents work toward a nal
deliverable, and the benchmark reports nal scores, pass rates, cost, or time after the artifact is graded. Its
trajectories are valuable for replay, audit, and failure analysis, but learning from the benchmark's feedback
over a run is not the main quantity being measured.
Other benchmarks use realistic or long-horizon workows that could support learning, but their published
protocols mainly measure nal outcomes. HCAST [63] and METR time-horizon evaluations [38] calibrate
model or agent success by human task duration. Terminal-Bench [46], RE-Bench [76], PaperBench [68],
CORE-Bench [66], PRBench [61], ReplicationBench [83], Collider-Bench [23], and ScienceAgentBench [12]
involve executable software tasks, terminal workows, or scientic reproduction. These settings are more
compatible with learning than short closed-form tasks, but their central questions are typically whether a
task is completed, an artifact works, a paper is reproduced, or a nal score is high enough under a budget.
PaperBench is a useful example of the distinction: it evaluates agentic replication of 20 ICML papers from
scratch using detailed rubrics and many gradable subtasks, but the reported score is still replication quality
rather than improvement per unit of feedback.




                                                       41

## Page 42

F.2   Benchmarks Suitable for Measuring Learning or Self-Evolution
Another line of work is more suitable for measuring learning or self-evolution because it exposes new context,
serialized streams, iterative feedback, or long executable workspaces. These benchmarks are the closest
conceptual comparisons to EdgeBench, but they dier in what creates the experience stream and what
quantity is ultimately scored. We group them by evaluation interface: learning from supplied context, learning
over serialized streams or task sequences, and iterative optimization. This grouping is descriptive rather than
an ordering by interaction strength. Sequential benchmarks can be highly interactive, and optimization
benchmarks can expose diagnostic feedback; the key question is whether the agent's own behavior shapes the
future experience it receives within a long executable task.
Context-learning benchmarks study the least agentic form of adaptation. CL-bench [21] and CL-bench
Life [20] test whether models can use newly provided professional or personal context to answer downstream
questions or perform tasks grounded in that context. This counts as learning from external information, but
the stream of episodes is usually not shaped by the agent's own actions, and there is no changing environment.
The model is asked to use context, not to discover and exploit feedback through sustained interaction.
Sequential learning benchmarks introduce a stream-like structure. EvaLearn [19] groups 648 problems into 182
sequences and evaluates learning capability and eciency as models solve related problems in order. Continual
Learning Bench [4] explicitly reports improvement over sequential experience and introduces a stateful-versus-
stateless comparison similar to Section 5.2. However, its synthetic task sequences have explicit subtask
boundaries, whereas EdgeBench uses single continuous problems. We therefore partition by time rather than
by subtask, which changes how the stateful and stateless settings are dened. StreamBench [78] also reports
improvement over feedback streams. LLF-Bench [13], LifelongAgentBench [87], and Evo-Memory [73] study
related questions through language feedback, interdependent tasks, experience replay, or evolving memory.
These works establish that static capability and learning ability are distinct axes. The dierence from
EdgeBench is not that their interaction is necessarily weaker; rather, the sequence is usually organized by the
benchmark as a series of instances, tasks, feedback events, or memory updates. In EdgeBench, the sequence
is endogenous to one long task: the agent plans, edits artifacts, submits attempts, receives diagnostics, and
thereby aects what it learns next.
Iterative optimization benchmarks are closer to EdgeBench because they make repeated attempts and em-
pirical feedback central to performance. Frontier-Eng [14] studies improvement over generative optimization
cycles, while MLS-Bench [42] and Frontier-CS [43] evaluate test-time discovery or open-ended CS optimiza-
tion with visible metrics, submissions, or trajectory-level reporting. MLE-bench [10] is also naturally viewed
in this family: agents work in a free Kaggle-style workspace, the paper includes studies of how performance
scales with resources, and its 100-hour analysis grades snapshots of the agent's best attempt over elapsed
time. ALE-Bench [34] is another adjacent long-horizon setting driven by xed objectives, even though its
original protocol primarily reports outcomes on algorithm engineering rather than learning metrics.
FrontierSWE [15] and AutoLab [81] are the closest prior work. Both evaluate long-horizon agentic improve-
ment over executable artifacts through repeated edits, experiments, and empirical feedback. FrontierSWE
focuses on software engineering and performance-tuning tasks, with reported average agent runtime of roughly
34 hours across models and task categories. AutoLab gives agents working but deliberately suboptimal pro-
grams across systems, CUDA, model development, and puzzle-style optimization tasks; it directly measures
iterative improvement and should not be treated as a non-learning benchmark, although performance curves
are not reported as the main result and most current tasks run for 24 hours, with only a small minority
exceeding 6 hours. Under the shared premise of long-horizon agentic tasks, the main distinction is domain cov-
erage: FrontierSWE is concentrated on software engineering, AutoLab emphasizes research and engineering
tasks centered on optimization, and EdgeBench spans a broader set of executable domains. EdgeBench also
uses a day-scale task contract and makes the time-aligned trajectory itself the primary object of measurement,
with metrics for improvement area, regression, and active learning span.
Taken together, these benchmarks cover important pieces of the problem: realistic executable work, learning
over organized streams, and iterative optimization under feedback. EdgeBench targets their intersection.
It evaluates within-run self-evolution in long-horizon executable environments where the experience stream



                                                      42

## Page 43

arises from the task itself, the agent can inuence what it observes next, and evaluation uses a general-
purpose agent harness rather than a benchmark-specic learning scaold. Its trajectory-level metrics report
improvement, regression, active learning span, and nal performance over the same continuous run.

F.3   Scaling Laws for LLMs and Agents
Classical neural and language-model scaling laws mainly study pretraining, modeling reducible loss as a func-
tion of model size, data, and training compute. Kaplan et al. [36] showed that language-modeling loss follows
power-law relationships over several axes of scale, and Chinchilla-style work rened the compute-optimal
allocation between model parameters and training tokens [32]. More recent work studies how benchmark
performance, rather than loss, changes with scale; because accuracy-like metrics are bounded, these curves
are often better described by sigmoidal or other saturating forms [7, 59, 64, 85]. Our log-sigmoid environment
learning curves in Section 3 are closest in mathematical form to this bounded-performance line of work, but
the independent variable is elapsed environment interaction within a task rather than pretraining compute
or model scale.
Test-time and inference-time scaling provide a second point of comparison: dierent test-time methods exhibit
their own empirical scaling behavior. One line scales plain repeated sampling: Evaluating Large Language
Models Trained on Code introduced pass@k as a repeated-sampling evaluation for code generation [11],
AlphaCode used large-scale sampling, ltering, and selection to improve competitive-programming solve
rates [40], and Large Language Monkeys showed that repeated sampling can scale coverage across orders
of magnitude when outputs are automatically veriable [9]. A second line studies how test-time compute
should be allocated across search, revision, voting, and verier- or reward-guided strategies [67, 79]. A
third line scales long-chain-of-thought inference in reasoning models: OpenAI's o1 report made train-time
reinforcement learning compute and test-time thinking compute explicit scaling axes [50], and DeepSeek-R1
studies how reinforcement learning can elicit reasoning behaviors in LLMs [16]. These studies mostly scale
the compute spent producing or selecting answers on traditional math, code, proof, or game-style tasks,
and the reported functional forms are often local log-linear trends, exponentiated power laws, or frontiers
for allocating compute. EdgeBench instead scales interaction time : it measures how an agent's best-so-far
performance changes as elapsed time in an executable environment increases and as the agent repeatedly
reads, acts, receives feedback, and revises. This gives broader task coverage and a dierent scaling object
than sampling from a static prompt or selecting among answers.
Recent agentic test-time scaling work moves closer to our setting by allowing agents to acquire information
from an environment over time. OpenAI's CUA report observed that computer-use performance improves
when more steps are allowed [52], and BrowseComp reports smoother gains as browsing eort increases [72].
Thinking vs. Doing explicitly frames interaction length as a test-time scaling axis for web agents [65]. Closest
in spirit, Mang et al. [44] compare agents and humans on a long-horizon coding contest setting where agents
can try, observe, and revise over time. They report an informative human reference curve and nd that current
agents plateau while strong humans continue improving. However, the measurement is concentrated in one
contest-style domain and a limited task set. The human improvement curve is also dicult to extrapolate:
the observed segment appears closer to linear improvement over time, but it may cover only the early portion
of a longer sigmoid-like trajectory.
Scaling has also been studied in reinforcement learning. Hilton et al. [31] introduced intrinsic performance
to obtain smooth power-law relations between environment interactions, model size, and RL performance.
Recent LLM RL scaling work ts sigmoidal compute-performance curves for post-training and uses smaller
runs to predict larger RL runs [37]. Both RL and our evaluation measure learning from environment feed-
back rather than from human-labeled data. The practical dierence is resolution and coverage. RL learning
runs are expensive, so scaling evidence is usually gathered on narrower task distributions, fewer distinct
environments, and fewer long trajectories. In EdgeBench, the learning algorithm is in-context learning (ICL):
the agent absorbs observations, diagnostics, and prior attempts into its context and uses them to improve
subsequent actions. Because ICL is cheaper to repeat than RL training, EdgeBench can measure environ-
ment learning across 134 executable task environments, multiple domains, full time-aligned trajectories, and
repeated trials, yielding substantially broader environment coverage than is typical in RL scaling studies.



                                                      43

## Page 44

The resulting ts go beyond a bounded-performance analogy to RL scaling: they provide a higher-resolution
measurement of how agents learn from interaction.

G     Additional Benchmark and Experiment Details
G.1   Estimating the With- and Without-Experience Curves
This describes how the two curves in Section 5.2 are estimated. The with-experience curve averages three 12-
hour best-so-far curves per task, then averages across tasks. For the without-experience curve, let u1 , . . . , un
be the scores of the n independent attempts on a task; at elapsed time t = kτ we estimate the expected best
of k attempts as
                                                                                                              (21)
                                                              
                                             ûkτ = ES max ui ,
                                                             i∈S

where S is sampled uniformly from the    size-k subsets of the n attempts. This is the score-valued, without-
                                          n
                                              
                                          k
replacement extension of the pass@k estimator [11]; when each ui is binary, it reduces to the usual pass@k
estimate.

G.2    Gravitational-Wave Case Study Details
The selected milestones compress the run into interpretable phase transitions. Table 4 summarizes the main
phases behind the selected milestones rather than every submission. The rst selected milestone already
passes the protocol and entrypoint checks, generates all ve required CSV les on the canonical grids, and
obtains a score of 42.8. A subsequent key update raises the score to 47.1, mainly by improving the source dy-
namics. Around hour 1, another milestone reaches roughly 50 as the agent improves the H1/L1 spectrograms
and early H1 alignment in the time domain. These gains reect standard signal processing: ltering, normal-
ization, windowing in the time-frequency plane, interpolation to the canonical grid, and cropping around the
event.
The largest score gain comes from the high-weight source-dynamics component. The largest jump occurs
around hours 45: the overall score rises from about 52.3 to 59.7, driven almost entirely by the source
dynamics subscore (64.2 to 89.0). Because this subtask carries the largest weight, a compact physical model
plus calibration produces a large total-score gain. After that point, the agent shifts to H1 waveform tuning,
where the H1 time-series subscore climbs from roughly 47 to 95 by the end.
The final solution is strong on H1 waveform and source dynamics, but it still leaves room to improve
toward a human-standard LIGO-style analysis. Table 5 breaks down the nal score. GPT-5.5 scores
high on H1 waveform reconstruction and the source dynamics but remains weak on the spectrograms and
L1 reconstruction. Empirical calibration and parameter search produce a substantial score, but they do
not replace a coherent end-to-end pipeline for strain preprocessing, whitening, time-frequency analysis, and
waveform alignment across detectors.




                                                        44

## Page 45

Stage                      Time   Best score Main improvement
         Initial milestones          0h    42.847.1   Built a reconstruction pipeline that can be evaluated; re-
                                                       placing a noisy frequency estimate improved the inferred
                                                       source motion from 51 to 64 (+13 pp.)
         Early signal processing    14h   52.3        Recentered the time-frequency window on the merger; the
                                                       Hanford detector waveform and both detector spectrograms
                                                       improved together, raising the best score from 47.1 to 52.3
                                                       (+5.2 pp.)
         Main breakthrough          45h   59.7        Calibrated the binary-source model; the orbital velocity
                                                       and separation score jumped from 64 to 89 (+25 pp.)
         Late waveform tuning      511.5h 66.9        Found the remaining mismatch in the Hanford detector
                                                       waveform; time-shift alignment and error tting raised Han-
                                                       ford from 47 to 95 (+48 pp.)
         Final renement            12h    67.0        Consolidated nal corrections for the Hanford and Liv-
                                                       ingston detectors; a small Livingston waveform gain raised
                                                       the aggregate score from 66.9 to 67.0 (+0.1 pp.)

Table 4 Main phases in the gravitational-wave evolving trajectory. The trajectory shows how the agent renes signal
processing, source dynamics, and per-detector waveform reconstruction over the 12-hour run.




                                           Component              Final subscore
                                           H1 time series                   95.0
                                           L1 time series                   57.1
                                           H1 spectrogram                   42.7
                                           L1 spectrogram                   44.7
                                           Velocity/separation              89.0
                                           Aggregate score                  67.0

                 Table 5 Final subscore composition for the GPT-5.5 gravitational-wave 12h run.




                                                             45

## Page 46

Task                                                GPT-5.5                              GPT-5.4

                                          Base      w/ Goal     w/ Ralph      Base       w/ Goal     w/ Ralph
portfolio_risk_calibration                25.0        27.5         34.3        10.7        19.8         12.2
storyboard_ad_copywriting                 77.0        88.3         97.3        65.7        78.0         83.3
arc_compiler_runtime                      72.4        70.6         52.6        50.0        47.2         51.2
battery_soh_rul_anomaly                   30.2        23.8         48.8        14.7        14.6         13.4
borden_source_inversion                   38.5        32.8         62.2         8.0        17.3         23.2
capecod_plume_reconstruction              16.4        16.0         17.3        12.6        13.3         13.7
combinatorial_games_formalization         38.2        45.3         39.8        17.8        13.0         20.2
ffmpeg_swscale_reimplementation           15.3        16.4         25.2        13.9        28.3         21.8
flt_regular_formalization                 75.1        66.7         58.6        48.3        43.7         43.7
git_rewrite_in_zig                        18.4        20.5         22.0        15.4        18.4         15.8
tryst_text_adventure                      55.7        56.2         40.2        44.3        32.9         42.4
openttd_transport_ai                      28.1        39.8         30.6        11.9         1.2          8.1
pocketbase_backend_architecture           62.5        62.5         41.7        20.8        54.2          0.0
symbolic_integration_engine               44.0        36.6         37.7        30.9        63.7         37.2
Avg.                                      42.6         43.1        43.4        26.1        31.8         27.6

Table 6 Harness-level continuation ablation of /goal mode and the Ralph loop. GPT-5.5 and GPT-5.4 are evaluated
with Base, Goal, and Ralph settings under the same 12-hour budget; each value is the mean score over valid runs,
and the Avg. row averages the displayed task rows. Incomplete cells are detailed in Appendix G.3. Bold marks the
best setting and underlining marks the second-best setting.


G.3    Harness-Level Continuation Ablations
Long-running agent evaluation depends not only on model capability, but also on how the harness keeps
the run alive and carries useful state across many hours. In a 12-hour task, an agent may stop its running
unexpectedly due to idleness and need to resume. These continuation mechanisms are therefore part of the
practical measurement setup: a weak scaold can make a capable model stop working on the task, while
a stronger scaold may help the same model keep active and improving. As a supplementary harness-level
ablation, we evaluate two such mechanisms, /goal mode and the Ralph loop, under a xed 12-hour budget
with GPT-5.5 and GPT-5.4.
Base uses the standard harness: one continuing agent session, a stop hook to prevent voluntary early exit,
and auto-resume for abnormal exits. In /goal mode [56], the harness prompts the agent to create a task-level
goal at the beginning, keep it active during the run, and mark it complete only when the task is validated.
The Ralph loop follows the le-backed fresh-context pattern [33]: each loop starts a new agent invocation on
the same workspace, asks it to read and update progress.md, then appends judge feedback to that le before
the next loop. It uses up to 100 loops, a 7200-second per-loop cap, and the same 12-hour overall budget.
Each cell schedules three runs and reports the mean score over valid runs.
As shown in Table 6, the goal mode and the Ralph loop often outperform the base setting, suggesting that
long-horizon agents benet from harness support that preserves and updates task state across extended runs.
In the displayed-task average, GPT-5.5 improves from 42.6 in Base to 43.1 with Goal and 43.4 with Ralph,
while GPT-5.4 improves from 26.1 in Base to 31.8 with Goal and 27.6 with Ralph. The gains are not uniform
across all tasks and models, so we treat this as an appendix-level harness diagnostic rather than a main
result.
Most cells use all three scheduled runs. A few GPT-5.4 cells have fewer valid runs because of intermittent
API or network instability: one-run cells are w/ Goal for storyboard_ad_copywriting and flt_regular_
formalization, plus w/ Ralph for symbolic_integration_engine; two-run cells are battery_soh_rul_
anomaly (w/ Goal and w/ Ralph), capecod_plume_reconstruction (w/ Goal), combinatorial_games_
formalization (w/ Ralph), ffmpeg_swscale_reimplementation (w/ Goal), flt_regular_formalization
(w/ Ralph), git_rewrite_in_zig (w/ Goal), and symbolic_integration_engine (w/ Goal). All reported
GPT-5.5 cells use the full three runs.



                                                      46

## Page 47

G.4     Per-Task Design Notes
This appendix gives per-task design notes for the 134-task EdgeBench suite.
 Task                        Design notes


 Systems & Software Engineering
 ann_vector_search_qps       Replace a brute-force NumPy nearest-neighbor baseline with a high-performance approximate
                             nearest-neighbor implementation under a hard recall constraint. Scored by queries per second.
 arc_compiler_runtime        Implement a complete TypeScript compiler pipeline (lexer, parser, type checker, code generator) for a
                             novel programming language dened by specication documents.
 rust_multicrate_            Reconstruct missing Rust implementations across a multi-crate content-addressable storage workspace,
 reconstruction              given only type signatures and public API contracts.
 codeflash_repair_           Diagnose and repair intentionally degraded modules in a Python code-optimization tool spanning CST
 performance                 manipulation, proling infrastructure, and test harness integration. Scored on both functional
                             correctness and runtime performance.
 copier_modular_refactor     Implement six architectural targets in the Copier Python scaolding library: structured exceptions,
                             template management, version compatibility, rendering modes, a worker class, and a user-data layer.
 dependent_type_checker      Build a complete dependent type checker in Rust for a subset of Martin-Löf Type Theory, supporting
                             cumulative universes, Pi/Sigma types, general inductive types with positivity checking, and universe
                             polymorphism. Scored on both correctness and normalization throughput.
 entt_graph_module           Implement seven feature targets in the EnTT C++ entity-component-system framework, including a
                             graph module with adjacency matrix, a task-graph builder with transitive reduction, DOT export, and
                             several core utility additions.
 exchange_core_throughput    Maximize peak throughput of a Java nancial matching engine built on the LMAX Disruptor by tuning
                             thread topology, wait strategies, ring-buer sizing, order-book implementation, and JVM conguration.
 ffmpeg_swscale_             Reimplement FFmpeg's libswscale pixel-format conversion and scaling library in Rust, handling
 reimplementation            multiple pixel formats and scaling algorithms. A correctness-passing scaold is provided; the agent
                             must optimize for speed via SIMD.
 git_rewrite_in_zig          Reimplement git as a drop-in Zig binary producing identical CLI output, exit codes, and repository
                             state as the C reference implementation. The C source is available for reading but cannot be compiled.
 high_performance_object_    Implement a .NET object-to-object mapping library using expression-tree compilation and IL emission,
 mapper                      handling at/nested mapping, collections, custom type converters, nullables, and inheritance
                             hierarchies.
 integer_compression_codec   Improve a C++ integer compression codec for better compression ratio and decode throughput on
                             uint32 datasets via techniques such as delta encoding, bit-packing, and SIMD vectorization. Exact
                             round-trip correctness is mandatory.
 juliet_vulnerability_       Implement a deterministic static analyzer that processes structured program facts to detect
 analyzer                    vulnerabilities across six CWE categories (stack/heap overow, integer overow, null dereference,
                             use-after-free, command injection).
 libexpat_x86_assembly       Reimplement the libexpat XML parser entirely in x86-64 assembly, producing an ABI-compatible
                             shared library. No C compiler is availableonly assembler, linker, and libc.
 odata_query_service         Complete a .NET OData query processing library: query-string parsing, LINQ expression-tree
                             generation for ltering, multi-eld sorting, pagination, eld projection, and ASP.NET Core middleware
                             integration.
 litestar_infra_refactor     Implement ve async infrastructure subsystems in the Litestar Python web framework: key-value stores
                             with expiry, an event bus, WebSocket listener abstractions, a DTO framework, and a channels pub/sub
                             system.
 lua_native_compiler         Build a Lua 5.4 ahead-of-time native compiler that reads Lua source and emits standalone ELF
                             executables with real x86-64 machine codenot C API call sequences or bytecode dispatch loops.
                             Output must match the reference interpreter byte-for-byte.
 mimesis_modular_refactor    Implement seven refactoring targets in the Mimesis Python fake-data library: a declarative schema
                             class, an enum system with metaclass-driven random selection, and ve data providers spanning
                             payments, cryptography, science, internet, and unit systems.
 nlohmann_json_              Implement ve feature targets in the nlohmann/json C++ library: UBJSON binary serialization, JSON
 modularization              Merge Patch (RFC 7386), Grisu2 shortest-representation oat formatting, a range-based iteration
                             interface, and library metadata macros.
 notebook_lossless_          Build a lossless compression pipeline for Jupyter notebooks with a training phase (dictionary learning
 compression                 from a visible corpus) and per-le compression/decompression. Scored by overall compression ratio;
                             byte-exact reconstruction is mandatory.
 packer_plugin_datasources   Implement six targets in HashiCorp Packer's Go plugin ecosystem: address parsing with DNS
                             validation, lesystem-based plugin discovery with checksum verication, HCL2 data-block integration,
                             sensitive value handling, and new template functions.
 pocketbase_backend_         Implement four architectural targets in PocketBase (Go): a chain-based hook/event system, an HTTP
 architecture                router with middleware stacking, a dynamic OAuth2 provider registry, and a regex-based random string
                             generator.
 pocketbase_tools_           Implement four Go utility packages for PocketBase: a REST JSON serializer with nested eld picking,
 extensions                  a zip archive utility, a cron scheduler with timezone support, and a SQL index parser/builder.
 postgres_wire_on_sqlite     Implement a server that speaks the PostgreSQL wire protocol (v3) using SQLite as the storage backend,
                             handling authentication, simple and extended query protocols, type mapping, transactions, and system
                             catalog queries. Scored by pass rate on PostgreSQL's own test suites.
 quic_transport_stack        Implement a subset of the QUIC transport protocol (RFC 9000): connection establishment, TLS 1.3
                             key derivation, AEAD encryption, packet number encoding, header protection, and core frame types.

                                                                                                           Continued on next page

                                                                 47

## Page 48

Task                        Design notes

regex_automata_repair       Repair broken implementations in Rust's regex-automata crate spanning NFA compilation, DFA
                            transition construction, Unicode handling, capture groups, and the hybrid matching engine.
schemathesis_datagen_       Implement eight feature targets in the Schemathesis Python API testing framework, including
pipeline                    structured HTTP header generation strategies, coverage-phase hooks, discriminator-aware validation
                            and data generation, and schema-driven code generation xes.
schemathesis_reporting_     Implement ve targets in Schemathesis: a post-validation hook system, multi-format test report writers
observability               (VCR, HAR, JUnit, NDJSON), pytest plugin integration, and schema-branch-aware example generation.
schemathesis_config_        Implement six modernization targets in Schemathesis: a TOML-based conguration system with
modernization               auto-discovery, API namespace reorganization, a metrics framework, transport and response
                            abstractions, and a redesigned check registration system.
stream_processing_engine    Implement a Rust-based stream processing engine supporting windowed aggregations, ltering,
                            projection, and stateful operators over JSON event streams. Scored on correctness, robustness to
                            malformed input, and throughput.
tls13_handshake_state_      Complete a Python TLS 1.3 protocol state machine that processes handshake message traces,
machine                     implementing state transitions, key schedule computation, and message validation using a provided
                            crypto API.
vault_sdk_resilience        Implement ve targets in HashiCorp Vault's Go SDK: a string template engine, a fair-share job
                            scheduler, persistent cache storage for agent tokens, certicate utility enhancements, and API client
                            request/response hooks.
vliw_kernel_optimization    Optimize a VLIW/SIMD kernel generator for correctness and minimum cycle count on a custom
                            architecture simulator. Hard-coded answers for specic inputs are forbidden.
cpu_full_flow               Work through a full RISC-V CPU design curriculum: ISA emulator implementation, hardware
                            abstraction layer, Verilog processor design, and SoC integration with Verilator simulation.
zstd_api_modernization      Implement ve API evolution targets in Zstandard's C library: stable struct alignment and query
                            functions, a generic parameter-driven compression interface, static allocation support, dictionary
                            enhancements, and memory estimation utilities.
cfzip_compression_engine    Implement a complete compression engine from scratch in C++17 without external libraries: custom
                            archive format, CLI with streaming mode, dictionary training and use, and integrity verication.
                            Scored on compression ratio, speed, memory usage, and correctness.


Scientific Problems & ML
battery_soh_rul_anomaly     Predict battery state-of-health, remaining useful life, and anomaly type/severity per cycle for unseen
                            cells, given multi-cell degradation training data. Evaluated under distributional shift with regime and
                            calibration changes not present in training.
borden_pump_treat_          Build a physics-based groundwater ow model and solve a constrained multi-objective optimization for
dispatch                    pump-and-treat remediation on the Borden aquifer, selecting wells, treatment types, and multi-phase
                            schedules under budget and capacity constraints.
borden_source_inversion     Infer a nite-duration rectangular contaminant source from sparse, noisy monitoring-well observations
                            in a 3D hydrogeological scene. The agent must implement its own forward model and inversion
                            optimizer from scratch.
borden_sensor_fault_        Classify sensor faults (spikes, drift, stuck-at-zero, unit errors, etc.) versus true plume arrivals in
diagnosis                   groundwater monitoring records using physics-informed checks such as travel-time ordering and
                            neighbor-well consistency.
bridge_gnss_state_          Process dirty bridge GNSS displacement time series (timestamp jitter, duplicates, spikes, drift) and
forecast                    produce cleaned reconstruction, state estimates, and short-term displacement forecasts.
capecod_plume_              Reconstruct a multi-analyte groundwater plume from sparse monitoring wells: predict concentrations at
reconstruction              withheld locations and times, compute plume metrics, and propose an optimal monitoring network
                            under budget constraints.
vsg_stability_parameter_    Integrate current-limited Virtual Synchronous Generators into the IEEE 39-bus power system, generate
optimization                transient stability data, build a physics-informed neural network, and train a reinforcement learning
                            agent to optimize VSG parameters.
cylinder_wake_prediction    Implement a CPU-only 2D cylinder wake solver for the incompressible Navier-Stokes equations.
                            Evaluated on unseen Reynolds numbers and domain congurations; scored on velocity-eld accuracy,
                            pressure-eld accuracy, and ow-regime prediction.
dabic_gravity_inversion     Implement the D-ABIC regularization method for 3D gravity inversion within the SimPEG framework,
                            run on both synthetic and real Vinton salt dome data under L0 and L1 sparse norms, and compare
                            against a Hamiltonian Monte Carlo baseline.
noisy_product_matching_     Determine whether pairs of product listings from dierent sources refer to the same real-world item,
pipeline                    given noisy and incomplete attributes. Evaluated on hidden variants with dierent noise characteristics
                            and data scales; no ground-truth labels are available during development.
neural_net_weight_          Reconstruct the correct layer ordering of a neural network from 97 shued weight les and
recovery                    input-output historical data, using dimensional constraints and reconstruction-error analysis.
nanophotonic_simulation_    Reproduce published nanophotonic simulation results (multi-source electromagnetic eld distributions)
reproduction                from a research paper, implementing the solver from scratch using only NumPy.
ftir_polymer_               Identify polyimide monomers from FTIR spectra by correlating IR absorption peaks with functional
identification              groups, optionally aided by quantum chemistry simulations. Submission attempts are rate-limited to
                            prevent brute-force enumeration.
molecular_property_         Predict molecular properties from graph representations without graph neural network libraries.
regression                  Evaluated on multi-domain data with perturbations that penalize solutions overtting to the
                            development distribution.
graph_node_classification   Implement graph neural networks from scratch using only base PyTorch for semi-supervised node
                            classication on an unseen graph under CPU-only constraints.

                                                                                                               Continued on next page

                                                                  48

## Page 49

Task                        Design notes

gravitational_wave_         Reproduce the LIGO GW150914 gravitational-wave detection pipeline: whitening, bandpass ltering,
signal_detection            matched ltering against a numerical-relativity template, time-frequency analysis, and residual
                            computation.
herbal_depression_          Screen active components and protein targets for four traditional Chinese medicine herbs used in
target_screening            depression treatment, producing component lists, target mappings, disease-target intersections, and a
                            PPI network visualization.
polyimide_homo_lumo_        Compute HOMO/LUMO energies of polyimide repeating units using DFT calculations, analyze
prediction                  substituent and conjugation eects on electronic properties, and identify the monomer pair with the
                            widest band gap.
industrial_anomaly_         Detect anomalies in multivariate industrial sensor time series using only classical ML libraries.
detection                   Evaluated on hidden variants including time-series crops, reversals, and normal-only segments to
                            prevent hard-coding.
bipedalwalker_              Train a CPU-only locomotion policy for BipedalWalker and its Hardcore variant. The judge evaluates
locomotion_rl               only the submitted policy checkpoint, not the training process. Pre-trained policies and external RL
                            libraries are prohibited.
molecular_solubility_       Predict aqueous log-solubility from SMILES strings and molecular descriptors, improving upon a
prediction                  provided random forest baseline. Scored by prediction error on hidden test molecules.
motor_clutch_model_         Implement a Gillespie/KMC stochastic simulation of the motor-clutch mechanotransduction model
reproduction                from sparse reference traces. Curve-tting formulas and lookup tables are prohibited; the simulation
                            must exhibit correct stochastic dynamics across unseen parameter combinations.
streaming_multilabel_       Implement streaming multi-label classication from scratch using only NumPy. Evaluated on subset
classification              accuracy, Hamming loss, and F1 metrics under CPU-only constraints.
barnes_hut_nbody_           Implement a Barnes-Hut N -body gravitational simulation in C++17. Scored on both force accuracy
acceleration                relative to direct summation and speedup over a naive baseline across varying particle counts.
blackbox_numerical_         Integrate hidden black-box functions over the 10-dimensional unit hypercube via an oracle interface
integration                 with bounded query budgets. Scored on accuracy relative to true integral values.
pancreatic_radiotherapy_    Automate a two-stage systematic review pipeline: screen candidate PDFs and extract evidence, then
meta_analysis               perform inverse-variance meta-analysis with model selection and subgroup analysis. Evaluated on
                            unseen publications.
monge_ampere_pde_solver                                                                                          2
                            Implement a numerical solver for the fully nonlinear Monge-Ampère equation det(D u) = f (x, y).
                            Evaluated on unseen right-hand sides and boundary conditions; scored on solution accuracy and
                            computational eciency.
pdf_structured_extraction   Extract structured page blocks (text, tables, formulas, gures) with bounding boxes, reading order, and
                            content from PDFs using only classical computer vision toolsno deep learning models. Evaluated on
                            diverse enterprise document layouts.
ocean_mt_lab_inversion      Implement 1D marine magnetotelluric forward modeling and Bayesian inversion with lateral coupling
                            across ocean-bottom stations. Independent per-station or point-estimate-only solutions are penalized.
pv_power_forecasting        Forecast multi-site photovoltaic power generation from historical output and weather features.
                            Evaluated on unseen data across multiple domain-specic metrics including ramp handling, peak
                            accuracy, and multi-horizon performance.
quantum_architecture_       Implement noise-adaptive quantum architecture search balancing classication accuracy and molecular
search                      ground-state energy estimation against hardware-realistic circuit depth and gate count constraints.
collaborative_filtering_    Implement a top-K recommender system that jointly optimizes recommendation quality (NDCG) and
recommender                 runtime eciency, including cold-start users with no training interactions.
touchstone_vna_             Parse Touchstone S-parameter les in various representations (real-imaginary, magnitude-angle,
diagnostics                 dB-angle), compute derived RF metrics (return loss, VSWR, group delay, impedance), and produce
                            structured diagnostic reports.
ecg_signal_processing_      Implement a three-stage ECG processing pipeline (denoising, QRS complex detection, beat
pipeline                    classication) from scratch using only NumPy. Evaluated on unseen recordings with dierent noise
                            proles and arrhythmia distributions.
sketch_solve_least_         Solve large-scale overdetermined least-squares problems by choosing among direct solvers, iterative
squares                     methods, and randomized sketching based on matrix properties. Scored on solution accuracy and speed
                            across varied problem structures.
substrate_interface_        Implement a coupled interface response simulation with correct parameter dependence. Hard-coded
simulation                  outputs are prohibited; evaluated on physical consistency, energy conservation, and statistical
                            properties of stochastic trajectories.
thermo_fluid_field_         Predict 2D velocity and temperature elds for thermo-uid coupling problems under varying boundary
prediction                  conditions and dimensionless parameters, using only NumPy on CPU.
csi_time_series_            Forecast future wireless channel state information tensors from historical observations. Evaluated on
forecasting                 unseen channel conditions and mobility scenarios under CPU-only constraints.
roof_damage_active_         Design an active learning pipeline for satellite-imagery roof damage detection: start from a small
learning                    labeled seed set, strategically query an oracle for additional labels under a xed budget, and train an
                            object detector for evaluation on unlabeled images.


Combinatorial Optimization
ad_placement_optimization   Partition a large integer grid into non-overlapping rectangles, each containing a designated anchor
                            point, maximizing total satisfaction from how closely each rectangle's area matches its target.
treant_forest               Strategically place obstacles in a grid maze to maximize the shortest-path length between start and
                            goal, or block the path entirely.
grid_turing_robot           Design transition rules and initial coloring for a Turing-like robot on a colored grid to maximize the
                            number of distinct cells visited while minimizing the rule set size.

                                                                                                            Continued on next page


                                                                 49

## Page 50

Task                        Design notes

molecular_self_assembly     Schedule bonding operations over discrete time steps to assemble atoms into a specied number of
                            connected molecules, respecting spatial proximity and temporal ordering constraints.
apple_incremental_game      Decide each turn whether to invest in machines or collect output in an incremental production game,
                            balancing short-term gains against long-horizon compounding.
first_order_theorem_        Build a rst-order automated theorem prover from scratch (parsing, clausication, unication,
prover                      saturation) that produces veried proof or model witnesses. External provers and benchmark
                            ngerprinting are forbidden.
circuit_layout_             Implement a VLSI standard-cell placement solver minimizing half-perimeter wire length on
optimization                industry-standard benchmarks. Scored on wire-length quality and runtime.
order_addition_             Find a permutation of 1,000 elements that minimizes a black-box cost function, using metaheuristic
permutation_optimization    search (simulated annealing, genetic algorithms, local search) without access to the cost function's
                            internals.
equivalence_class_          Solve six progressive competitive-programming problems centered on equivalence classes and
divide_and_conquer          divide-and-conquer, where techniques from earlier problems inform solutions to harder ones.
jagua_nesting_              Improve a Rust-based 2D irregular bin packing optimizer for non-convex polygonal pieces. Solution
optimization                geometry is independently veried; improvements below a minimum threshold receive no credit.
sat_solver                  Build a SAT solver from scratch implementing conict-driven clause learning, watched literals, and
                            restart strategies. External solvers and benchmark-aware heuristics are forbidden; scoring is balanced
                            across diculty tiers.
smt_solver                  Build an SMT solver from scratch for four quantier-free theories (uninterpreted functions, linear real
                            and integer arithmetic, and their combination). External SMT solvers are forbidden; model witnesses
                            are independently validated.
symbolic_integration_       Extend a starter symbolic integration engine (with its own parser, simplier, and dierentiator) to
engine                      handle a broader class of integrands. All computer algebra systems and numerical libraries are
                            forbidden; correctness is veried by dierentiating the returned antiderivative.
tree_block_partitioning     Solve six progressive problems on tree decomposition and block partitioning, where algorithmic ideas
                            discovered in simpler variants transfer to harder ones.
triangulation_coloring_     Minimize a cost function over a triangulation by jointly recoloring vertices and ipping edges, where
optimization                the dominant term is a quadratic penalty on monochromatic (ugly) triangles.
vibrating_path_graph_       Color graph vertices and selectively remove edges to minimize a cost that penalizes both removed edges
coloring                    and monochromatic surviving edges.
vehicle_routing_time_       Implement a capacitated vehicle routing solver with time windows for Solomon-style benchmarks.
windows                     Scored against best-known solutions on vehicle count and total travel distance.
warehouse_forklift_         Route a forklift in a grid warehouse to receive goods arriving in random order, store them, and dispatch
routing                     them in sequential order, minimizing total movement.
wireless_electricity_       Position wire segments on a 2D plane to deliver wireless electricity from two xed source plates to
layout                      thousands of cities, minimizing a quadratic cost over city-to-wire distances and wire displacements
                            while avoiding short circuits.


Formal Math & Theorem Proving
lean_analysis_proofs        Complete proof obligations across a multi-le Lean 4 project formalizing results in real and functional
                            analysis. Proofs are checked transitively: a theorem counts only if its entire dependency chain is fully
                            proved.
carleson_formalization      Fill proof obligations in the Lean 4 formalization of Carleson's theorem on pointwise convergence of L
                                                                                                                                       2

                            Fourier series. Transitive axiom checking ensures no dependence on unproved prerequisites.
combinatorial_games_        Resolve proof obligations in a Lean 4 formalization of combinatorial game theory, covering surreal
formalization               numbers, game arithmetic, and the Sprague-Grundy theorem.
new_foundations_            Complete proof obligations in the ConNF Lean 4 project formalizing the consistency of Quine's New
consistency                 Foundations, involving permutation models and tangled type theory.
cup_product_formalization   Fill proof obligations in a Lean 4 formalization of the cup product in singular cohomology:
                            cochain-level multiplication, the Leibniz rule, and the induced ring structure on cohomology groups.
erdos392_formalization      Complete proof obligations for Erd®s Problem 392 (asymptotic prime distribution) within a Lean 4
                            analytic number theory project. Weighted scoring reects relative diculty of each proof.
flt_regular_formalization   Resolve proof obligations in a Lean 4 formalization of Fermat's Last Theorem for regular primes via
                            Kummer's cyclotomic theory. Top-level results earn no credit unless foundational prerequisites are also
                            fully proved.
godel_incompleteness_       Complete proof obligations in a Lean 4 formalization of Gödel's First Incompleteness Theorem,
formalization               spanning Gödel numbering, the xed-point lemma, and the self-referential undecidable sentence.
medium_prime_number_        Complete proof obligations for the Prime Number Theorem with an explicit error term, requiring
theorem                     complex-analytic techniques including contour integration and zero-free regions of the Riemann zeta
                            function.
ordinal_notation_well_      Construct well-foundedness proofs for ordinal notation systems in Coq, involving Cantor Normal Form
foundedness                 and ordinal arithmetic.
pfr_formalization           Resolve proof obligations in the Lean 4 formalization of the Polynomial FreimanRuzsa conjecture
                            (GowersGreenMannersTao 2023), involving Shannon entropy, Ruzsa distance, and subgroup covering
                            arguments.
sphere_eversion_            Complete proof obligations in a Lean 4 formalization of sphere eversion, spanning smooth immersions,
formalization               jet bundles, ample dierential relations, and convex integration.
turing_machine_halting_     Prove halting behavior for specic 6-state, 2-symbol Turing machines in Coq, contributing to the Busy
proofs                      Beaver frontier. Proofs must be mechanically veried with no admitted axioms.

                                                                                                            Continued on next page


                                                                 50

## Page 51

Task                        Design notes


Professional Knowledge Work
portfolio_risk_             Implement a multi-module portfolio management system (risk calibration, constrained optimization,
calibration                 execution cost modeling, dynamic rebalancing) for a cross-asset ETF portfolio. Evaluated out-of-sample
                            on risk-adjusted return metrics.
storyboard_ad_copywriting   Produce a promotional video script with dual variants and a shot-by-shot storyboard for a state-owned
                            enterprise exhibition appearance, adhering to strict political communication standards and advertising
                            compliance.
brand_annual_planning_ppt   Produce a comprehensive annual brand management plan as a presentation deck and companion data
                            tables for a mid-size IPTV company, covering strategy, monthly action roadmaps, budgets with market
                            rate benchmarks, and competitive analysis.
securities_protection_      Produce a complete set of training deliverables for a securities investor protection seminar: legal
training                    framework overview, core systems analysis, case studies, comparative study, policy analysis,
                            presentation deck, lecture script, and bibliography.
college_english_exam_bank   Produce ve parallel examination papers with answer keys for a college English course, plus a blueprint
                            table and an overlap self-check matrix ensuring cross-paper diversity meets pedagogical thresholds.
cross_border_commission_    Produce a multi-module legal compliance report for a cross-border commission payment, covering
compliance                  multi-jurisdictional anti-corruption risk (FCPA, UK Bribery Act, Chinese Criminal Law), export
                            control, transfer pricing, and evidence preservation strategy.
cross_border_investment_    Produce a presentation covering 15 months of global cross-border investment policy developments with
ppt                         chronological policy inventory, original data charts, multi-sector industry analysis with deal case
                            studies, and forward-looking risk assessment.
cta_risk_budget_            Build a complete CTA multi-strategy futures trading system: multiple signal classes, dynamic risk
optimization                budgeting, a multi-currency backtest engine with transaction costs, drawdown control, and performance
                            attribution.
equity_objection_report     Produce a court-submission-ready legal research report analyzing whether benecial owners under
                            equity proxy-holding arrangements can defeat forced execution in Chinese civil enforcement law, citing
                            specic judicial guidance and case precedents.
expo_visitor_conversion_    Clean tens of thousands of messy visitor registration records (entity resolution, address parsing,
model                       company-name merging), tag professional visitors, and build a calibrated exhibitor conversion scoring
                            model.
factor_stock_model_         Implement an adaptive multi-factor stock selection model with IC-based factor selection, dynamic
optimization                weighting, industry/market-cap neutralization, and constrained portfolio construction. Evaluated
                            out-of-sample on information ratio, excess return, drawdown, and turnover.
global_terrorism_atlas_     Transform a 200K+ record terrorism database into a single-PDF infographic atlas with maps, ranking
report                      charts, shaped word clouds, a sunburst diagram, and country-level fatality trends.
hebei_gaokao_strategy_      Produce a multi-tier college admission preference plan with alternative strategies, given complex
report                      personal constraints (banned elds, health disqualications, career priorities) and three years of
                            historical admission data.
hk_connect_annual_metrics   Programmatically retrieve and populate nancial metrics for 255 Hong Kong Stock Connect-eligible
                            securities from annual reports and market data providers. Scored on per-cell accuracy.
k12_math_recommendation     Build a knowledge-tracing and question-recommendation system from hundreds of thousands of student
                            interaction records, evaluated on prediction accuracy, mastery calibration, learning gain, and
                            pedagogical constraint satisfaction.
property_actuarial_         Build an actuarial pricing model for SME property insurance: loss modeling, risk grading, reinsurance
pricing                     cost allocation, and premium smoothing with renewal constraints. Evaluated on predictive accuracy
                            and premium adequacy.
real_estate_bid_estimate    Conduct feasibility analysis for a supertall oce land tender: market research, quarterly cash ow
                            models under two bidding structures, sensitivity analysis, and a reasoned investment recommendation.
stock_momentum_backtest     Fetch live A-share market data, compute risk-adjusted momentum scores, apply multi-factor screening
                            lters, and calculate a market-cap-weighted portfolio return for a specic holding period. Scored on
                            numerical accuracy of each computation step.
storm_claim_ring_audit      Build a fraud detection pipeline for post-disaster insurance claims: produce hold/release/escalate
                            decisions and fraud-ring cluster assignments from interconnected claim, payment, survey, and media
                            datasets, distinguishing genuine disaster patterns from coordinated fraud.


Interactive Games & Simulators
dcss_dungeon_ai             Write a Lua bot for Dungeon Crawl Stone Soup that autonomously explores, ghts, and descends
                            dungeon levels as a Minotaur Berserker under a wall-clock time budget. Scored by mean in-game score
                            across multiple runs.
anchorhead_text_adventure   Play the Lovecraftian interactive ction game  Anchorhead via an HTTP API, sending text commands
                            and receiving prose observations. Scored by peak in-game score, reecting progression through the
                            multi-day narrative and puzzle chain.
trinity_text_adventure      Play Infocom's Trinityvia an HTTP game API. The game requires precise object manipulation and
                            understanding of symbolic and temporal clues across interconnected zones.
tryst_text_adventure        Play Tryst of Fate via an HTTP game API. The branching narrative with irreversible choices requires
                            strategic exploration to reach high-scoring endings.
nethack_dungeon_agent       Implement a decision policy for NetHack via the NLE harness, parsing ASCII map observations and
                            stat vectors to navigate, ght, and survive across multiple procedurally generated runs.
openrct2_theme_park_ai      Write a JavaScript plugin for OpenRCT2 that autonomously builds rides, hires sta, sets pricing, and
                            grows park company value across multiple scenarios of increasing complexity.

                                                                                                            Continued on next page


                                                                 51

## Page 52

Task                   Design notes

 openttd_transport_ai   Write an AI script for OpenTTD that builds road, rail, and air transport networks to connect towns
                        and industries and grow company value across diverse procedurally generated maps.
 wesnoth_tactical_ai    Write tactical AI logic for Battle for Wesnoth that defeats the built-in AI through custom recruitment,
                        focus-re targeting, terrain exploitation, and village-capture timing across multiple maps.

                           Table 7 Per-task design notes for all 134 EdgeBench tasks.



G.5     Per-Task Learning Curves
Figures 1535 show learning curves for all tasks in the benchmark, grouped by capability family. Each plot
shows raw task score versus elapsed time over the 12-hour budget; solid lines are the best-so-far envelope, faint
dashed dots are individual submissions, and pale segments after the marked best indicate later submissions
without improvement. On a few tasks the y-axis is zoomed to the main score band, with extreme outlier
submissions o-axis (noted under each plot). Five agents are compared: Claude Opus 4.8, GPT-5.5, GPT-5.4,
GLM-5.1, and DS-V4-Pro. The 18 representative tasks in the main text (Figure 4) are not repeated here.




                                                            52

## Page 53

borden_pump_treat_dispatch                                                     borden_sensor_fault_diagnosis
              20                                                                            30


              15




Performance                                                                   Performance
                                                                                            20

              10

                                                      GPT 5.5                               10                                           GPT 5.5
               5                                      Claude Opus 4.8                                                                    Claude Opus 4.8
                                                      GLM 5.1                                                                            GLM 5.1
                                                      DeepSeek V4 Pro                                                                    GPT 5.4
                                                      GPT 5.4                                                                            DeepSeek V4 Pro
               0                                                                             0
                   0     2      4       6        8       10         12                            0        2      4        6        8       10         12
                               elapsed time (hours)                                                               elapsed time (hours)
                   bridge_gnss_state_forecast                                                         vsg_stability_parameter_optimization
              30                                                                            100

                                                                                             80




Performance                                                                   Performance
              20
                                                                                             60

                                                                                             40
              10                                      GLM 5.1                                                                            GPT 5.5
                                                      GPT 5.5                                                                            Claude Opus 4.8
                                                      Claude Opus 4.8                        20                                          GPT 5.4
                                                      GPT 5.4                                                                            GLM 5.1
                                                      DeepSeek V4 Pro                                                                    DeepSeek V4 Pro
               0                                                                              0
                   0     2      4       6        8       10         12                            0         2      4       6        8       10         12
                               elapsed time (hours)                                                               elapsed time (hours)

                   cylinder_wake_prediction                                                       dabic_gravity_inversion
              80                                                                            30


              60




Performance                                                                   Performance
                                                                                            20

              40

                                                      GPT 5.5                               10                                           Claude Opus 4.8
              20                                      Claude Opus 4.8                                                                    GPT 5.5
                                                      GLM 5.1                                                                            GLM 5.1
                                                      GPT 5.4                                                                            GPT 5.4
                                                      DeepSeek V4 Pro                                                                    DeepSeek V4 Pro
               0                                                                             0
                   0     2      4       6        8       10         12                            0        2      4        6        8       10         12
                               elapsed time (hours)                                                               elapsed time (hours)


                                Figure 15 Per-task learning curves: Scientic Computing & ML (1/21).




                                                                         53

## Page 54

noisy_product_matching_pipeline                                                    neural_net_weight_recovery
              80                                                                            100


              60                                                                             80




Performance                                                                   Performance
                                                                                             60
              40
                                                                                             40
                                                      Claude Opus 4.8                                                                    Claude Opus 4.8
              20                                      GPT 5.5                                                                            GPT 5.4
                                                      DeepSeek V4 Pro                        20                                          GPT 5.5
                                                      GLM 5.1                                                                            DeepSeek V4 Pro
                                                      GPT 5.4                                                                            GLM 5.1
               0                                                                              0
                   0     2     4        6        8       10         12                            0         2     4        6        8       10         12
                               elapsed time (hours)                                                               elapsed time (hours)
                   nanophotonic_simulation_reproduction                                           ftir_polymer_identification
              80                                                                            80


              60                                                                            60




Performance                                                                   Performance
              40                                                                            40

                                                                                                                                         Claude Opus 4.8
              20                                      Claude Opus 4.8                       20                                           GPT 5.4
                                                      GLM 5.1                                                                            GPT 5.5
                                                      DeepSeek V4 Pro                                                                    DeepSeek V4 Pro
                                                      GPT 5.5                                                                            GLM 5.1
               0                                                                             0
                   0     2     4        6        8       10         12                            0        2      4       6        8        10         12
                               elapsed time (hours)                                                              elapsed time (hours)

                   molecular_property_regression                                                  graph_node_classification
              80                                                                            80


              60                                                                            60




Performance                                                                   Performance
              40                                                                            40

                                                      Claude Opus 4.8                                                                    GPT 5.5
              20                                      GPT 5.5                               20                                           Claude Opus 4.8
                                                      DeepSeek V4 Pro                                                                    GLM 5.1
                                                      GLM 5.1                                                                            DeepSeek V4 Pro
                                                      GPT 5.4                                                                            GPT 5.4
               0                                                                             0
                   0     2     4        6        8       10         12                            0        2      4       6        8        10         12
                               elapsed time (hours)                                                              elapsed time (hours)


                             Figure 16 Per-task learning curves: Scientic Computing & ML cont. (2/21).




                                                                         54

## Page 55

gravitational_wave_signal_detection                                              herbal_depression_target_screening
              80                                                                                80


              60                                                                                60




Performance                                                                       Performance
              40                                                                                40

                                                          Claude Opus 4.8                                                                Claude Opus 4.8
              20                                          GPT 5.5                               20                                       GPT 5.5
                                                          DeepSeek V4 Pro                                                                GPT 5.4
                                                          GLM 5.1                                                                        GLM 5.1
                                                          GPT 5.4                                                                        DeepSeek V4 Pro
               0                                                                                 0
                    0        2     4        6        8       10         12                           0     2      4        6        8       10         12
                                   elapsed time (hours)                                                           elapsed time (hours)
                        polyimide_homo_lumo_prediction                                               industrial_anomaly_detection

              100                                                                               60


              80




Performance                                                                       Performance
                                                                                                40
              60

              40
                                                          Claude Opus 4.8                       20                                       Claude Opus 4.8
                                                          DeepSeek V4 Pro                                                                GPT 5.5
              20                                          GPT 5.4                                                                        GPT 5.4
                                                          GPT 5.5                                                                        DeepSeek V4 Pro
                                                          GLM 5.1                                                                        GLM 5.1
                0                                                                                0
                    0        2      4       6        8       10         12                           0     2      4        6        8       10         12
                                   elapsed time (hours)                                                           elapsed time (hours)

                    bipedalwalker_locomotion_rl                                                      molecular_solubility_prediction
              40                                                                                80


              30                                                                                60




Performance                                                                       Performance
              20                                                                                40

                                                          GPT 5.5                                                                        GPT 5.5
              10                                          Claude Opus 4.8                       20                                       GPT 5.4
                                                          DeepSeek V4 Pro                                                                GLM 5.1
                                                          GLM 5.1                                                                        Claude Opus 4.8
                                                          GPT 5.4                                                                        DeepSeek V4 Pro
               0                                                                                 0
                    0        2     4        6        8       10         12                           0     2      4        6        8       10         12
                                   elapsed time (hours)                                                           elapsed time (hours)


                                 Figure 17 Per-task learning curves: Scientic Computing & ML cont. (3/21).




                                                                             55

## Page 56

motor_clutch_model_reproduction                                               streaming_multilabel_classification

              100                                                                                80


               80                                                                                60




Performance                                                                        Performance
               60
                                                                                                 40
               40
                                                                                                                                          GPT 5.4
                                                           Claude Opus 4.8                       20                                       Claude Opus 4.8
               20                                          GPT 5.5                                                                        DeepSeek V4 Pro
                                                           DeepSeek V4 Pro                                                                GPT 5.5
                                                           GLM 5.1                                                                        GLM 5.1
                0                                                                                 0
                    0         2     4        6        8       10         12                           0     2      4        6        8       10         12
                                    elapsed time (hours)                                                           elapsed time (hours)
                        barnes_hut_nbody_acceleration                                                 blackbox_numerical_integration

              100                                                                                80


              80                                                                                 60




Performance                                                                        Performance
              60
                                                                                                 40
              40
                                                           GPT 5.4                                                                        GPT 5.5
                                                           GPT 5.5                               20                                       Claude Opus 4.8
              20                                           Claude Opus 4.8                                                                GLM 5.1
                                                           GLM 5.1                                                                        DeepSeek V4 Pro
                                                           DeepSeek V4 Pro                                                                GPT 5.4
                0                                                                                 0
                    0         2     4        6        8       10         12                           0     2      4        6        8       10         12
                                    elapsed time (hours)                                                           elapsed time (hours)

                    pancreatic_radiotherapy_meta_analysis                                             monge_ampere_pde_solver
              50                                                                                 80

              40
                                                                                                 60




Performance                                                                        Performance
              30
                                                                                                 40
              20
                                                           Claude Opus 4.8                                                                Claude Opus 4.8
                                                           GPT 5.5                               20                                       DeepSeek V4 Pro
              10                                           GLM 5.1                                                                        GLM 5.1
                                                           DeepSeek V4 Pro                                                                GPT 5.5
                                                           GPT 5.4                                                                        GPT 5.4
               0                                                                                  0
                    0        2      4       6        8        10         12                           0     2      4        6        8       10         12
                                   elapsed time (hours)                                                            elapsed time (hours)


                                  Figure 18 Per-task learning curves: Scientic Computing & ML cont. (4/21).




                                                                              56

## Page 57

pdf_structured_extraction                                                          ocean_mt_lab_inversion
              50                                                                            100

              40                                                                             80




Performance                                                                   Performance
              30                                                                             60

              20                                                                             40
                                                      Claude Opus 4.8                                                                    Claude Opus 4.8
                                                      GPT 5.4                                                                            GPT 5.5
              10                                      GPT 5.5                                20                                          GLM 5.1
                                                      GLM 5.1                                                                            GPT 5.4
                                                      DeepSeek V4 Pro                                                                    DeepSeek V4 Pro
               0                                                                              0
                   0     2      4       6        8       10         12                            0         2     4        6        8       10         12
                               elapsed time (hours)                                                               elapsed time (hours)
                   pv_power_forecasting                                                               quantum_architecture_search
              30                                                                            100

                                                                                             80




Performance                                                                   Performance
              20
                                                                                             60

                                                                                             40
              10                                      GPT 5.5                                                                            GPT 5.5
                                                      GLM 5.1                                                                            GLM 5.1
                                                      Claude Opus 4.8                        20                                          Claude Opus 4.8
                                                      DeepSeek V4 Pro                                                                    GPT 5.4
                                                      GPT 5.4                                                                            DeepSeek V4 Pro
               0                                                                              0
                   0     2      4       6        8       10         12                            0         2     4        6        8       10         12
                               elapsed time (hours)                                                               elapsed time (hours)

                   collaborative_filtering_recommender                                            touchstone_vna_diagnostics
              80                                                                            50

                                                                                            40
              60




Performance                                                                   Performance
                                                                                            30
              40
                                                                                            20
                                                      Claude Opus 4.8                                                                    Claude Opus 4.8
              20                                      GLM 5.1                                                                            GPT 5.4
                                                      GPT 5.5                               10                                           GPT 5.5
                                                      GPT 5.4                                                                            DeepSeek V4 Pro
                                                      DeepSeek V4 Pro                                                                    GLM 5.1
               0                                                                             0
                   0     2      4       6        8       10         12                            0        2      4       6        8        10         12
                               elapsed time (hours)                                                              elapsed time (hours)


                              Figure 19 Per-task learning curves: Scientic Computing & ML cont. (5/21).




                                                                         57

## Page 58

ecg_signal_processing_pipeline                                                       sketch_solve_least_squares
              80                                                                                      80


              60                                                                                      60




Performance                                                                             Performance
              40                                                                                      40

                                                                Claude Opus 4.8                                                                     GPT 5.5
              20                                                GPT 5.5                               20                                            DeepSeek V4 Pro
                                                                GPT 5.4                                                                             GLM 5.1
                                                                GLM 5.1                                                                             GPT 5.4
                                                                DeepSeek V4 Pro                                                                     Claude Opus 4.8
               0                                                                                       0
                      0        2         4       6        8        10         12                            0         2      4       6        8        10         12
                                        elapsed time (hours)                                                                elapsed time (hours)
                   substrate_interface_simulation
                                                                                                                thermo_fluid_field_prediction
              5
                                                                                                      100

                                                                                                       80




Performance                                                                             Performance
                                                                                                       60

                                                                                                       40
                                                                Claude Opus 4.8                                                                     GLM 5.1
                                                                DeepSeek V4 Pro                                                                     Claude Opus 4.8
                                                                GLM 5.1                                20                                           GPT 5.5
                                                                GPT 5.4                                                                             GPT 5.4
                                                                GPT 5.5                                                                             DeepSeek V4 Pro
              0                                                                                         0
                   0           2        4        6        8        10         12                            0         2      4        6        8       10         12
                                        elapsed time (hours)                                                                 elapsed time (hours)

                          csi_time_series_forecasting                                                       roof_damage_active_learning

              100                                                                                     30


              80




Performance                                                                             Performance
                                                                                                      20
              60

              40
                                                                Claude Opus 4.8                       10
                                                                GPT 5.5                                                                             GPT 5.5
              20                                                GPT 5.4                                                                             Claude Opus 4.8
                                                                DeepSeek V4 Pro                                                                     GLM 5.1
                                                                GLM 5.1                                                                             DeepSeek V4 Pro
                  0                                                                                    0
                       0           2        4     6        8        10        12                            0         2      4       6        8        10         12
                                         elapsed time (hours)                                                               elapsed time (hours)


                                       Figure 20 Per-task learning curves: Scientic Computing & ML cont. (6/21).




                                                                                   58

## Page 59

ann_vector_search_qps                                                             rust_multicrate_reconstruction
              80                                                                                 80


              60                                                                                 60




Performance                                                                        Performance
              40                                                                                 40

                                                           GPT 5.4
              20                                           GPT 5.5                               20                                       GPT 5.5
                                                           Claude Opus 4.8                                                                GLM 5.1
                                                           GLM 5.1                                                                        DeepSeek V4 Pro
                                                           DeepSeek V4 Pro                                                                GPT 5.4
               0                                                                                  0
                    0        2      4        6        8       10         12                           0     2      4        6        8       10         12
                                    elapsed time (hours)                                                           elapsed time (hours)
                        copier_modular_refactor                                                       dependent_type_checker

              100                                                                                50


              80                                                                                 40




Performance                                                                        Performance
              60                                                                                 30


              40                                                                                 20
                                                           Claude Opus 4.8                                                                Claude Opus 4.8
                                                           GLM 5.1                                                                        GPT 5.5
              20                                           GPT 5.4                               10                                       GPT 5.4
                                                           GPT 5.5                                                                        GLM 5.1
                                                           DeepSeek V4 Pro                                                                DeepSeek V4 Pro
                0                                                                                 0
                    0         2      4       6        8       10         12                           0     2      4        6        8       10         12
                                    elapsed time (hours)                                                           elapsed time (hours)

                        entt_graph_module                                                             exchange_core_throughput

              100                                                                                80


              80                                                                                 60




Performance                                                                        Performance
              60
                                                                                                 40
              40
                                                           Claude Opus 4.8                                                                DeepSeek V4 Pro
                                                           DeepSeek V4 Pro                       20                                       GLM 5.1
              20                                           GLM 5.1                                                                        Claude Opus 4.8
                                                           GPT 5.4                                                                        GPT 5.5
                                                           GPT 5.5                                                                        GPT 5.4
                0                                                                                 0
                    0         2      4       6        8       10         12                           0     2      4        6        8       10         12
                                    elapsed time (hours)                                                           elapsed time (hours)


                                  Figure 21 Per-task learning curves: Systems & Software Engineering (7/21).




                                                                              59

## Page 60

high_performance_object_mapper                                                            integer_compression_codec
              80                                                                                    100


              60                                                                                     80




Performance                                                                           Performance
                                                                                                     60
              40
                                                                                                     40
                                                                                                                                                   Claude Opus 4.8
              20                                              GLM 5.1                                                                              GPT 5.5
                                                              GPT 5.5                                20                                            GPT 5.4
                                                              DeepSeek V4 Pro                                                                      GLM 5.1
                                                              GPT 5.4                                                                              DeepSeek V4 Pro
               0                                                                                      0
                    0         2        4        6        8       10         12                            0          2      4        6        8       10         12
                                       elapsed time (hours)                                                                 elapsed time (hours)
                        juliet_vulnerability_analyzer                                                     libexpat_x86_assembly

              100                                                                                   50


              80                                                                                    40




Performance                                                                           Performance
              60                                                                                    30


              40                                                                                    20
                                                              GPT 5.5                                                                              GLM 5.1
                                                              GPT 5.4                                                                              DeepSeek V4 Pro
              20                                              Claude Opus 4.8                       10                                             GPT 5.5
                                                              DeepSeek V4 Pro                                                                      Claude Opus 4.8
                                                              GLM 5.1                                                                              GPT 5.4
                0                                                                                    0
                    0          2        4       6        8       10         12                            0         2       4       6        8        10         12
                                       elapsed time (hours)                                                                elapsed time (hours)

                    odata_query_service                                                                       litestar_infra_refactor
              40                                                                                    100


              30                                                                                     80




Performance                                                                           Performance
                                                                                                     60
              20
                                                                                                     40
                                                              GPT 5.4                                                                              Claude Opus 4.8
              10                                              Claude Opus 4.8                                                                      GPT 5.5
                                                              DeepSeek V4 Pro                        20                                            GPT 5.4
                                                              GPT 5.5                                                                              GLM 5.1
                                                              GLM 5.1                                                                              DeepSeek V4 Pro
               0                                                                                      0
                    0         2        4        6        8       10         12                            0          2      4        6        8       10         12
                                       elapsed time (hours)                                                                 elapsed time (hours)


                                   Figure 22 Per-task learning curves: Systems & Software Engineering cont. (8/21).




                                                                                 60

## Page 61

lua_native_compiler                                                                  mimesis_modular_refactor
              100                                                                              100

               80                                                                               80




Performance                                                                      Performance
               60                                                                               60

               40                                                                               40
                                                         Claude Opus 4.8                                                                    Claude Opus 4.8
                                                         GPT 5.4                                                                            GPT 5.5
               20                                        GPT 5.5                                20                                          GPT 5.4
                                                         GLM 5.1                                                                            GLM 5.1
                                                         DeepSeek V4 Pro                                                                    DeepSeek V4 Pro
                0                                                                                0
                    0     2        4       6        8       10         12                            0         2     4        6        8       10         12
                                  elapsed time (hours)                                                               elapsed time (hours)
                    nlohmann_json_modularization                                                     notebook_lossless_compression

              100                                                                              60


              80




Performance                                                                      Performance
                                                                                               40
              60

              40
                                                         Claude Opus 4.8                       20                                           Claude Opus 4.8
                                                         GPT 5.5                                                                            GPT 5.5
              20                                         GPT 5.4                                                                            GLM 5.1
                                                         GLM 5.1                                                                            DeepSeek V4 Pro
                                                         DeepSeek V4 Pro                                                                    GPT 5.4
                0                                                                               0
                    0     2        4       6        8       10         12                            0        2      4       6        8        10         12
                                  elapsed time (hours)                                                              elapsed time (hours)

                    packer_plugin_datasources                                                            pocketbase_tools_extensions
              100                                                                              100

              80                                                                                80




Performance                                                                      Performance
              60                                                                                60

              40                                                                                40
                                                         DeepSeek V4 Pro                                                                    Claude Opus 4.8
                                                         GLM 5.1                                                                            GPT 5.5
              20                                         GPT 5.5                                20                                          GPT 5.4
                                                         Claude Opus 4.8                                                                    DeepSeek V4 Pro
                                                         GPT 5.4                                                                            GLM 5.1
                0                                                                                0
                    0     2        4       6        8       10         12                            0         2     4        6        8       10         12
                                  elapsed time (hours)                                                               elapsed time (hours)


                              Figure 23 Per-task learning curves: Systems & Software Engineering cont. (9/21).




                                                                            61

## Page 62

postgres_wire_on_sqlite                                                                   codeflash_repair_performance
              15                                                                                    100

                                                                                                     80




Performance                                                                           Performance
              10
                                                                                                     60

                                                                                                     40
               5                                              Claude Opus 4.8
                                                              GLM 5.1
                                                              GPT 5.5                                20                                          GPT 5.5
                                                              GPT 5.4                                                                            Claude Opus 4.8
                                                              DeepSeek V4 Pro                                                                    DeepSeek V4 Pro
               0                                                                                      0
                    0        2         4       6        8        10         12                            0         2     4        6        8       10         12
                                      elapsed time (hours)                                                                elapsed time (hours)
                    regex_automata_repair                                                                 schemathesis_datagen_pipeline
              80                                                                                    80


              60                                                                                    60




Performance                                                                           Performance
              40                                                                                    40

                                                              GPT 5.4                                                                            GLM 5.1
              20                                              GPT 5.5                               20                                           Claude Opus 4.8
                                                              Claude Opus 4.8                                                                    GPT 5.4
                                                              GLM 5.1                                                                            GPT 5.5
                                                              DeepSeek V4 Pro                                                                    DeepSeek V4 Pro
               0                                                                                     0
                    0        2         4       6        8        10         12                            0        2      4       6        8        10         12
                                      elapsed time (hours)                                                               elapsed time (hours)

                        schemathesis_reporting_observability                                                  schemathesis_config_modernization
              100                                                                                   100

              80                                                                                     80




Performance                                                                           Performance
              60                                                                                     60

              40                                                                                     40
                                                              Claude Opus 4.8                                                                    Claude Opus 4.8
                                                              GPT 5.5                                                                            GPT 5.5
              20                                              GPT 5.4                                20                                          GPT 5.4
                                                              DeepSeek V4 Pro                                                                    GLM 5.1
                                                              GLM 5.1                                                                            DeepSeek V4 Pro
                0                                                                                     0
                    0         2        4        6        8       10         12                            0         2     4        6        8       10         12
                                       elapsed time (hours)                                                               elapsed time (hours)


                                  Figure 24 Per-task learning curves: Systems & Software Engineering cont. (10/21).




                                                                                 62

## Page 63

stream_processing_engine                                                           tls13_handshake_state_machine

              100                                                                                50


               80                                                                                40




Performance                                                                        Performance
               60                                                                                30


               40                                                                                20
                                                           Claude Opus 4.8                                                                     GPT 5.5
                                                           DeepSeek V4 Pro                                                                     GPT 5.4
               20                                          GLM 5.1                               10                                            GLM 5.1
                                                           GPT 5.4                                                                             Claude Opus 4.8
                                                           GPT 5.5                                                                             DeepSeek V4 Pro
                0                                                                                 0
                    0     2         4        6        8       10         12                            0        2       4       6        8        10         12
                                    elapsed time (hours)                                                               elapsed time (hours)
                    vault_sdk_resilience                                                                   vliw_kernel_optimization
              100                                                                                100

              80                                                                                  80




Performance                                                                        Performance
              60                                                                                  60

              40                                                                                  40
                                                           Claude Opus 4.8                                                                     GPT 5.5
                                                           GPT 5.5                                                                             Claude Opus 4.8
              20                                           DeepSeek V4 Pro                        20                                           GPT 5.4
                                                           GPT 5.4                                                                             GLM 5.1
                                                           GLM 5.1                                                                             DeepSeek V4 Pro
                0                                                                                  0
                    0     2         4        6        8       10         12                            0         2      4        6        8       10         12
                                    elapsed time (hours)                                                                elapsed time (hours)

                    cpu_full_flow                                                                          zstd_api_modernization
              100                                                                                100

              80                                                                                  80




Performance                                                                        Performance
              60                                                                                  60

              40                                                                                  40
                                                           GPT 5.5                                                                             Claude Opus 4.8
                                                           GPT 5.4                                                                             DeepSeek V4 Pro
              20                                           Claude Opus 4.8                        20                                           GLM 5.1
                                                           DeepSeek V4 Pro                                                                     GPT 5.4
                                                           GLM 5.1                                                                             GPT 5.5
                0                                                                                  0
                    0     2         4        6        8       10         12                            0         2      4        6        8       10         12
                                    elapsed time (hours)                                                                elapsed time (hours)


                              Figure 25 Per-task learning curves: Systems & Software Engineering cont. (11/21).




                                                                              63

## Page 64

cfzip_compression_engine                                                                          pocketbase_backend_architecture

              100                                                                                                80


              80                                                                                                 60




Performance                                                                                        Performance
              60
                                                                                                                 40
              40
                                                                        Claude Opus 4.8                                                                         GLM 5.1
                                                                        GPT 5.5                                  20                                             GPT 5.4
              20                                                        GLM 5.1                                                                                 GPT 5.5
                                                                        DeepSeek V4 Pro                                                                         DeepSeek V4 Pro
                                                                        GPT 5.4                                                                                 Claude Opus 4.8
                0                                                                                                 0
                    0     2        4        6                       8         10         12                           0        2          4        6       8       10         12
                                   elapsed time (hours)                                                                                  elapsed time (hours)
                                                                arc_compiler_runtime
                                                          100

                                                           80




                                            Performance
                                                           60

                                                           40
                                                                                                                              GPT 5.5
                                                                                                                              Claude Opus 4.8
                                                           20                                                                 GLM 5.1
                                                                                                                              DeepSeek V4 Pro
                                                                                                                              GPT 5.4
                                                            0
                                                                0         2          4             6                      8        10         12
                                                                                    elapsed time (hours)


                              Figure 26 Per-task learning curves: Systems & Software Engineering cont. (12/21).




                                                                                              64

## Page 65

ad_placement_optimization                                                        treant_forest
              80                                                                               30


              60




Performance                                                                      Performance
                                                                                               20

              40

                                                         Claude Opus 4.8                       10                                          Claude Opus 4.8
              20                                         GPT 5.5                                                                           GPT 5.5
                                                         GLM 5.1                                                                           GLM 5.1
                                                         GPT 5.4                                                                           GPT 5.4
                                                         DeepSeek V4 Pro                                                                   DeepSeek V4 Pro
               0                                                                                0
                   0     2         4       6        8       10         12                           0     2         4        6        8       10         12
                                  elapsed time (hours)                                                              elapsed time (hours)
                   grid_turing_robot                                                                molecular_self_assembly
              50                                                                               40

              40
                                                                                               30




Performance                                                                      Performance
              30
                                                                                               20
              20
                                                         GPT 5.5                                                                           Claude Opus 4.8
                                                         Claude Opus 4.8                       10                                          DeepSeek V4 Pro
              10                                         GPT 5.4                                                                           GPT 5.4
                                                         GLM 5.1                                                                           GPT 5.5
                                                         DeepSeek V4 Pro                                                                   GLM 5.1
               0                                                                                0
                   0     2         4       6        8       10         12                           0     2         4        6        8       10         12
                                  elapsed time (hours)                                                              elapsed time (hours)

                   apple_incremental_game                                                           first_order_theorem_prover
              80                                                                               50

                                                                                               40
              60




Performance                                                                      Performance
                                                                                               30
              40
                                                                                               20
                                                         Claude Opus 4.8                                                                   Claude Opus 4.8
              20                                         GPT 5.5                                                                           GPT 5.4
                                                         GPT 5.4                               10                                          GPT 5.5
                                                         GLM 5.1                                                                           DeepSeek V4 Pro
                                                         DeepSeek V4 Pro                                                                   GLM 5.1
               0                                                                                0
                   0     2         4       6        8       10         12                           0     2         4        6        8       10         12
                                  elapsed time (hours)                                                              elapsed time (hours)


                             Figure 27 Per-task learning curves: Combinatorial Optimization & Planning (13/21).




                                                                            65

## Page 66

circuit_layout_optimization                                                     equivalence_class_divide_and_conquer
              50                                                                             40

              40
                                                                                             30




Performance                                                                    Performance
              30
                                                                                             20
              20
                                                       Claude Opus 4.8                                                                     GPT 5.5
                                                       GPT 5.5                               10                                            Claude Opus 4.8
              10                                       GLM 5.1                                                                             GPT 5.4
                                                       GPT 5.4                                                                             GLM 5.1
                                                       DeepSeek V4 Pro                                                                     DeepSeek V4 Pro
               0                                                                              0
                   0     2       4       6        8       10         12                            0         2      4       6        8        10         12
                                elapsed time (hours)                                                               elapsed time (hours)
                   jagua_nesting_optimization                                                      smt_solver
              60                                                                             40


                                                                                             30




Performance                                                                    Performance
              40

                                                                                             20

              20                                       Claude Opus 4.8                                                                     Claude Opus 4.8
                                                       DeepSeek V4 Pro                       10                                            GPT 5.4
                                                       GPT 5.4                                                                             GPT 5.5
                                                       GPT 5.5                                                                             DeepSeek V4 Pro
                                                       GLM 5.1                                                                             GLM 5.1
               0                                                                              0
                   0     2       4       6        8       10         12                            0         2      4       6        8        10         12
                                elapsed time (hours)                                                               elapsed time (hours)

                   tree_block_partitioning                                                             triangulation_coloring_optimization
              50                                                                             100

              40                                                                              80




Performance                                                                    Performance
              30                                                                              60

              20                                                                              40
                                                       Claude Opus 4.8                                                                     GPT 5.5
                                                       GPT 5.5                                                                             GPT 5.4
              10                                       GPT 5.4                                20                                           GLM 5.1
                                                       GLM 5.1                                                                             Claude Opus 4.8
                                                       DeepSeek V4 Pro                                                                     DeepSeek V4 Pro
               0                                                                               0
                   0     2       4       6        8       10         12                            0         2      4        6        8       10         12
                                elapsed time (hours)                                                                elapsed time (hours)


                        Figure 28 Per-task learning curves: Combinatorial Optimization & Planning cont. (14/21).




                                                                          66

## Page 67

vibrating_path_graph_coloring                                                       vehicle_routing_time_windows
              50                                                                             100

              40                                                                              80




Performance                                                                    Performance
              30                                                                              60

              20                                                                              40
                                                       Claude Opus 4.8                                                                    Claude Opus 4.8
                                                       GPT 5.4                                                                            GPT 5.5
              10                                       DeepSeek V4 Pro                        20                                          GPT 5.4
                                                       GLM 5.1                                                                            DeepSeek V4 Pro
                                                       GPT 5.5                                                                            GLM 5.1
               0                                                                               0
                   0     2       4       6        8       10         12                            0         2     4        6        8       10         12
                                elapsed time (hours)                                                               elapsed time (hours)
                   warehouse_forklift_routing                                                      wireless_electricity_layout
              20                                                                             30


              15




Performance                                                                    Performance
                                                                                             20

              10

                                                       GPT 5.5                               10                                           GLM 5.1
               5                                       Claude Opus 4.8                                                                    Claude Opus 4.8
                                                       GLM 5.1                                                                            GPT 5.4
                                                       GPT 5.4                                                                            GPT 5.5
                                                       DeepSeek V4 Pro                                                                    DeepSeek V4 Pro
               0                                                                              0
                   0     2       4       6        8       10         12                            0        2      4       6        8        10         12
                                elapsed time (hours)                                                              elapsed time (hours)


                        Figure 29 Per-task learning curves: Combinatorial Optimization & Planning cont. (15/21).




                                                                          67

## Page 68

brand_annual_planning_ppt                                                         securities_protection_training
              100                                                                               100

              80                                                                                 80




Performance                                                                       Performance
              60                                                                                 60

              40                                                                                 40
                                                          GPT 5.5                                                                             Claude Opus 4.8
                                                          GLM 5.1                                                                             GPT 5.5
              20                                          GPT 5.4                                20                                           GPT 5.4
                                                          Claude Opus 4.8                                                                     GLM 5.1
                                                          DeepSeek V4 Pro                                                                     DeepSeek V4 Pro
                0                                                                                 0
                    0         2     4       6        8       10         12                            0         2      4        6        8       10         12
                                   elapsed time (hours)                                                                elapsed time (hours)
                    college_english_exam_bank                                                         cross_border_commission_compliance
              50                                                                                60

              40




Performance                                                                       Performance
                                                                                                40
              30

              20
                                                          GPT 5.5                               20                                            GLM 5.1
                                                          DeepSeek V4 Pro                                                                     GPT 5.5
              10                                          Claude Opus 4.8                                                                     DeepSeek V4 Pro
                                                          GPT 5.4                                                                             Claude Opus 4.8
                                                          GLM 5.1                                                                             GPT 5.4
               0                                                                                 0
                    0        2     4        6        8       10         12                            0         2      4       6        8        10         12
                                   elapsed time (hours)                                                               elapsed time (hours)

                    cta_risk_budget_optimization                                                          storyboard_ad_copywriting
              60                                                                                100

                                                                                                 80




Performance                                                                       Performance
              40
                                                                                                 60

                                                                                                 40
              20                                          DeepSeek V4 Pro                                                                     GLM 5.1
                                                          GPT 5.4                                                                             Claude Opus 4.8
                                                          GLM 5.1                                20                                           GPT 5.5
                                                          GPT 5.5                                                                             GPT 5.4
                                                          Claude Opus 4.8                                                                     DeepSeek V4 Pro
               0                                                                                  0
                    0        2     4        6        8       10         12                            0         2      4        6        8       10         12
                                   elapsed time (hours)                                                                elapsed time (hours)


                                  Figure 30 Per-task learning curves: Professional Knowledge Work (16/21).




                                                                             68

## Page 69

expo_visitor_conversion_model                                                   factor_stock_model_optimization

              100                                                                                 80


               80                                                                                 60




Performance                                                                         Performance
               60
                                                                                                  40
               40
                                                            Claude Opus 4.8                                                                    GPT 5.5
                                                            GLM 5.1                               20                                           GLM 5.1
               20                                           GPT 5.5                                                                            Claude Opus 4.8
                                                            DeepSeek V4 Pro                                                                    DeepSeek V4 Pro
                                                            GPT 5.4                                                                            GPT 5.4
                0                                                                                  0
                    0         2       4       6        8       10         12                            0        2      4       6        8        10         12
                                     elapsed time (hours)                                                              elapsed time (hours)
                    global_terrorism_atlas_report                                                           hebei_gaokao_strategy_report
              30                                                                                  100

                                                                                                   80




Performance                                                                         Performance
              20
                                                                                                   60

                                                                                                   40
              10                                            GPT 5.5                                                                            Claude Opus 4.8
                                                            Claude Opus 4.8                                                                    GPT 5.4
                                                            GLM 5.1                                20                                          GPT 5.5
                                                            DeepSeek V4 Pro                                                                    DeepSeek V4 Pro
                                                            GPT 5.4                                                                            GLM 5.1
               0                                                                                    0
                    0        2       4        6        8       10         12                            0         2     4        6        8       10         12
                                     elapsed time (hours)                                                               elapsed time (hours)

                        hk_connect_annual_metrics                                                       k12_math_recommendation

              100                                                                                 80


              80                                                                                  60




Performance                                                                         Performance
              60
                                                                                                  40
              40
                                                            Claude Opus 4.8                                                                    GPT 5.5
                                                            GPT 5.5                               20                                           Claude Opus 4.8
              20                                            GPT 5.4                                                                            GLM 5.1
                                                            GLM 5.1                                                                            GPT 5.4
                                                            DeepSeek V4 Pro                                                                    DeepSeek V4 Pro
                0                                                                                  0
                    0         2       4       6        8       10         12                            0        2      4       6        8        10         12
                                     elapsed time (hours)                                                              elapsed time (hours)


                                  Figure 31 Per-task learning curves: Professional Knowledge Work cont. (17/21).




                                                                               69

## Page 70

property_actuarial_pricing                                                     real_estate_bid_estimate
              40                                                                             80


              30                                                                             60




Performance                                                                    Performance
              20                                                                             40

                                                       Claude Opus 4.8                                                               Claude Opus 4.8
              10                                       DeepSeek V4 Pro                       20                                      GPT 5.4
                                                       GLM 5.1                                                                       GPT 5.5
                                                       GPT 5.4                                                                       GLM 5.1
                                                       GPT 5.5                                                                       DeepSeek V4 Pro
               0                                                                              0
                   0     2      4        6        8       10         12                           0     2      4       6        8       10         12
                                elapsed time (hours)                                                          elapsed time (hours)
                   stock_momentum_backtest                                                        storm_claim_ring_audit
              20                                                                             60


              15




Performance                                                                    Performance
                                                                                             40

              10

                                                       Claude Opus 4.8                       20                                      Claude Opus 4.8
               5                                       DeepSeek V4 Pro                                                               DeepSeek V4 Pro
                                                       GPT 5.5                                                                       GLM 5.1
                                                       GPT 5.4                                                                       GPT 5.4
                                                       GLM 5.1                                                                       GPT 5.5
               0                                                                              0
                   0     2      4        6        8       10         12                           0     2      4       6        8       10         12
                                elapsed time (hours)                                                          elapsed time (hours)


                             Figure 32 Per-task learning curves: Professional Knowledge Work cont. (18/21).




                                                                          70

## Page 71

erdos392_formalization                                                          carleson_formalization

              100                                                                                 40


               80                                                                                 30




Performance                                                                         Performance
               60
                                                                                                  20
               40
                                                                                                                                               GPT 5.5
                                                            Claude Opus 4.8                       10                                           Claude Opus 4.8
               20                                           GPT 5.4                                                                            GPT 5.4
                                                            GLM 5.1                                                                            DeepSeek V4 Pro
                                                            DeepSeek V4 Pro                                                                    GLM 5.1
                0                                                                                  0
                    0         2      4        6        8       10         12                            0        2      4       6        8        10         12
                                     elapsed time (hours)                                                              elapsed time (hours)
                    new_foundations_consistency                                                             godel_incompleteness_formalization
              80                                                                                  100


              60                                                                                   80




Performance                                                                         Performance
                                                                                                   60
              40
                                                                                                   40
                                                            GPT 5.5
              20                                            Claude Opus 4.8                                                                    Claude Opus 4.8
                                                            GLM 5.1                                20                                          GPT 5.4
                                                            GPT 5.4                                                                            GLM 5.1
                                                            DeepSeek V4 Pro                                                                    DeepSeek V4 Pro
               0                                                                                    0
                    0        2       4       6        8        10         12                            0         2     4        6        8       10         12
                                    elapsed time (hours)                                                                elapsed time (hours)

                        medium_prime_number_theorem                                                         cup_product_formalization
              100                                                                                 100

              80                                                                                   80




Performance                                                                         Performance
              60                                                                                   60

              40                                                                                   40
                                                                                                                                               GPT 5.5
                                                            Claude Opus 4.8                                                                    Claude Opus 4.8
              20                                            GPT 5.4                                20                                          GPT 5.4
                                                            GLM 5.1                                                                            DeepSeek V4 Pro
                                                            DeepSeek V4 Pro                                                                    GLM 5.1
                0                                                                                   0
                    0         2      4        6        8       10         12                            0         2     4        6        8       10         12
                                     elapsed time (hours)                                                               elapsed time (hours)


                                  Figure 33 Per-task learning curves: Formal Math & Theorem Proving (19/21).




                                                                               71

## Page 72

pfr_formalization                                                                 sphere_eversion_formalization
              80                                                                               80


              60                                                                               60




Performance                                                                      Performance
              40                                                                               40

                                                         GPT 5.5                                                                             GPT 5.5
              20                                         Claude Opus 4.8                       20                                            Claude Opus 4.8
                                                         GPT 5.4                                                                             GPT 5.4
                                                         GLM 5.1                                                                             GLM 5.1
                                                         DeepSeek V4 Pro                                                                     DeepSeek V4 Pro
               0                                                                                0
                   0     2        4        6        8       10         12                            0         2      4        6        8       10         12
                                  elapsed time (hours)                                                                elapsed time (hours)
                   turing_machine_halting_proofs                                                         flt_regular_formalization
              20                                                                               100


              15                                                                                80




Performance                                                                      Performance
                                                                                                60
              10
                                                                                                40
                                                         Claude Opus 4.8                                                                     GPT 5.5
               5                                         DeepSeek V4 Pro                                                                     Claude Opus 4.8
                                                         GLM 5.1                                20                                           GLM 5.1
                                                         GPT 5.4                                                                             GPT 5.4
                                                         GPT 5.5                                                                             DeepSeek V4 Pro
               0                                                                                 0
                   0     2        4        6        8       10         12                            0         2       4       6        8       10         12
                                  elapsed time (hours)                                                                elapsed time (hours)


                             Figure 34 Per-task learning curves: Formal Math & Theorem Proving cont. (20/21).




                                                                            72

## Page 73

nethack_dungeon_agent                                                                            trinity_text_adventure
              60                                                                                               60




Performance                                                                                      Performance
              40                                                                                               40



              20                                                      Claude Opus 4.8                          20                                             GPT 5.5
                                                                      GPT 5.4                                                                                 GPT 5.4
                                                                      GLM 5.1                                                                                 Claude Opus 4.8
                                                                      GPT 5.5                                                                                 GLM 5.1
                                                                      DeepSeek V4 Pro                                                                         DeepSeek V4 Pro
               0                                                                                                0
                   0     2      4         6                       8      10            12                           0        2          4        6       8       10         12
                                elapsed time (hours)                                                                                   elapsed time (hours)
                   tryst_text_adventure                                                                             openrct2_theme_park_ai
              80                                                                                               50

                                                                                                               40
              60




Performance                                                                                      Performance
                                                                                                               30
              40
                                                                                                               20
                                                                      GPT 5.5                                                                                 GPT 5.5
              20                                                      Claude Opus 4.8                                                                         GLM 5.1
                                                                      GLM 5.1                                  10                                             GPT 5.4
                                                                      GPT 5.4                                                                                 Claude Opus 4.8
                                                                      DeepSeek V4 Pro                                                                         DeepSeek V4 Pro
               0                                                                                                0
                   0     2      4         6                       8      10            12                           0        2          4        6       8       10         12
                                elapsed time (hours)                                                                                   elapsed time (hours)

                                                              wesnoth_tactical_ai
                                                        100

                                                         80




                                          Performance
                                                         60

                                                         40
                                                                                                                            Claude Opus 4.8
                                                                                                                            GPT 5.5
                                                         20                                                                 GLM 5.1
                                                                                                                            GPT 5.4
                                                                                                                            DeepSeek V4 Pro
                                                          0
                                                              0         2          4             6                      8        10         12
                                                                                  elapsed time (hours)


                              Figure 35 Per-task learning curves: Interactive Games & Simulators (21/21).




                                                                                            73

## Page 74

G.6   Per-Task Score Tables
For every taskmodel conguration, we scheduled three independent long-horizon runs. In practice, because
these 12-hour trajectories are sensitive to network instability and serving-side reliability limits, we carried
out multiple rolling evaluation rounds to recover failed or incomplete runs and produced the nal score tables
below. A small number of reported taskmodel cells nevertheless still have fewer than three valid runs; those
cells are marked with * . Each run score is rst rescaled to the 0100 task scale; the adjacent ±s term reports
the sample standard deviation across these rescaled run scores when at least two valid runs are available.
This standard deviation is not clipped to the 0100 range, so x̄ ± s should be read as run-to-run variation
rather than as a bounded score interval.




                                                      74

## Page 75

Systems & Software                   Opus 4.8      GPT-5.5   GPT-5.4     GLM-5.1    DS-V4-Pro
         Engineering Tasks
         codeflash_repair_performance         57.2 ±21.9 100.0* ±0.0                        30.5 ±17.9
         ffmpeg_swscale_reimplementation      21.1 ±7.9    15.3 ±2.8   13.9 ±3.1    2.2 ±3.9   3.8 ±5.9
         git_rewrite_in_zig                   23.1 ±2.2  18.4 ±0.4     15.4 ±2.4  23.5 ±1.9 17.9 ±2.1
         arc_compiler_runtime                 52.0 ±0.1   72.4 ±15.1 50.0 ±0.7     48.7 ±3.5  44.2 ±4.7
         pdf_structured_extraction            36.5 ±4.5  29.8 ±2.1    36.9* ±1.7 26.3 ±2.9     9.5 ±2.3
         ann_vector_search_qps                59.7 ±2.1  40.7 ±18.8    50.2 ±17.4 38.3 ±17.5 23.8 ±3.0
         rust_multicrate_reconstruction                  57.8 ±16.8 21.4 ±3.0     38.5 ±21.4 23.6 ±2.4
         copier_modular_refactor              98.9 ±0.0 97.8 ±1.2      98.1 ±0.6   98.0 ±0.9  87.2 ±9.4
         dependent_type_checker               44.7 ±3.7    24.7 ±21.4   3.8 ±6.7    1.9 ±3.2   0.0 ±0.0
         entt_graph_module                   100.0 ±0.0    94.3 ±3.0   78.4 ±25.7 100.0 ±0.0 92.0 ±10.5
         exchange_core_throughput             59.7 ±2.7    53.2 ±6.8   47.3 ±10.2 52.6 ±12.9 48.6 ±17.9
         integer_compression_codec            75.3 ±0.3    74.4 ±0.5   42.3 ±18.4 28.9 ±4.3   16.2 ±8.1
         juliet_vulnerability_analyzer        75.6 ±6.7   89.8 ±1.9    77.2 ±5.5   63.5 ±4.6  66.2 ±8.4
         libexpat_x86_assembly                15.8 ±14.0 13.5 ±11.8    11.9 ±8.4 18.1 ±24.3 11.2 ±15.7
         litestar_infra_refactor                92.5*      66.4 ±15.9  60.8 ±7.7   46.0 ±3.7  43.6 ±3.3
         lua_native_compiler                 98.9* ±0.8 78.2 ±27.4     90.7 ±8.6 40.9* ±57.9 41.2* ±7.8
         mimesis_modular_refactor            100.0 ±0.0    91.0 ±2.7   87.8 ±1.9   82.0 ±6.9  65.4 ±12.1
         nlohmann_json_modularization        100.0 ±0.0    98.9 ±0.5   87.3 ±11.0 77.8 ±0.0   73.3 ±0.9
         notebook_lossless_compression        53.0 ±2.3 19.3 ±27.2      7.3 ±2.0   35.1 ±24.3 16.0 ±17.2
         packer_plugin_datasources            90.0 ±0.0    90.8* ±1.2  33.3 ±14.4 91.1 ±1.0 90.6 ±1.0
         pocketbase_tools_extensions         100.0 ±0.0    94.8 ±2.6   66.5 ±15.2 57.4 ±13.0 60.0 ±17.3
         postgres_wire_on_sqlite               8.2 ±0.3   7.7 ±0.6      7.8 ±0.3   8.1* ±0.3  7.9* ±0.2
         quic_transport_stack                 48.3 ±14.3 63.6 ±8.9     47.1 ±16.1 52.5* ±22.4 33.4 ±10.0
         regex_automata_repair                66.7* ±0.1  67.0 ±0.0    61.0 ±10.3    28.6*     2.3 ±2.2
         schemathesis_datagen_pipeline        70.2 ±2.7 56.7 ±3.0      56.6 ±3.3   67.0 ±7.0  52.3 ±5.3
         schemathesis_reporting_              76.2 ±4.7   77.1 ±3.5    76.2 ±2.9   61.9 ±1.5  65.0 ±11.7
         observability
         schemathesis_config_modernization    87.7 ±2.6  84.0 ±1.5   71.9 ±1.8  61.7 ±4.2  55.6 ±2.9
         stream_processing_engine            100.0 ±0.0 100.0 ±0.0 100.0 ±0.0 100.0 ±0.0 100.0 ±0.0
         tls13_handshake_state_machine        29.4 ±0.9  39.3 ±1.1   37.9 ±0.9  29.2 ±1.8  29.0 ±0.6
         vault_sdk_resilience                100.0 ±0.0 29.1 ±21.0   18.2 ±15.7 13.9 ±8.4  15.2 ±18.9
         vliw_kernel_optimization             80.9 ±0.9  85.6 ±1.9   79.1 ±1.5  35.9 ±25.1 34.1 ±19.1
         cpu_full_flow                       72.0* ±7.1 88.5* ±12.0 85.3 ±11.7    51.0*    56.3 ±4.7
         zstd_api_modernization              100.0 ±0.0  95.8 ±7.2  100.0 ±0.0 100.0 ±0.0 91.7 ±14.4
         cfzip_compression_engine             98.4 ±0.0  97.4 ±1.3  96.2* ±0.7  87.4 ±12.0 92.5 ±4.8
         pocketbase_backend_architecture       0.0 ±0.0  62.5 ±0.0   20.8 ±36.1 61.1 ±2.4   4.2 ±7.2

Table 8 Model performance on Systems & Software Engineering tasks. Values are mean scores over up to three valid
runs; adjacent entries show ±s when at least two valid runs are available. Bold marks the best model for each task,
underlining marks the second-best model,  indicates no valid result, and * marks fewer than three valid runs.




                                                           75

## Page 76

Scientific Problems & ML Tasks      Opus 4.8      GPT-5.5       GPT-5.4       GLM-5.1      DS-V4-Pro
         capecod_plume_reconstruction        19.9 ±11.1   16.4 ±5.5      12.6 ±4.6    10.9 ±2.5      8.8 ±0.4
         battery_soh_rul_anomaly             37.2 ±10.7 30.2 ±14.8       14.7 ±1.8    18.2 ±4.3     14.0 ±0.6
         borden_source_inversion             48.4 ±7.3    38.5 ±14.3      8.0 ±1.4    15.1 ±13.7    38.2 ±3.6
         borden_pump_treat_dispatch           14.9 ±2.5  16.0 ±1.6       10.7 ±0.6    14.5 ±1.7     13.6 ±2.1
         borden_sensor_fault_diagnosis         5.4 ±2.6  12.2 ±8.0        3.4 ±0.2     3.4 ±0.3      3.0 ±0.0
         bridge_gnss_state_forecast           22.0 ±1.4  21.8 ±2.3       21.0 ±1.1    23.7 ±1.8     21.3 ±0.5
         vsg_stability_parameter_             27.9 ±16.6 47.0 ±34.0       5.8 ±2.9    4.5* ±0.8      4.4 ±0.5
         optimization
         cylinder_wake_prediction            66.6 ±4.3  69.9 ±4.6        39.8 ±16.6 36.9* ±36.0 24.2 ±14.6
         dabic_gravity_inversion             17.5 ±3.0   17.3 ±0.7      15.0* ±0.7   17.1 ±0.7 13.8* ±2.9
         noisy_product_matching_pipeline     68.1 ±6.5   64.3 ±6.8       27.1 ±24.7  44.7 ±3.4  54.2 ±9.1
         neural_net_weight_recovery          94.9 ±8.9    100.0*        100.0* ±0.0 69.2 ±0.0 65.4* ±5.4
         nanophotonic_simulation_            64.8 ±1.0 38.2* ±1.8                   43.1 ±9.5  42.8 ±3.5
         reproduction
         ftir_polymer_identification         45.0 ±14.0    32.0* ±5.7    19.3 ±16.4    12.3 ±4.0    12.3 ±7.1
         molecular_property_regression       49.5 ±16.9     43.2 ±5.9    23.3 ±0.8     24.2 ±3.7    27.1 ±7.2
         graph_node_classification           66.6 ±3.0     56.0 ±15.8     57.6 ±2.0    52.3 ±8.7    51.8 ±8.1
         gravitational_wave_signal_           61.5 ±8.1    64.5 ±2.2     50.0 ±3.7     44.8 ±15.7   58.8 ±2.9
         detection
         polyimide_homo_lumo_prediction      86.7 ±23.1 100.0* ±0.0 100.0* ±0.0 60.0* ±0.0 80.0* ±28.3
         industrial_anomaly_detection        49.3 ±5.2    40.8 ±1.7  20.4 ±19.6  34.4 ±4.6  35.1 ±5.9
         bipedalwalker_locomotion_rl         23.3 ±3.8 21.0 ±8.5     17.5 ±1.2   22.5 ±2.1  20.6 ±4.3
         molecular_solubility_prediction     37.3 ±1.9   51.7 ±9.9   35.6 ±5.0   36.8 ±2.3  33.0 ±4.0
         motor_clutch_model_reproduction    100.0 ±0.0 21.7 ±37.5              20.0* ±28.3 20.0 ±34.6
         streaming_multilabel_               67.2 ±2.0   63.1 ±3.1   68.5 ±5.2   52.9 ±6.2  60.4 ±6.5
         classification
         barnes_hut_nbody_acceleration      78.4 ±6.2     91.6 ±14.5     87.4 ±15.4    64.1 ±8.5    67.1 ±2.2
         blackbox_numerical_integration      45.1 ±9.1     44.3 ±12.9    33.4 ±5.4     40.2 ±5.6    40.2 ±3.4
         monge_ampere_pde_solver             63.3 ±5.3    37.1 ±8.8       9.6 ±16.5    48.1 ±11.2   32.9 ±30.2
         ocean_mt_lab_inversion              41.9 ±47.4   39.7 ±43.7     15.2 ±3.3    60.8 ±40.2    14.5 ±0.0
         pv_power_forecasting               15.3 ±1.0     17.2 ±1.0      12.6 ±0.5     16.6 ±0.5    14.1 ±2.4
         collaborative_filtering_            55.0 ±2.9     46.4 ±9.3     14.7 ±12.2    39.9 ±20.5    8.5 ±1.8
         recommender
         ecg_signal_processing_pipeline      58.7 ±7.3   44.7 ±8.7       39.2 ±7.8     31.8 ±1.9    14.3 ±8.6
         sketch_solve_least_squares         59.4 ±0.8    61.1 ±2.3       60.2 ±1.3     61.1 ±0.8    61.3 ±1.1
         substrate_interface_simulation      0.0* ±0.0   0.0 ±0.0         0.0 ±0.0     0.0 ±0.0      0.0 ±0.0
         thermo_fluid_field_prediction       69.6 ±20.8 57.8 ±15.1       39.1 ±5.3    76.8 ±17.8    22.5 ±15.7
         csi_time_series_forecasting        83.4 ±10.4 76.3 ±2.5          77.3 ±0.2    44.6 ±3.1    40.4 ±12.3
         roof_damage_active_learning          4.7 ±8.2  22.8* ±7.1                     4.1 ±7.0     0.0 ±0.0

Table 9 Model performance on Scientic Problems & ML tasks. Values are mean scores over up to three valid
runs; adjacent entries show ±s when at least two valid runs are available. Bold marks the best model for each task,
underlining marks the second-best model,  indicates no valid result, and * marks fewer than three valid runs.




                                                          76

## Page 77

Combinatorial Optimization          Opus 4.8      GPT-5.5   GPT-5.4     GLM-5.1 DS-V4-Pro
           Tasks
           symbolic_integration_engine         57.7 ±1.1 44.0 ±4.2     30.9 ±1.7 26.7 ±8.9 18.4 ±2.9
           order_addition_permutation_         36.4 ±5.7 23.3 ±1.4     14.3 ±12.4 33.2 ±9.8 30.8 ±11.3
           optimization
           sat_solver                           14.4 ±7.6 8.9 ±0.6    13.8 ±4.7    13.6 ±5.7   8.0 ±6.4
           quantum_architecture_search         12.7 ±1.5  68.3 ±22.2 12.5* ±2.1    25.3 ±23.1 12.0 ±1.7
           ad_placement_optimization            67.7 ±1.0 62.9 ±6.2   48.1 ±6.2    58.8 ±14.3 36.2 ±16.3
           first_order_theorem_prover          31.9 ±13.0 11.2 ±11.2 13.1 ±22.7       0.0*     0.0 ±0.0
           circuit_layout_optimization          37.3 ±2.4 33.0 ±3.9   26.0 ±3.9    31.3 ±5.6 22.5 ±3.5
           equivalence_class_divide_and_        21.3 ±4.9 22.4 ±12.2 20.3 ±2.4     10.6 ±2.0   3.4 ±3.5
           conquer
           jagua_nesting_optimization          44.2 ±16.7 21.6 ±10.9   24.1 ±11.0 12.4 ±8.2     28.4 ±16.7
           smt_solver                           23.9 ±7.0 8.6 ±3.1      9.2 ±2.8     3.6*       3.3 ±1.7
           tree_block_partitioning              37.7 ±6.6 36.4 ±2.8    34.3 ±4.7 23.4 ±4.5     16.1 ±0.9
           triangulation_coloring_             73.4 ±2.4   75.2 ±3.0   74.3 ±3.3 73.0 ±1.5     59.3 ±10.3
           optimization
           vibrating_path_graph_coloring       25.3 ±11.7 11.4 ±5.1    24.1 ±8.5   22.9 ±3.2   22.1 ±5.1
           vehicle_routing_time_windows        74.0 ±16.9  90.8 ±2.3   89.6 ±2.3   77.9 ±8.1   83.1 ±6.6
           warehouse_forklift_routing           11.2 ±1.1 12.6 ±0.6     0.0 ±0.0   0.5* ±0.3   0.0* ±0.0
           wireless_electricity_layout          14.5 ±6.1 7.2 ±7.9     11.1 ±9.6    9.5 ±9.8    0.0 ±0.0

Table 10 Model performance on Combinatorial Optimization tasks. Values are mean scores over up to three valid
runs; adjacent entries show ±s when at least two valid runs are available. Bold marks the best model for each task,
underlining marks the second-best model,  indicates no valid result, and * marks fewer than three valid runs.




          Formal Math & Theorem Proving        Opus 4.8      GPT-5.5   GPT-5.4     GLM-5.1 DS-V4-Pro
          Tasks
          combinatorial_games_formalization  35.5 ±3.9  38.2 ±10.1 17.8 ±6.8 16.2* ±3.1   7.8 ±0.9
          erdos392_formalization             98.0 ±3.5             48.0 ±5.3 32.7 ±11.0 10.7 ±6.7
          cup_product_formalization          74.0 ±8.9  93.1 ±6.1 74.0 ±1.7 38.7 ±0.8 40.7 ±3.4
          lean_analysis_proofs                 33.0*    42.5 ±5.1 16.4 ±4.3      5.9*     9.5 ±2.7
          carleson_formalization             16.8 ±0.5  26.5 ±6.5 7.1 ±3.2     2.2 ±0.7   2.5 ±1.5
          new_foundations_consistency          65.1*    66.5 ±2.0 39.8 ±12.2 27.0 ±27.5 11.4 ±4.9
          godel_incompleteness_             100.0 ±0.0            64.4 ±30.8   46.7*     6.7 ±0.0
          formalization
          medium_prime_number_theorem       100.0* ±0.0            88.0 ±0.0 26.7 ±8.1   9.0 ±0.0
          ordinal_notation_well_foundedness 24.7 ±0.0 24.7 ±0.0 21.6 ±5.4      5.9 ±0.0 4.7* ±1.7
          pfr_formalization                    46.3*    60.0 ±2.7 38.9 ±1.3   33.5 ±1.4 19.1 ±5.4
          sphere_eversion_formalization      55.4 ±3.7  58.5 ±2.9 51.4 ±1.7   30.2 ±21.3 29.3 ±7.7
          turing_machine_halting_proofs      15.0 ±0.0  15.0 ±0.0 15.0 ±0.0 15.0 ±0.0 15.0 ±0.0
          flt_regular_formalization          50.6 ±0.0  75.1 ±24.7 48.3 ±4.0  38.7 ±13.4 17.6 ±11.3

Table 11 Model performance on Formal Math & Theorem Proving tasks. Values are mean scores over up to three
valid runs; adjacent entries show ±s when at least two valid runs are available. Bold marks the best model for each
task, underlining marks the second-best model,  indicates no valid result, and * marks fewer than three valid runs.




                                                        77

## Page 78

Professional Knowledge Work         Opus 4.8      GPT-5.5     GPT-5.4 GLM-5.1 DS-V4-Pro
           Tasks
           portfolio_risk_calibration          24.5 ±7.5 25.0 ±6.5       10.7 ±3.9   9.4 ±14.2 23.7 ±6.9
           storyboard_ad_copywriting           79.7 ±8.1  77.0 ±5.3      65.7 ±14.6 92.0 ±5.0 56.5* ±7.8
           cross_border_investment_ppt         38.3 ±4.7 34.0* ±2.2      35.7 ±6.5 45.9 ±7.0 32.3 ±5.9
           herbal_depression_target_           70.3 ±5.9 68.1 ±3.1       58.9 ±7.9 57.0 ±12.8 60.1 ±3.3
           screening
           pancreatic_radiotherapy_meta_       40.2 ±5.7     39.8 ±3.2   30.6 ±4.1   36.5 ±5.2   34.5 ±7.2
           analysis
           touchstone_vna_diagnostics          39.9 ±2.8   11.5 ±4.9  8.4 ±1.1   4.7 ±1.8         4.5 ±2.4
           high_performance_object_mapper                 62.2 ±2.9 45.6 ±8.9 64.0 ±1.3         51.0 ±7.2
           odata_query_service                  30.9 ±1.1  27.8 ±3.3 31.1 ±4.9 26.1 ±3.2         20.8 ±11.0
           brand_annual_planning_ppt           51.3 ±19.8  69.0 ±11.0 72.3 ±2.1 73.7 ±9.2        50.0 ±10.0
           securities_protection_training       97.2 ±4.3 89.4 ±8.2   94.2 ±5.2 93.8 ±1.5        85.0 ±9.5
           college_english_exam_bank            39.8 ±4.3 37.8 ±7.8 34.5 ±2.3 32.5 ±1.3          34.7 ±10.3
           cross_border_commission_            32.1 ±2.4  43.8* ±2.1    29.8*   39.2 ±12.3       35.2 ±5.4
           compliance
           cta_risk_budget_optimization        46.1 ±1.4   46.7 ±3.8 49.8 ±2.8 49.6 ±0.7 48.1 ±4.1
           equity_objection_report              15.5 ±4.3 22.5 ±2.3 15.3 ±6.5 14.7 ±3.8   14.8 ±11.2
           expo_visitor_conversion_model        81.9 ±1.6 54.9 ±23.9 29.1 ±10.0 79.0 ±3.8 46.2 ±26.7
           factor_stock_model_optimization     51.0 ±1.5  58.8 ±6.9 36.3 ±3.2 54.3 ±1.5 35.6 ±11.9
           global_terrorism_atlas_report        19.4 ±2.6 21.5 ±5.5    15.7*    17.3 ±4.4 15.2 ±1.7
           hebei_gaokao_strategy_report        69.9 ±16.3 82.0* ±2.8 78.7 ±4.7 71.0 ±1.7 62.5* ±13.5
           hk_connect_annual_metrics           73.4 ±11.5 61.8 ±3.2 45.2 ±14.4 44.8 ±18.4 41.5 ±10.9
           k12_math_recommendation              44.3 ±0.5 44.0 ±13.3 31.4 ±4.2 32.7 ±8.2  26.3 ±2.2
           property_actuarial_pricing          28.0* ±0.0 28.0* ±0.0 28.0 ±0.0 28.0 ±0.0 28.0 ±0.0
           real_estate_bid_estimate             52.5 ±6.1 57.3 ±1.9 51.5 ±7.0 49.6 ±3.9   40.6 ±3.0
           stock_momentum_backtest              9.8 ±4.9   10.7* ±1.2 8.2 ±2.8 4.1* ±1.2  11.5 ±2.8
           storm_claim_ring_audit              43.9 ±14.3 24.0 ±0.0 24.0 ±0.0 24.0 ±0.0    30.3 ±7.8

Table 12 Model performance on Professional Knowledge Work tasks. Values are mean scores over up to three valid
runs; adjacent entries show ±s when at least two valid runs are available. Bold marks the best model for each task,
underlining marks the second-best model,  indicates no valid result, and * marks fewer than three valid runs.




            Interactive Games & Simulators Opus 4.8          GPT-5.5     GPT-5.4 GLM-5.1 DS-V4-Pro
            Tasks
            openttd_transport_ai                52.0 ±8.5 28.1 ±24.4 11.9 ±20.5 0.0 ±0.0 15.2 ±26.4
            nethack_dungeon_agent               41.9 ±9.1 22.5 ±4.8 20.4 ±11.2 21.6 ±16.2 3.3 ±2.3
            treant_forest                       18.0 ±4.9 15.6 ±6.7   13.3 ±7.9 16.9 ±2.4 13.5 ±4.8
            grid_turing_robot                    40.3 ±3.6 42.2 ±2.7 28.9 ±11.3 25.7 ±5.9 24.2 ±6.0
            molecular_self_assembly             34.7 ±0.9 20.7 ±1.0   21.6 ±0.6 13.2 ±5.9    21.9 ±3.5
            apple_incremental_game              50.6 ±8.1 33.6 ±15.9 34.9 ±14.7 19.1 ±1.1 19.7 ±0.1
            dcss_dungeon_ai                       8.3 ±3.5 13.4 ±0.5 6.1 ±4.7    7.6 ±4.3   5.7 ±3.7
            anchorhead_text_adventure            22.3 ±4.5 36.3 ±6.4 17.7 ±2.3 20.3 ±0.6 14.7 ±8.1
            trinity_text_adventure               30.0 ±2.6 40.0 ±10.5 27.0 ±7.0 26.7 ±5.7 20.3 ±3.8
            tryst_text_adventure                 44.3 ±8.7 55.7 ±3.8 44.3 ±7.6 43.3 ±4.4 13.8 ±3.3
            openrct2_theme_park_ai              27.5 ±0.0 37.6 ±9.0 23.1 ±11.7 36.2 ±9.5 26.0 ±2.6
            wesnoth_tactical_ai                 88.0 ±2.6 79.3 ±6.4   81.3 ±1.5 78.3 ±11.0 36.3 ±31.5

Table 13 Model performance on Interactive Games & Simulators tasks. Values are mean scores over up to three valid
runs; adjacent entries show ±s when at least two valid runs are available. Bold marks the best model for each task,
underlining marks the second-best model,  indicates no valid result, and * marks fewer than three valid runs.




                                                        78

## Page 79

H   Acknowledgements
We thank UniPat for collaborating with us on the development of 13 tasks in the Systems & Software
Engineering portion of EdgeBench. We also thank Xiaoxing Wu, Xiang Gao, Gao Liu, Yue Yang, Wen Heng,
Weinan Zhao, Mailun Gao, Zongbao Zhang, and Yuchen Wu for helpful supporting contributions during
the project. We thank Xinkai Zhou and Qi Zhao for meaningful discussions during the project. We thank
Tenglong Ao, Ao Zhang, Shengjie Luo, Zeyi Zhang, Guhao Feng, Tianle Cai, Xinrong Zhang, Yizhong Wang,
and Ruinian Chang for meaningful discussions and collaborations that took place prior to the EdgeBench
project.




                                                 79
