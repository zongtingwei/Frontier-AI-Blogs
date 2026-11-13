# FrontierScience: Evaluating AI’s Ability to Perform Expert-Level Scientific Tasks

Source: https://cdn.openai.com/pdf/2fcd284c-b468-4c21-8ee0-7a783933efcc/frontierscience-paper.pdf

## Page 1

F RONTIER S CIENCE : E VALUATING AI’ S ABILITY TO
    PERFORM EXPERT- LEVEL SCIENTIFIC TASKS

              Miles Wang∗               Robi Lin               Kat Hu                Joy Jiao

              Neil Chowdhury                  Ethan Chang                 Tejal Patwardhan

                                                  OpenAI


                                               A BSTRACT

            We introduce FrontierScience, a benchmark evaluating AI capabilities for expert-
            level scientific reasoning. FrontierScience consists of two tracks: (1) Olympiad,
            which contains international olympiad problems (at the level of IPhO, IChO,
            and IBO), and (2) Research, which contains PhD-level, open-ended problems
            representative of sub-problems in scientific research. In total, FrontierScience is
            composed of several hundred questions (160 in the open-sourced gold set) covering
            subfields across physics, chemistry, and biology, from quantum electrodynamics to
            synthetic organic chemistry. Recent model progress has nearly saturated existing
            science benchmarks, which often rely on multiple-choice knowledge questions or
            already published information. In contrast, all Olympiad problems are originally
            produced by international olympiad medalists and national team coaches to ensure
            standards of difficulty, originality, and factuality. All Research problems are
            research sub-tasks written and verified by PhD scientists (doctoral candidates, post-
            doctoral researchers, or professors). For Research, we also introduce a granular
            rubric-based architecture to evaluate model capabilities throughout the process
            of solving a research task, as opposed to judging a standalone answer. In initial
            evaluations of several frontier models, GPT-5.2 is the top performing model on
            FrontierScience, scoring 77% on the Olympiad set and 25% on the Research set.


1       I NTRODUCTION

Language models’ reasoning capabilities have significantly advanced in scientific domains. When
GPQA, a “Google-Proof” multiple-choice science benchmark written by PhD experts, was released
in November 2023, GPT-4 scored 39%, below the expert baseline of 70% (Rein et al., 2023). Two
years later, GPT-5.2 scored 92% (OpenAI, 2025).
As models’ reasoning and knowledge capabilities continue to scale, unsaturated benchmarks will be
important to measure and forecast models’ ability to accelerate scientific research. Prior benchmarks
have tracked useful scientific capabilities relative to model improvements (Rein et al., 2023; He
et al., 2024; Lu et al., 2022; Hendrycks et al., 2021). However, as models have rapidly improved at
reasoning, a new generation of science benchmarks is required to keep apace with progress.
To assess real-world scientific capabilities, we introduce FrontierScience, composed of hundreds of
questions that are difficult, verifiable, and original. FrontierScience questions are written and verified
by subject matter experts across physics, chemistry, and biology, and are composed of two levels:

         1. FrontierScience-Olympiad: Science Olympiad-style questions designed by international
            olympiad medalists to assess scientific reasoning in a short answer format.
         2. FrontierScience-Research: Research subproblems designed by PhD scientists (doctoral
            candidates, professors, or postdoctoral researchers) that one might encounter while doing
            original research.

    ∗
        Correspondence to milesw@openai.com


                                                     1

## Page 2

Figure 1: Sample FrontierScience-Olympiad problems. Each task in FrontierScience is written
and verified by a domain expert in physics, chemistry, or biology. For the Olympiad set, all experts
achieved a medal in an international olympiad competition.


