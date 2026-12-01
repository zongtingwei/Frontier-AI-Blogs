# HyBioBench: Evaluating AI Agents on Real-World Life Science Research

Source: https://hunyuan.tencent.com/hybiobench

GitHub
Biology operates across a tightly coupled hierarchy of scales—from organismal systems, organs, and tissues down to individual cells, organelles, and macromolecular assemblies. At each level, living systems are shaped by molecular information flow (DNA, RNA, proteins, and metabolites), epigenetic and regulatory control, spatial organization, and dynamic responses to time and perturbation. A capable life science agent cannot treat these modalities in isolation. It has to connect molecular mechanisms end-to-end with cellular and tissue context, and predict how a new drug or genetic variant will alter downstream pathways and phenotypes.

Guided by this view, Tencent Hy and Tencent AI for Life Sciences Lab are introducing **HyBioBench**, one of the first agent benchmarks built directly from real-world life science research. All 19 tasks come from active problems our laboratory scientists tackle in their daily work. Spanning five domains—microbiology and genomics, single-cell and spatial omics, protein structure and interactions, genetic variants and clinical medicine, and drug and small-molecule modeling—they bring together sequences, 3D structures, single-cell and spatial transcriptomics, whole-slide histopathology, medical imaging, and clinical literature. Rather than testing clean, isolated sub-problems, HyBioBench asks agents to work like practicing scientists: starting from raw, noisy experimental data, formulating approaches, building and validating models, and reasoning under uncertainty.

HyBioBench is split into two tracks: **End-to-End Research** and **Specialized Tasks**. The 13 End-to-End Research tasks each mirror a complete research project. Starting from raw data, agents must choose methods, build and validate models, and deliver final predictions. Each task is benchmarked against an independent reference solution written by a domain expert, and a run passes only when both the primary metric and every biological sub-metric meet the expert bar. The 6 Specialized Tasks evaluate targeted capabilities—zero-shot drug ADMET (absorption, distribution, metabolism, excretion, and toxicity) ranking, protein–ligand pose and affinity ranking, complex quality assessment (with multiple sequence alignment, MSA), pedigree co-segregation grading, clinical genetic counseling, and chest X-ray interpretation—comparing models on continuous metrics alongside expert references or simple baselines where available.

## Results

Across the 13 End-to-End Research tasks (Figure 1), GPT-6 Astra and GPT-6.1 Sol lead with single-run pass rates of 78.5% and 72.3%. Qwen4-Max and Hy4 place third and fourth at 56.9% and 50.8%, followed by Kimi K3.1 Pro (41.5%), with DeepSeek V4.1 Flash 1017 and GLM-5.3 tied at 36.9%.