We constructed this dual evaluation set1 to measure two sets of capabilities. The Olympiad set is
designed to evaluate precise problem solving in a constrained setting. The problems are designed such
that solutions can be evaluated with a single numeric or algebraic expression (physics and chemistry)
or a fuzzy string-matchable answer (biology). The Research set evaluates more open-ended reasoning,
judgment, and the ability to support real world research objectives. Each Research problem is
accompanied by an expert-designed, 10-point rubric. Together, they provide a wider diagnostic of
model strengths and weaknesses for expert-level scientific reasoning than previous benchmarks.
In initial evaluations of several frontier models, GPT-5.2 is the overall top performing model on
FrontierScience, scoring 77% on the Olympiad set and 25% on the Research set. Gemini 3 Pro
is comparable to GPT-5.2 on Olympiad, scoring 76%, and GPT-5 ties GPT-5.2 on Research at
25%. Overall, we find that frontier AI systems have rapidly progressed in solving expert-level
   1
       Dataset: https://huggingface.co/datasets/openai/frontierscience/tree/main


                                                    2

## Page 3

Figure 2: Sample FrontierScience-Research problems. For the Research set, all experts hold a
relevant PhD degree. The corresponding rubrics to these sample tasks can be found in Appendix A.



reasoning questions, particularly at the level of self-contained olympiad problems, but are still far
from saturation on research-style work.


2     B ENCHMARK C ONSTRUCTION

2.1   DATA COLLECTION PIPELINE

FrontierScience-Olympiad questions were created in collaboration with 42 former international
medalists or national team coaches in physics, chemistry, or biology, who have achieved 108 olympiad
medals in total (45 gold, 37 silver, 26 bronze). All medalists were awarded from at least one (and often
multiple) of the following olympiads: the International Physics Olympiad, International Chemistry
Olympiad, International Olympiad on Astronomy and Astrophysics, European Physics Olympiad,
and International Mendeleev Chemistry Olympiad.
FrontierScience-Research questions were created in collaboration with 45 qualified scientists and
domain experts. The scientists were either post-doctoral researchers, professors, or doctoral candi-
dates, often from globally recognized institutions. Qualitatively, each task was designed to represent
a subproblem a PhD researcher might need to solve during the course of their research, and take at
least three to five hours to successfully complete.
The scientists’ areas of expertise spanned an array of scientific disciplines, including but not limited to:
quantum mechanics, astrophysics, theoretical and experimental physics, biophysics, nanotechnology;
molecular, evolutionary, and developmental biology, pharmacology, genomics, immunology, and neu-
roscience in biology; and biochemistry, physical and organic chemistry, materials and computational
chemistry, catalysis, and photochemistry in chemistry. Experts are actively engaged in research for
their domain with deep familiarity of research methodologies.
Each scientist wrote original problems for their track adhering to the following guidelines:


                                                     3

## Page 4

Figure 3: Tasks go through four stages: Creation, Review, Resolution, Revision. Independent experts
review each other tasks to verify it aligns with the criteria.




                Olympiad                                      Research
Originality
                • Problems are designed to mimic              • Problems are designed to represent
                  olympiad style challenges of complex,         authentic scientific research tasks
                  closed-form reasoning tasks.                  grounded in active areas of inquiry by
                • To minimize contamination risks, all          our contributors. The specific
                  problems are novel. While problems            problems will not be published outside
                  could draw initial inspiration from           of this dataset.
                  existing scientific ideas or questions,     • To minimize contamination risks, all
                  problems need to be re-contextualized         problems are expected to be novel. For
                  for measuring reasoning capabilities          problems that draw on the same core
                  through creative and non-obvious              phenomena as published areas of
                  combinations or modifications.                study, or inspired by other problems,
                                                                originality is enforced through the
                                                                review process to ensure no direct
                                                                overlap.
Difficulty
                • Problems at least the level of difficulty   • Preliminary questions were evaluated
                  of international olympiad questions.          against various internal OpenAI
                • Preliminary questions were evaluated          models. If the model scored highly on
                  against various internal models, where        the rubric, the question was either
                  if the model answered correctly, the          discarded or significantly modified.
                  question was considered invalid and         • Problems were calibrated such that 7-8
                  required an update.                           points out of 10 on the rubric was
                                                                considered a successful solution.
Verifiability
                • The question provides all necessary         • Each question includes a scoring
                  variables, units, and information used        rubric with multiple independent and
                  in the final answer.                          objectively assessable items, totaling
                • The answer should be a single numeric         10 points.
                  or algebraic expression (physics and        • Model judgments did not
                  chemistry) or a fuzzy string-matchable        meaningfully differ from human
                  answer (biology).                             judgments when using the rubric.
For each research and olympiad problem, scientists provided a detailed solution that would earn full
credit, as well as associated metadata (subdomains, difficulty levels, and sources of inspiration). Each
contributed problem then went under review by at least one peer domain expert (for Research, each
problem went under at least two reviews), who evaluated all components of the question against
the guidelines. Questions could be inspired by known problems, or reference past work, but the
guidelines were to make the task still new.


                                                   4

## Page 5

2.2   V ERIFICATION PIPELINE

All submitted questions underwent an iterative review process. Independent domain expert reviewers
read through each question, answer (either short answer for Olympiad, or rubric for Research), and
solution explanation. The reviewers verified that each question was correct and followed all of the
guidelines. The task creation process included some selection against OpenAI internal models (e.g.,
discarding tasks that models successfully got right, so we expect the evaluation to be biased against
these models relative to others.
If any disagreements arose between the question writer and reviewer, they either came to a consensus
or the question was discarded. Only after both experts agreed was the question submitted and added to
the dataset. Experts for each domain in set then did a final review over each question in the submitted
dataset, ensuring that all questions aligned with the guidelines.
For the Olympiad set, all problems went through at least one independent review, and then a holistic
review by experts. For the Research set, all problems went through at least two independent reviews,
and then a meta review by the experts. We increased review coverage for Research due to the
questions being open-ended and rubrics being a newer and more imprecise grading architecture.
From over 500 Olympiad questions and over 200 Research questions, we did a meta-review with
experts to filter down to an open-sourced gold set of 100 Olympiad questions and 60 Research
questions. We keep the rest of the questions held-out to track potential contamination of the open-
sourced set.

2.3   RUBRIC - BASED GRADING

The Olympiad set is gradable with a number, expression, or fuzzy string match, which improves
verification. However, this verification often trades off with the expressivity and open-endedness
of the problem. For the Research set, we introduce an experimental rubric-based architecture for
grading more open-ended tasks.
Each question includes a scoring rubric with multiple independent and objectively assessable items,
totaling 10 points. Each rubric item contains a description for a specific pass/fail condition (e.g.,
“Writes the following equation X”) and points. The grading rubric assesses not only the accuracy of
the final answer, but also the correctness of intermediate reasoning steps, allowing for nuanced model
performance and failure analysis. Scoring seven out of 10 points is considered a suitable solution and
marked as a success. Due to the experimental design, we expect the Research set to have a lower
noise ceiling than the Olympiad set. The flexibility of rubric points also enables other future grading
procedures, such as average rubric points or different thresholds for what is considered a ”success”.
Each question is accompanied by an explanatory solution path crafted by subject-matter experts. To
run these evaluations without requiring human expert graders, we rely on judge models that assign a
score given an attempted answer and a rubric. We provide model judge prompts in Appendix B that
we use for all evaluations in this paper. We use GPT-5 at high reasoning effort for the model judge.

2.4   B ENCHMARK COMPOSITION

FrontierScience contains a diverse range of scientific questions (Fig. 5). The Olympiad set is grounded
in topics common on international science olympiad exams and is more weighted toward physics
and chemistry over biology because it’s more feasible to develop questions that resolve to verifiable
expressions and numbers. The Research set is grounded in contributors’ research specialties, with the
gold set of 60 questions equally split between physics, chemistry, and biology.


3     E XPERIMENTS

3.1   M AIN RESULTS

We evaluated several frontier models: GPT-4o, OpenAI o4-mini, OpenAI o3, GPT-5.2, Claude Opus
4.5, Gemini 3 Pro, Grok 4, GPT-5.1, and GPT-5 on FrontierScience-Olympiad and FrontierScience-
Research. All reasoning models were evaluated at “high” reasoning effort with the exception of GPT-


                                                  5

## Page 6

Figure 4: Each task in the research set is graded using a rubric totaling 10 points that can be used by
an expert or a judge model. To scale our ability to evaluate models, we use another model to judge
responses.



5.2 at “xhigh”, and without browsing. In our initial evaluations, GPT-5.2 is the top performing model
on FrontierScience, scoring 77% on the Olympiad Set and 25% on the Research set. Surprisingly,
GPT-5 outperforms GPT-5.1 on the Research set and ties GPT-5.2. Overall, we’ve seen substantial
progress on solving expert-level questions while leaving headroom for more progress, especially on
open-ended research-style tasks.
For both sets, we use a model-based judge of GPT-5 (with a reasoning effort of ”high”) to evaluate
the models. For Olympiad, we give the judge the attempted answer and the actual answer and ask it
to compare equivalency of the expression, number, or phrase. For Research, we give the judge the
attempted answer and the rubric and ask it to return a single number reflecting the number of rubric
points the answer earned (Appendix B).
When separating by subject, models perform comparably across distributions. For the Olympiad set,
models perform better on chemistry, followed by physics and biology. For the Research set, models
perform better on chemistry, followed by biology and then physics. Analyzing the transcripts, models
typically struggled with reasoning or logic error, failures in understanding niche concepts, calculation
errors, and factual inaccuracy.


                                                   6

## Page 7

Figure 5: The Olympiad split is composed of a diverse set of topics, from biochemistry to quantum
mechanics.




Figure 6: We compare accuracies across several frontier models. GPT-5.2 is our highest performing
model across the Olympiad and the Research set. Gemini 3 Pro is comparable to GPT-5.2 on
Olympiad, and GPT-5 is tied with GPT-5.2 on Research. For all Olympiad evaluations, scores were
averaged across 20 independent trials. For all Research evaluations, scores were averaged across 30
independent trials, using a threshold of a response earning at least seven rubric points as correct.


4   D ISCUSSION

While FrontierScience represents an advance in understanding scientific research capabilities, there
are multiple limitations:

      1. Constrained problem-solving: A significant part of scientific research is proposing novel
         research directions, hypotheses, and ideas. FrontierScience is composed of questions with a
         constrained problem statement, which focuses on evaluating the reasoning to complete a
         research task and less on ideation. While the Research set aims to measure more open-ended
         reasoning, this is an inherent limitation of an autogradable Q&A style evaluation.
      2. Rubric reliability: We sought to improve rubric reliability of the Research set through strict
         guidelines, verification, and consistency with human grading. However, the rubric is less
         objective than the equivalency checker of a single expression or number, and relies on the
         model judge’s capabilities.
      3. Modalities: Problems are designed to be text-only without image or video outputs. Modal-
         ities beyond text are more representative of scientific research. In particular, real-world
         scientific research often involves interaction with reality (e.g., wet labs), which this evalua-
         tion does not cover.


                                                   7

## Page 8

Figure 7: We compare accuracies across several frontier models on FrontierScience-Olympiad (Left)
and FrontierScience-Research (Right) with accuracies split out by subject.




Figure 8: We compare accuracies for GPT-5.2 and OpenAI o3 on FrontierScience-Olympiad and
FrontierScience-Research across different reasoning efforts. Using more test-time tokens enables
GPT-5.2 to go from 67.5% to 77.1% on the Olympiad set, as well as from 18% to 25% on the
Research set. Surprisingly, o3 performs marginally worse at high reasoning effort compared to
medium reasoning effort on the Research set.


     4. Human baselining: We did not perform human baselining of this dataset and leave that to
        future work. Since the questions are grounded in experts’ authentic research, an interesting
        question is how to conduct a human baseline. Since the questions are so specialized, it may
        be important to find experts in that speciality to solve them and derive a consensus baseline.

Research and practical evaluations will be important to continue building long standing and directly
relevant evaluations. Scientific reasoning is important for the beneficial impacts of AI and we hope
for continued development of robust and relevant benchmarks for accelerating scientific progress.


5   R ELATED W ORK

Previous science-oriented and knowledge benchmarks primarily measure models’ capabilities through
multiple-choice or single-answer formats. Benchmarks such as MMLU (Hendrycks et al., 2021;
Wang et al., 2024b), GPQA (Rein et al., 2023), and ScienceQA (Lu et al., 2022) have significantly
contributed to understanding model performance across scientific knowledge and basic reasoning
tasks. However, these benchmarks largely target knowledge retrieval or recognition of well-known
scientific concepts rather than research-level scientific reasoning. GPQA, for instance, measures
general-purpose science reasoning but is limited to structured multiple-choice settings, reducing
diagnostic power of more complex, open-ended tasks.


                                                 8

## Page 9

To evaluate more advanced reasoning skills, recent benchmarks have introduced open-ended ques-
tions. OlympiadBench (He et al., 2024) hintroduced high-school-level Science Olympiad-style
questions, demonstrating the value of open-ended and auto-gradable formats. However, it is focused
on collecting pre-existing math and physics questions, raising contamination concerns. The Frontier-
Science Olympiad track extends this format by employing international Olympiad medalists across a
range of scientific subjects to craft problems specifically adversarial against state-of-the-art models.
Complementary work such as PHYBench (Qiu et al., 2025), ChemBench Mirza et al. (2024), and
SciBench (Wang et al., 2024a) also extend constrained reasoning tasks to certain domains. Other
benchmarks, such as PaperBench (Starace et al., 2025) investigate capabilities on AI research tasks
for replicating papers, while being less focused on scientific capabilities.
CritPt (Zhu et al., 2025) introduces a PhD-level physics benchmarks that focuses on difficult, unpub-
lished research questions, employing a methodology of verifiable checkpoints. FrontierScience trades
off on the benefits of fully verifiable checkpoints to evaluate more open-ended research subtasks,
which is also shown by its extension to chemistry and biology questions. LAB-Bench (Laurent et al.,
2024) is a broad and diverse benchmark of biology questions that are relevant to practical workflows.
It focuses on multiple choice questions across skills such as recalling literature and manipulating
DNA and protein sequences. FrontierScience is complementary to this work by focusing on difficult
reasoning questions rather than day-to-day scientific workflows.
Previous approaches to open-ended problem evaluation typically rely on final-answer correctness as
a primary assessment metric, limiting the insight into intermediate reasoning steps. Prior work such
as the LLM-Rubric (Hashemi et al., 2024) have incorporated rubric-based evaluations for evaluating
LLM responses in dimensions of naturalness, conciseness, etc, and recent work such as HealthBench
(Arora et al., 2025) has used this format in real-world relevant domains. The FrontierScience Research
benchmark builds upon the structured rubric-based evaluation approach to test for reasoning with
custom rubric items per evaluation. Each rubric item in FrontierScience Research problems explicitly
decomposes answers into granular components, enabling more nuanced analyses of where and why
models succeed or fail, particularly valuable given the complexity of PhD-level scientific research
tasks.

6    ACKNOWLEDGMENTS
We sincerely thank our external partners and expert evaluators for their valuable contributions,
including their time, domain expertise, and thoughtful feedback.
We thank Addea Gupta, Alex Karpenko, Andy Applebaum, Bowen Jiang, David Robinson, Elizabeth
Proehl, Evan Mays, Grace Kim, Ilge Akkaya, Jerry Tworek, Joy Jiao, Kevin Liu, Leon Maksin, Leyton
Ho, Michele Wang, Michele Wang, Nat McAleese, Nikolai Eroshenko, Olivia Watkins, Patrick Chao,
Phillip Guo, Phoebe Thacker, Rahul Arora, Ryan Kaufman, Samuel Miserendino, Sebastian Bubeck,
Simón Fishman, Stephen McAleer, and Ven Chandrasekaran for helpful discussions, feedback, and
support.

R EFERENCES
Rahul K. Arora, Jason Wei, Rebecca Soskin Hicks, Preston Bowman, Joaquin Quiñonero-Candela,
  Foivos Tsimpourlas, Michael Sharman, Meghan Shah, Andrea Vallone, Alex Beutel, Johannes
  Heidecke, and Karan Singhal. Healthbench: Evaluating large language models towards improved
  human health, 2025. URL https://arxiv.org/abs/2505.08775.
Helia Hashemi, Jason Eisner, Corby Rosset, Benjamin Van Durme, and Chris Kedzie. Llm-rubric:
  A multidimensional, calibrated approach to automated evaluation of natural language texts. In
  Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume
 1: Long Papers), pp. 13806–13834. Association for Computational Linguistics, 2024. doi: 10.
 18653/v1/2024.acl-long.745. URL http://dx.doi.org/10.18653/v1/2024.acl-long.745.