![01_fig1_e2e_pass.png#S#R #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/465bf271/2026112815183623_b50d99e4ece429ee18c9663aef4b5bb0.png
*!12 Figure 1. Single-run pass rates of seven frontier models across the 13 End-to-End Research tasks. The vertical dashed line marks the 100% expert reference, horizontal error bars indicate the composite single-run standard deviation (±SD), and cumulative passed / valid runs (65 runs per model) appear on the right.!*

On the 6 Specialized Tasks (Figure 2), leading models outperform the expert reference on both tasks that include one—protein–ligand pose and affinity ranking, and complex quality assessment with MSA. They also post strong results on pedigree co-segregation grading (up to 88.5%) and clinical genetic counseling (up to 95.0%). Chest X-ray interpretation shows the widest spread across models, ranging from 17.4% to 42.3%.

![02_fig2_specialized.png#S#R #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/465bf271/2026112815184124_68bcf0d6b724716baca896d2efbd8438.png
*!12 Figure 2. Model performance across the 6 Specialized Tasks. Bars show 5-run mean ±SD; vertical dashed lines mark expert references for the two tasks with dedicated expert baselines.!*

Higher pass rates come at a steep price (Figure 3). GPT-6 Astra and GPT-6.1 Sol cost a median of \$51.6 and \$12.5 per run, whereas Qwen4-Max (\$3.57, 56.9%), Hy4 (\$2.50, 50.8%), and DeepSeek V4.1 Flash 1017 (\$0.63, 36.9%) trace the Pareto frontier at lower budgets.

![03_fig3_efficiency.png#S#R #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/465bf271/2026112815184510_68094ac0fb3e3932be177aa50c7345ea.png
*!12 Figure 3. Single-run pass rate versus median API cost per run (log scale) across the 13 End-to-End Research tasks. Costs are calculated from token usage using official list prices under a uniform steady-state prompt-caching policy. The orange dashed line traces the Pareto frontier; crosshairs show pass-rate ±SD and per-run cost interquartile range (IQR).!*

## Benchmark Design

Every task in HyBioBench originates from active research at Tencent AI for Life Sciences Lab. Across all 19 tasks, we prioritized breadth across biological domains, data modalities, and modeling paradigms (Table 1).

**Table 1. HyBioBench tasks across five biological domains (19 tasks total).**

| Domain | Tasks | Included Tasks |
| --- | :---: | --- |
| **Microbiology & Genomics** | 3 | Anti-tuberculosis drug MIC prediction; plasmid reconstruction and AMR localization; biosynthetic gene cluster (BGC) identification |
| **Single-Cell & Spatial Omics** | 3 | Single-cell multiome chromatin accessibility; mouse brain spatial transcriptomics annotation; whole-slide histopathology spatial expression |
| **Protein Structure & Interactions** | 5 | Antibody epitope prediction; protein complex quality assessment; protein complex quality assessment (with MSA); proteome-wide physical interaction prediction; double-mutant combinatorial epistasis |
| **Genetic Variants & Clinical Medicine** | 5 | Exon splicing disruption; drug-metabolizing enzyme variant effects; pedigree co-segregation grading; clinical genetic counseling; chest X-ray interpretation |
| **Drug & Small-Molecule Modeling** | 3 | Protein–ligand pose and affinity ranking; five-endpoint ADMET modeling; zero-shot ADMET ranking |

### Evaluation Protocol

Benchmark scores should measure scientific capability, not artificial bottlenecks from tight timeouts, scarce compute, or brittle grading. Each task runs offline with generous resources—an 8-hour limit, dedicated CPU and memory, on-demand GPUs where needed, and standard scientific Python libraries. In practice, median runtime is under 3 hours, over 90% of runs finish within 6 hours, and all 665 runs produced valid submissions before the timeout.

Pass thresholds for the 13 End-to-End Research tasks were locked before evaluating any model. Combining the multi-run variance of the expert reference with test-set resampling uncertainty, each task sets its pass gate at two standard deviations below the expert mean ($R - 2\sigma$). A run passes only when the primary metric and every biological sub-metric clear their gates together. We assign binary pass gates only to the 13 end-to-end tasks whose independent expert reference sits well above simple baselines; the remaining 6 tasks—zero-shot or multimodal evaluations, plus tasks where the reference-to-baseline margin did not meet that bar—form the Specialized Tasks track and are compared directly on continuous scores.

All tasks are packaged in the open-source Harbor format, isolating ground-truth labels and grading code in a separate container with anonymized sample IDs. Train–test splits mirror real scientific generalization challenges: low-homology sequence clustering, held-out species or human organs, and molecular scaffold splits. All seven models ran at their highest supported reasoning effort (`high` for Hy4, `xhigh` for Qwen4-Max, and `max` for the rest) inside a unified Claude Code harness with a 1M-token context window, across 5 independent trials per task (665 valid runs in total).

## How Agents Solve Real Research Problems

On tasks where established bioinformatics workflows or standard features apply—modeling five ADMET endpoints, predicting spatial expression from whole-slide histology, modeling double-mutant epistasis, or reconstructing resistance plasmids—all seven models build working pipelines and post comparable pass rates. What separates frontier models is writing physical algorithms from scratch, inferring global anatomy across donors, or resisting noisy real-world annotations. Three cases across distinct domains show where those gaps emerge.

### Case 1: Antibody Epitope Prediction — Writing 3D Docking from Scratch

All seven models run in the exact same offline container with identical general-purpose libraries, yet performance diverges sharply when no specialized predictor is pre-installed. Here, agents receive 3D structures of an antigen and an antibody in independent coordinate frames and must pinpoint the true binding epitope patch.

Execution trajectories show that nearly all seven models recognize antigen surface features alone cannot distinguish between antibodies, and attempt to write 3D rigid-body docking from scratch. How far they push that implementation makes all the difference. Most stop at coarse grid-based FFT sampling with simplified scoring—or fall back on surface exposure and hydrophobicity priors in some runs—causing top-1 predictions on blind antigens to drift onto non-binding regions. GPT-6 Astra goes much further: working directly from atomic coordinates and antibody complementarity-determining region (CDR) loop geometry, it pairs fine-grained grid search with atomic-contact scoring and multi-round local rigid-body refinement, accurately recovering the binding patch (Figure 4a). Across all 34 test targets (Figure 4b), GPT-6 Astra (5/5 pass) and GPT-6.1 Sol (1/5 pass) bring the mean number of zero-overlap targets down to 7.8 and 12.0, while the other five models remain stuck between 21 and 30 and pass zero runs.

![04_fig4_epitope_prediction.png#S#R #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/465bf271/2026112815185414_7f9a6a19c763eecac86df2cf04b5f945.png
*!12 Figure 4. 3D surface comparison and test-set F1 distributions for antibody epitope prediction. (a) 3D molecular surfaces of a test antigen: input antigen surface, true binding epitope (dark blue), and top-1 predictions from GPT-6 Astra and Hy4 (green: true positive; light blue: missed residue; orange: false positive). (b) 5-run mean top-1 residue F1 sorted in descending order across all 34 test targets, with mean zero-overlap target counts shown in the legend.!*

### Case 2: Mouse Brain Spatial Transcriptomics — Cross-Donor Anatomical Localization

In the mouse brain spatial transcriptomics task, agents see only 2D cell coordinates within each section—never its anterior–posterior position in the brain—and must jointly predict cell supertype, cortical region, and cortical layer. Across the full test set (Figure 5b), models perform closely on transcriptomics-driven cell supertype F1 (0.62–0.70). Once anatomy enters the picture—cortical region, laminar depth, and joint Macro-F1—the gap opens wide: only GPT-6 Astra (5/5 pass) and GPT-6.1 Sol (3/5 pass) clear all gates, while the remaining five models fail.

Whole-brain coronal sections make the failure mode clear (Figure 5a). For this test donor, the only two labeled reference slices lie in the posterior visual cortex (dominated dorsolaterally by dark-blue VISp/VISl; Figure 5a, far left), whereas the more anterior mid-coronal test section contains orange-red somatosensory cortex (SSp/SSs) alongside emerald-green parietal association and anteromedial visual areas (VISa/am; Figure 5a, second from left). Models that fail to infer a slice's anterior–posterior coordinate from other donors' whole-brain atlases copy posterior visual cortex labels straight onto the anterior section, sending region accuracy on that slice down to roughly 20%. GPT-6 Astra and GPT-6.1 Sol instead localize each test slice globally across donors first, then register and annotate the cortex—accurately recovering both somatosensory areas and laminar layers.

![05_fig5_spatial_brain.png#S#R #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/465bf271/2026112815190170_7d7cd50deba6531ffa552301456319e9.png
*!12 Figure 5. Whole-brain coronal cortical region predictions and test-set Macro-F1 breakdown. (a) Complete coronal brain sections from the same test donor (light-gray background reflects subcortical cell density; colored dots mark Allen Mouse Brain Common Coordinate Framework [CCF] regions), shown from left to right: same-donor posterior reference slice (dark-blue VISp), mid-coronal test ground truth (orange-red SSp/SSs), GPT-6 Astra prediction (accurately recovering somatosensory cortex), and Hy4 prediction (projecting posterior visual cortex labels onto the anterior slice). (b) Four Macro-F1 metrics across all 16 test slices for seven models; horizontal dashed lines mark pass gates, and legend parentheses indicate all-gate pass counts.!*

### Case 3: Biosynthetic Gene Cluster (BGC) Identification — Resisting Small Dev-Set Overfitting

Biosynthetic gene cluster (BGC) identification requires clearing six gates at once: headline score, catalytic domains, core genes, cluster boundaries, module order, and product class. Public databases exhibit genuine annotation heterogeneity for hybrid nonribosomal peptide–polyketide (NRPS–PKS) clusters: over 70% of hybrid clusters in the training set label PKS synthases as core genes, whereas sampling variation brings that share down to roughly half in the small development set. Faced with the same data, the seven models fall into three distinct camps:

> **Three Ways Models Handled Annotation Noise**
>
> 1. **Overfitting the small dev set:** On a representative hybrid PKS–NRPS test locus, GPT-6 Astra's upstream hidden Markov model (HMM) detects every catalytic domain inside the Type I PKS synthase `g0004` (orange blocks, bottom track of Figure 6a). To squeeze out extra points on the small dev set, however, it adds a downstream rule that filters PKS synthases out of hybrid clusters—dropping `g0004` and truncating the predicted boundary from `[4, 7)` to `[5, 7)`. Across five runs, GPT-6 Astra clears both the headline score and catalytic-domain F1, yet misses core-gene F1 every time (0/5 pass). GPT-6.1 Sol falls into the same trap, passing only 1/5 runs (Figure 6b).
> 2. **Calibrating with group cross-validation:** Qwen4-Max (3/5 pass) and Hy4 (2/5 pass) calibrate their custom HMMs and downstream classifiers via homology-grouped cross-validation without adding dev-set filtering rules. On the representative locus, Hy4 retains `g0004` and recovers the exact reference boundaries (Figure 6a, middle track; Figure 6b, rightmost two columns).
> 3. **Upstream domain-detection bottleneck:** Kimi K3.1 Pro (0/5), DeepSeek V4.1 Flash 1017 (1/5), and GLM-5.3 (1/5) pass the core-gene and boundary gates in several runs, but weaker catalytic-domain precision pulls domain F1 below threshold, holding down overall pass rates (Figure 6b, second column).

Across all evaluation runs (Figure 6b), nearly 90% of failing trials actually clear the headline score, only to miss a biological sub-metric such as catalytic domains, core genes, or cluster boundaries.

![06_fig6_bgc_identification.png#S#R #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/465bf271/2026112815191645_dec692d071ed3c1311719f95d37fd16c.png
*!12 Figure 6. Cluster boundary predictions and per-gate scores for seven models on BGC identification. (a) Three-track view of a representative hybrid PKS–NRPS test locus (internal blocks colored by catalytic domain: orange for PKS, green for NRPS, purple for thioesterase TE): top track, reference core genes and cluster boundary; middle track, Hy4 prediction (retaining all core genes and exact boundary); bottom track, GPT-6 Astra prediction (detecting PKS domains inside g0004 but dropping it via downstream filtering, truncating the cluster boundary). (b) Score distributions across four key gates (module order and product class pass in all 35/35 runs; large circles indicate 5-run means, vertical bars show min–max ranges, light dots mark individual runs, horizontal dashed lines show pass gates, and legend parentheses report runs passing all six gates).!*

## What These Scores Mean in Practice

A pass rate alone doesn't tell you what an agent can actually deliver in a lab. To ground these scores in real research capability, scientists at Tencent AI for Life Sciences Lab reviewed Hy4's outputs across all 19 tasks and grouped them into three tiers (Table 2).

**Table 2. Practical research capability of Hy4 across all 19 tasks.**

| Capability Tier | Tasks Covered | Hy4 Performance & Capability Boundaries |
| --- | --- | --- |
| **At or above expert level (4 tasks)** | Whole-slide histopathology spatial expression; double-mutant combinatorial epistasis; plasmid reconstruction and AMR localization; five-endpoint ADMET modeling | Passes the expert threshold in all 5/5 runs. Mean performance exceeds the expert reference on double-mutant combinatorial epistasis and whole-slide spatial expression, handling full slides independently and generalizing to unseen organs with reliable, ready-to-use outputs. |
| **Graduate researcher level (10 tasks)** | Exon splicing disruption; proteome-wide physical interaction prediction; protein complex quality assessment; protein complex quality assessment (with MSA); protein–ligand pose and affinity ranking; biosynthetic gene cluster (BGC) identification; anti-tuberculosis drug MIC prediction; drug-metabolizing enzyme variant effects; zero-shot ADMET ranking; clinical genetic counseling | Independently handles data cleaning, leakage-free validation, feature engineering, and multi-model iteration, delivering reliable results on exon splicing disruption (4/5 pass), proteome-wide PPI (3/5 pass), and clinical genetic counseling (junior practitioner level). Main limits are run-to-run variance and edge-case review, making it best suited as a strong research assistant. |
| **Not yet autonomous (5 tasks)** | Antibody epitope prediction; mouse brain spatial transcriptomics annotation; single-cell multiome chromatin accessibility; pedigree co-segregation grading; chest X-ray interpretation | Handles foundational steps such as cell-type identification, single-modality analysis, and tabular extraction, but shows clear gaps in atomic-level 3D physics, whole-brain anatomical registration, cross-modal anchor checks, pedigree figure–text alignment, and clinical radiology. |

Compared with closed-source frontier models, Hy4 already approaches the top tier on structured modeling and initial screening—at a fifth to a twentieth the per-run cost of the GPT-6 series. The remaining gaps concentrate in fine-grained 3D physical computation, cross-modal spatial registration, and run-to-run stability across long reasoning chains: on several tasks, Hy4's best run nears the expert reference, while occasional variance pulls down its five-run average. Even closed-source frontier models hit clear ceilings. Take GPT-6.1 Sol: on plasmid reconstruction, whole-slide histology, combinatorial epistasis, protein interactions, and exon splicing, it performs at the level of a senior Ph.D. student or postdoc, with deeper and steadier execution on 3D refinement and cross-donor localization. Yet on BGC core-gene boundaries, unfamiliar protein families, pedigree figure–text alignment, and clinical chest X-rays, it still suffers from misses and local overfitting—stopping short of an independent domain expert.

Across all 19 tasks, the takeaway for day-to-day dry-lab work is remarkably consistent: routine engineering and iterative modeling are already largely automatable, whereas the core judgments that set research direction and verify scientific reliability still belong firmly to human scientists.

## What's Next

Life science agent benchmarks have proliferated over the past three months, yet building evaluations that genuinely move the field forward remains difficult: scores are easily skewed by tight compute budgets or brittle grading, and lasting impact depends on transparent tasks and environments that the community can reproduce and build on. Moving forward, we are focusing HyBioBench on two priorities.

**Open benchmarks for a reproducible community.** We will open-source our task definitions, evaluation code, and runtime environments in stages in our [GitHub repository](https://github.com/Tencent-Hunyuan/HyBioBench), along with instructions for obtaining and building each dataset under its original license. As frontier models begin to saturate routine modeling tasks, we will continue adding harder problems to build a more comprehensive evaluation suite for the life sciences.

**Richer research environments and wet-lab validation.** In the next phase, we will move beyond standalone offline containers into open collaborative settings connected to specialized scientific models and research software—testing hypothesis generation, experimental design, and tool coordination under conditions closer to real lab work. Dry-lab scores are only the starting point: we look forward to partnering with universities, research institutes, and biopharma teams to bring agents into real wet-lab workflows.