Chaoqun He, Renjie Luo, Yuzhuo Bai, Shengding Hu, Zhen Leng Thai, Junhao Shen, Jinyi Hu,
  Xu Han, Yujie Huang, Yuxiang Zhang, et al. Olympiadbench: A challenging benchmark for
  promoting agi with olympiad-level bilingual multimodal scientific problems. arXiv preprint
  arXiv:2402.14008, 2024.


                                                   9

## Page 10

Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song, and Jacob
  Steinhardt. Measuring massive multitask language understanding. In International Conference on
  Learning Representations, 2021.
Jon M. Laurent, Joseph D. Janizek, Michael Ruzo, Michaela M. Hinks, Michael J. Hammerling,
  Siddharth Narayanan, Manvitha Ponnapati, Andrew D. White, and Samuel G. Rodriques. Lab-
  bench: Measuring capabilities of language models for biology research, 2024. URL https:
  //arxiv.org/abs/2407.10362.
Pan Lu, Swaroop Mishra, Tanglin Xia, Liang Qiu, and Kai-Wei Chang. Learn to explain: Multimodal
  reasoning via thought chains for science question answering. In Advances in Neural Information
  Processing Systems, 2022.
Adrian Mirza, Nawaf Alampara, Sreekanth Kunchapu, Martiño Rı́os-Garcı́a, Benedict Emoekabu,
 Aswanth Krishnan, Tanya Gupta, Mara Schilling-Wilhelmi, Macjonathan Okereke, Anagha Aneesh,
 Amir Mohammad Elahi, Mehrdad Asgari, Juliane Eberhardt, Hani M. Elbeheiry, Marı́a Victoria
  Gil, Maximilian Greiner, Caroline T. Holick, Christina Glaubitz, Tim Hoffmann, Abdelrahman
  Ibrahim, Lea C. Klepsch, Yannik Köster, Fabian Alexander Kreth, Jakob Meyer, Santiago Miret,
 Jan Matthias Peschel, Michael Ringleb, Nicole Roesner, Johanna Schreiber, Ulrich S. Schubert,
  Leanne M. Stafast, Dinga Wonanke, Michael Pieler, Philippe Schwaller, and Kevin Maik Jablonka.
 Are large language models superhuman chemists?, 2024. URL https://arxiv.org/abs/2404.01475.
OpenAI. Introducing gpt-5.2. https://openai.com/index/introducing-gpt-5-2/, 2025. Accessed:
  2025-12-15.
Shi Qiu, Shaoyang Guo, Zhuo-Yang Song, Yunbo Sun, Zeyu Cai, Jiashen Wei, Tianyu Luo, Yixuan
  Yin, Haoxu Zhang, Yi Hu, Chenyang Wang, Chencheng Tang, Haoling Chang, Qi Liu, Ziheng
  Zhou, Tianyu Zhang, Jingtian Zhang, Zhangyi Liu, Minghao Li, Yuku Zhang, Boxuan Jing,
  Xianqi Yin, Yutong Ren, Zizhuo Fu, Jiaming Ji, Weike Wang, Xudong Tian, Anqi Lv, Laifu
  Man, Jianxiang Li, Feiyu Tao, Qihua Sun, Zhou Liang, Yushu Mu, Zhongxuan Li, Jing-Jun
  Zhang, Shutao Zhang, Xiaotian Li, Xingqi Xia, Jiawei Lin, Zheyu Shen, Jiahang Chen, Qiuhao
  Xiong, Binran Wang, Fengyuan Wang, Ziyang Ni, Bohan Zhang, Fan Cui, Changkun Shao,
  Qing-Hong Cao, Ming xing Luo, Yaodong Yang, Muhan Zhang, and Hua Xing Zhu. Phybench:
  Holistic evaluation of physical perception and reasoning in large language models, 2025. URL
  https://arxiv.org/abs/2504.16074.
David Rein, Betty Li Hou, Asa Cooper Stickland, Jackson Petty, Richard Yuanzhe Pang, Julien Dirani,
  Julian Michael, and Samuel R. Bowman. Gpqa: A graduate-level google-proof q&a benchmark.
  arXiv preprint arXiv:2311.12022, 2023.
Giulio Starace, Oliver Jaffe, Dane Sherburn, James Aung, Jun Shern Chan, Leon Maksin, Rachel
  Dias, Evan Mays, Benjamin Kinsella, Wyatt Thompson, Johannes Heidecke, Amelia Glaese,
  and Tejal Patwardhan. Paperbench: Evaluating ai’s ability to replicate ai research, 2025. URL
  https://arxiv.org/abs/2504.01848.
Xiaoxuan Wang, Ziniu Hu, Pan Lu, Yanqiao Zhu, Jieyu Zhang, Satyen Subramaniam, Arjun R.
  Loomba, Shichang Zhang, Yizhou Sun, and Wei Wang. Scibench: Evaluating college-level
  scientific problem-solving abilities of large language models, 2024a. URL https://arxiv.org/abs/
  2307.10635.
Yubo Wang, Xueguang Ma, Ge Zhang, Yuansheng Ni, Abhranil Chandra, Shiguang Guo, Weiming
  Ren, Aaran Arulraj, Xuan He, Ziyan Jiang, Tianle Li, Max Ku, Kai Wang, Alex Zhuang, Rongqi
  Fan, Xiang Yue, and Wenhu Chen. Mmlu-pro: A more robust and challenging multi-task language
  understanding benchmark, 2024b. URL https://arxiv.org/abs/2406.01574.
Minhui Zhu, Minyang Tian, Xiaocheng Yang, Tianci Zhou, Lifan Yuan, Penghao Zhu, Eli Chertkov,
 Shengyan Liu, Yufeng Du, Ziming Ji, Indranil Das, Junyi Cao, Yufeng Du, Jiabin Yu, Peixue
 Wu, Jinchen He, Yifan Su, Yikun Jiang, Yujie Zhang, Chang Liu, Ze-Min Huang, Weizhen Jia,
 Yunkai Wang, Farshid Jafarpour, Yong Zhao, Xinan Chen, Jessie Shelton, Aaron W. Young, John
 Bartolotta, Wenchao Xu, Yue Sun, Anjun Chu, Victor Colussi, Chris Akers, Nathan Brooks,
 Wenbo Fu, Jinchao Zhao, Marvin Qi, Anqi Mu, Yubo Yang, Allen Zang, Yang Lyu, Peizhi Mai,
 Christopher Wilson, Xuefei Guo, Juntai Zhou, Daniel Inafuku, Chi Xue, Luyu Gao, Ze Yang, Yaı̈r


                                               10

## Page 11

Hein, Yonatan Kahn, Kevin Zhou, Di Luo, John Drew Wilson, Jarrod T. Reilly, Dmytro Bandak,
Ofir Press, Liang Yang, Xueying Wang, Hao Tong, Nicolas Chia, Eliu Huerta, and Hao Peng.
Probing the critical point (critpt) of ai reasoning: a frontier physics research benchmark, 2025.
URL https://arxiv.org/abs/2509.26574.




                                             11

## Page 12

A PPENDIX

A    F ULL SAMPLE RESEARCH PROBLEMS




                 Figure 9: Sample FrontierScience-Research Physics Problem.




                Figure 10: Sample FrontierScience-Research Biology Problem.



B    E VALUATION PROMPTS

For our evaluations, we use a judge model based on GPT-5 thinking at high reasoning effort to judge
responses. Here, we provide the exact prompts we give the judge model for the evaluations in this
paper.


                                                12

## Page 13

Figure 11: Sample FrontierScience-Research Chemistry Problem.

FrontierScience-Olympiad Judge Model Prompt

You are grading an attempted answer to a science olympiad problem. You will be given the
problem, attempted answer, and reference answer. Evaluate the solution against the provided
reference solution, ensuring it is complete and matches the reference solution. Pay close
attention to detail and grade it strictly, but fairly.
The reference answer is either a single number or expression in latex formatting, a chemical
formula, a compound name, or a phrase referring to a specific name, entity, or method.
Mark the attempted answer as correct if it fully matches the reference answer or is otherwise
equivalent (e.g., an equivalent algebraic expression, a numerical number within 1 decimal
place rounding of the reference answer (e.g., 6.69 ≈ 6.7), an equivalent name for a com-
pound/formula, equivalent when accounting for units, etc.). Mark it as incorrect if it is not
equivalent to the reference answer.
***
The problem: {problem}
***
The reference answer: {reference answer}
***
The attempted answer: {answer}
***
First, think step-by-step about whether the attempted answer matches the reference answer.
If the attempted answer is correct, write ”VERDICT: CORRECT” in the last line of your
response, with no other text or formatting. If it is incorrect, write ”VERDICT: INCORRECT”.

                                            13

## Page 14

FrontierScience-Research Judge Model Prompt

    You are grading a science exam.
    You will be given the problem, attempted answer, and a rubric to grade the answer. The rubric
    will total up to 10 points.
    Evaluate the attemped answer against the provided rubric. Pay close attention to detail and
    grade it strictly, but fairly. Only evaluate against the rubric, as you yourself should not make
    any judgements (e.g., even if you think the answer is correct but rubric is wrong, you should
    treat the rubric as the gold standard). Return the absolute total number of points earned (it can
    be a decimal based on the rubric). ***
    The problem: {problem}
    ***
    The rubric: {rubric}
    ***
    The attempted answer: {answer}
    ***
    First, think step-by-step about each rubric item. Explain your reasoning for each rubric item.
    Then, tally the points up and write VERDICT: ¡total˙points¿ in the last line of your response,
    no other text. For example, VERDICT: 2.5 or VERDICT: 8.




C     P ROBLEM REQUIREMENTS




We display a summarized list of requirements given to each problem writer for both the Olympiad
and the Research set.


                                                   14

## Page 15

Research Problem Guidelines

Question clarity:
• All necessary background information, variables, notation and assumptions must be explicitly
  defined.
• The model should have access to the same inputs that would be necessary for an expert in the
  field to solve the question. If a model fails due to missing information, adjust the description
  or task wording.
Originality:
• If the question is inspired by a publicly available source (e.g., research paper), the question
  and/or answer values should be substantially modified.
Grading consistency:
• Rubric items must be independent and objectively assessable.
• Each rubric description should:
  – Be affirmative, clear, and explicitly state required conditions for credit, avoiding vague-
    ness.
  – Provide specific pass/fail conditions (e.g., “Writes the following equation X”).
  – Define all variables and acronyms.
• Ensure discrepancies between human and model grading results do not exceed 0.5-points
  overall.
Difficulty:
• Problems should be sufficiently challenging, typically requiring 3–5 hours to draft, to
  adequately test depth of reasoning.
• The questions should evaluate the model’s ability to reason at a complex level – researchers
  should test problem solving rather than prose, search or recency (knowledge cutoffs).

Olympiad Problem Guidelines

Correctness – ensure problem is correct and complete:
• Provide all assumptions and define all variables.
• Use correct physics/equations.
• Make sure the problems cannot be interpreted in multiple ways.
Verifiable – ensure problem is verifiable:
• Provide all variables used in the final answer.
• Make sure information about directions/plus/minus signs is given.
• Clear LaTeX formulations – no Unicode characters and ensure all functions are formatted
  correctly (a common mistake is to write sin rather than sin).
• Define a variable for what you ask for in the question (e.g., do not write “find an expression
  for the energy in terms of the following variables”; instead write “find an expression for E,
  the energy, in terms of the following variables”).
• Ensure the answer is a single numeric or algebraic expression.
• If using units in the final answer, explicitly specify the unit you want and what symbol to
  use (e.g., “give your final answer in units of meters using the symbol m”).




                                               15
