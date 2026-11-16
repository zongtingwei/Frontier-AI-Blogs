# Towards Robust Mathematical Reasoning

Source: https://arxiv.org/pdf/2511.01846

## Page 1

2025-11-4




                                        Towards Robust Mathematical Reasoning
                                        Thang Luong⋄ , Dawsen Hwang* , Hoang H. Nguyen*† , Golnaz Ghiasi* , Yuri Chervonyi* , Insuk Seo*† , Junsu
                                        Kim* , Garrett Bingham, Jonathan Lee, Swaroop Mishra† , Alex Zhai, Clara Huiyi Hu, Henryk Michalewski,
                                        Jimin Kim† , Jeonghyun Ahn† , Junhwi Bae† , Xingyou Song, Trieu H. Trinh, Quoc V. Le, Junehyuk Jung⋄
                                        ⋄ Corresponding authors, * Core and equal contributors, † Work previously conducted under Google DeepMind



                                        Finding the right north-star metrics is highly critical for advancing the mathematical reasoning capabilities of
                                        foundation models, especially given that existing evaluations are either too easy or only focus on getting correct
                                        short answers. To address these issues, we present IMO-Bench, a suite of advanced reasoning benchmarks, vetted
                                        by a panel of top specialists and that specifically targets the level of the International Mathematical Olympiad
                                        (IMO), the most prestigious venue for young mathematicians. IMO-AnswerBench first tests models on 400 diverse




arXiv:2511.01846v1 [cs.CL] 3 Nov 2025
                                        Olympiad problems with verifiable short answers. IMO-Proof Bench is the next-level evaluation for proof-writing
                                        capabilities, which includes both basic and advanced IMO level problems as well as detailed grading guidelines to
                                        facilitate automatic grading. These benchmarks played a crucial role in our historic achievement of the gold-level
                                        performance at IMO 2025 with Gemini Deep Think (Luong and Lockhart, 2025). Our model achieved 80.0% on
                                        IMO-AnswerBench and 65.7% on the advanced IMO-Proof Bench, surpassing the best non-Gemini models by large
                                        margins of 6.9% and 42.4% respectively. We also showed that autograders built with Gemini reasoning correlate
                                        well with human evaluations and construct IMO-GradingBench, with 1000 human gradings on proofs, to enable
                                        further progress in automatic evaluation of long-form answers. We hope that IMO-Bench will help the community
                                        towards advancing robust mathematical reasoning and release it at https://imobench.github.io.


                                        1. Introduction
                                        The field of artificial intelligence, particularly
                                        large language or foundation models, has demon-
                                        strated remarkable progress in mathematical rea-
                                        soning capabilities. Many popular benchmarks
                                        such as GSM8K (Cobbe et al., 2021), MATH
                                        (Hendrycks et al., 2021), and the recently pop-
                                        ular AIME have approached saturation, limiting
                                        their usefulness in differentiating model perfor-
                                        mances. The problems in these datasets often rely
                                        on a limited set of techniques and do not always
                                        require the deep, multi-step reasoning needed
                                        to truly evaluate AI mathematical reasoning. In-
                                        deed, relying on final answer matching, even in
                                        recent benchmarks such as FrontierMath (Glazer
                                        et al., 2024) and Humanity’s Last Exam (Phan
                                        et al., 2025), is not entirely reliable. It could lead
                                                                                                                Figure 1 | IMO-Proof Bench, a benchmark in IMO-
                                        to AI systems that are good at guessing answers
                                                                                                                Bench, for measuring proof-writing capabilities.
                                        but do not exhibit robust reasoning.
                                                                                                                We demonstrated high correlations between hu-
                                          To address these shortcomings, we propose                             man and automatic evaluations on a variety of
                                        IMO-Bench, a suite of benchmarks that focus on                          public models, including our IMO-gold model.
                                        robust reasoning at the level of the International                      See §3 and §5.3 for more details.
                                        Mathematical Olympiad (IMO), the world’s most
                                        celebrated arena for young mathematicians. The                          problems, which require not only rigorous multi-
                                        IMO is selected due to its notoriously difficult                        step reasoning but also a high degree of novelty,
                                                                                                                going beyond the simple application of known

                                        Corresponding author(s): thangluong@google.com, junehuyk@google.com
                                        External affiliations: Georgia Institute of Technology (Hoang Nguyen), Seoul National University (Insuk Seo, Junsu Kim, Jimin Kim), Microsoft
                                        (Swaroop Mishra), Massachusetts Institute of Technology (Jeonghyun Ahn, Junhwi Bae), Brown University (Junehyuk Jung).
                                        © 2025 Google DeepMind. All rights reserved

## Page 2

Towards Robust Mathematical Reasoning



formulas. Such characteristics make IMO an ex-              model and the best open-weight model by a large
cellent testbed for assessing reasoning capability.         margin of 6.9% and 19.2% respectively. The ad-
IMO-Bench covers three different tasks as summa-            vanced IMO-Proof Bench is much more challeng-
rized in Table 1 and all problems were vetted by            ing. Our IMO-gold model scored 65.7%, whereas
a panel of IMO medalists1 and mathematicians.               the best non-Gemini and the best open-weight
                                                            models performed poorly with only 23.3% and
 Benchmark             Size    Task                         7.1% accuracy according to human evaluations.
 IMO-AnswerBench        400    Get the right answer         Furthermore, we demonstrate that automated
 IMO-Proof Bench         60    Write a rigorous proof       graders for both answers and proofs, built upon
 IMO-GradingBench      1000    Grade a proof                Gemini 2.5 Pro, achieve high correlation with
                                                            expert human evaluations.
Table 1 | Benchmarks in the IMO-Bench suite.
                                                               Last but not least, we introduce IMO-
                                                            GradingBench, a benchmark of 1000 solutions
   The first benchmark, IMO-AnswerBench, con-               to problems in the advanced IMO-Proof Bench,
sists of 400 problems with verifiable answers care-         together with grades from human experts. This
fully chosen from past Olympiad competitions                resource is designed to foster progress in the au-
and then altered by experts to avoid memoriza-              tomatic evaluation of long-form answers. We re-
tion. Problems were chosen from a variety of                lease IMO-Bench to the community and hope that
topics whose solutions require different problem            it will spur further research towards advancing
solving techniques to ensure a diverse represen-            robust mathematical reasoning.
tation of topics, ideas, and domain knowledge as
illustrated in Figure 2.
                                                            2. IMO-AnswerBench
   The second benchmark, IMO-Proof Bench, con-
sists of 60 problems of varying difficulty levels,          2.1. Problem Selection
similar to those found at the IMO. While some
problems have short answers, all require mod-               400 math problems were handpicked from various
els to generate complete proofs. The benchmark              national, regional, and international Olympiad
is divided into two subsets, basic and advanced,            contests, spanning across four categories (Alge-
each with 30 problems. While the basic set covers           bra, Combinatorics, Geometry, Number Theory).
difficulty levels from pre-IMO up to IMO-Medium,            For each category, the benchmark contains 100
problems in the advanced set are up to IMO-hard             problems across four levels of difficulty: pre-IMO
level and consist of 5 complete IMO sets, 3 of              (middle school or pre-Math Olympiad problems),
which are novel. We designed this benchmark to              IMO-Easy (equivalent to Problem 1 or Problem
steer the community’s focus from final answers              4 at the IMO), IMO-Medium (equivalent to Prob-
to proofs, enabling a more rigorous assessment              lem 2 or Problem 5 at the IMO) and IMO-Hard
of AI reasoning processes. To ensure consistent             (equivalent to Problem 3 or Problem 6 at the IMO
evaluation, we include detailed grading schemes             or post-Math Olympiad problems). The difficulty
suitable for both human experts and automated               breakdown for each category is listed in Table 2.
systems. Figure 1 provides an early look into the            Category        Pre-IMO   IMO-Easy   IMO-Medium   IMO-Hard
potential of automatic graders for proofs.                   Algebra            11        46          32          11
                                                             Combinatorics       4        19          31          46
   These two benchmarks played a crucial role                Geometry           13        44          32          11
in the development of our Gemini Deep Think,                 Number Theory       2        20          31          47

leading to the historic achievement of the gold-
                                                            Table 2 | Difficulty statistics for IMO-AnswerBench.
level performance at IMO 2025 (Luong and Lock-
hart, 2025). Our IMO-gold model achieved an
                                                              Problems with short answers were chosen so
accuracy of 80.0% on IMO-AnswerBench by auto-
                                                            the correctness of a model’s output can be quickly
matic evaluation, surpassing the best non-Gemini
                                                            and reliably determined. Given the proof-heavy
  1 Together, they won 10 gold and 5 silver IMO medals.     nature of many math Olympiad problems, we

                                                                                                                       2

## Page 3

Towards Robust Mathematical Reasoning




Figure 2 | Topic distribution by category in IMO-AnswerBench. Number Theory and Combinatorics
have the most topics which reflect the broad knowledge required to solve these problems while
Geometry is mostly skewed towards angle and sidelength computation problems due to the nature of
the short answer benchmark.


perform an additional reformulation step for cer-          One example is an algebra problem from Aus-
tain examples. This adjustment ensures that each        tria Math Olympiad 2017. The problem is modi-
problem yields a clear and nontrivial short answer,     fied by making the substitution 𝑥 = 𝑎 + 𝑏 − 𝑐, 𝑦 =
thereby reducing ambiguity during solving and           𝑏 + 𝑐 − 𝑎, and 𝑧 = 𝑐 + 𝑎 − 𝑏 for positive real numbers
verification and confirming that models utilize         𝑥, 𝑦, 𝑧 with 𝑎, 𝑏, and 𝑐 being the lengths of the
nontrivial reasoning. See further details in A.4.       sides of some triangle to obtain the modified prob-
                                                        lem in the Robustified column. This modification
                                                        uses the knowledge that 𝑎, 𝑏, and 𝑐 are lengths of
2.2. Problem Robustification                            a triangle if and only if they satisfy the triangle
                                                        inequalities 𝑎 + 𝑏 > 𝑐, 𝑎 + 𝑐 > 𝑏, and 𝑏 + 𝑐 > 𝑎.
To avoid data memorization, an additional step
of problem modification is done via paraphras-             Another example is a combinatorics problem
ing, changing the name of objects in the problem        from USA TST 2005. From the original statement,
(such as changing point names for geometry prob-        the problem is modified using several techniques
lems), reformulating, modifying numerical values        such as modifying numerical values (by assign-
and/or adding distractors to the problem. This          ing a specific value to the variable 𝑛 so that it is
process is done either manually or automatically        harder to guess the pattern), adding distractors
using language models. We highlight some exam-          (by introducing a function or variables that are
ples in Table 8 and detail below.

                                                                                                            3

## Page 4

Towards Robust Mathematical Reasoning



not relevant to the problem), and adding a layer                3. Going Beyond Short Answers with
of challenge that could confuse the models.                        IMO-Proof Bench
   Experts also reformulated original problems                  While the final answer accuracy provided by IMO-
into equivalent ones with completely different ex-              AnswerBench offers a valuable metric for measur-
pressions. One such example is the Czech-Slovak                 ing mathematical abilities, it is insufficient for a
Math Olympiad 2017 problem. We obtained a ro-                   comprehensive assessment of mathematical rea-
bustified problem by transforming the governing                 soning. A final answer can be correct while the
equation and changing the objective from finding                full solution contains flawed reasoning. Further-
all possible values of 𝑘 to finding all even integers           more, many IMO-level competition problems do
𝑑 such that the number of solutions is even.
                                                                not come with a final short answer. Even in cases
                                                                where a short answer exists, guessing the cor-
                                                                rect short answer is often significantly easier than
2.3. Answer autograder                                          rigorously deriving the solution.
Even for the problems with short answers, au-                      IMO-Proof Bench is designed to evaluate the
tomatic answer verification presents a few sub-                 ability of AI models to construct comprehensive
stantial challenges. The difficulty arises from two             and valid mathematical arguments. This bench-
main issues: (1) ensuring that model outputs ad-                mark consists of 60 proof-based problems, cu-
here to a parsable format and (2) evaluating se-                rated to mirror the kinds of problems found in
mantically equivalent but syntactically different               the IMO. While some problems may have concise
expressions.2 To circumvent this issue, bench-                  numerical answers, models are only given credit
marks such as FrontierMath (Glazer et al., 2024)                if they produce correct and relevant reasoning
select problems with only numerical answers or                  steps. This benchmark is essential for assessing
mathematical objects that can be expressed as                   an AI’s underlying reasoning process, its ability
SymPy objects. However, this approach narrows                   to apply mathematical principles, and its capacity
the scope of evaluable problems and reduces ro-                 to formulate coherent and logical arguments.
bustness of the benchmark to minor formatting
or syntax errors.
   To address these limitations, we use large lan-              3.1. Benchmark setup
guage models as automated verifiers for model
                                                                The benchmark is divided into two subsets: a
answers on IMO-AnswerBench. We name this
                                                                basic set covering pre-IMO to IMO-Medium diffi-
approach, AnswerAutoGrader, which is built by
                                                                culty levels, and an advanced set featuring novel,
prompting the public Gemini 2.5 Pro model to
                                                                highly challenging problems simulating complete
extract final answers from generated solutions
                                                                IMO examinations, up to IMO-Hard level.
and assess their correctness against ground truths
(See A.5 for the full prompt). This method allows                  The basic problem set primarily consists of
much more flexibility in acceptable answer for-                 rephrased versions of existing problems. Since
mats and improves the overall robustness of our                 standard IMO problems may be too challenging
benchmark. As we demonstrate in Section 5.1,                    for most of current models, the basic set is de-
AnswerAutoGrader’s performance is nearly iden-                  signed to assess models in their early stages of
tical to that of human evaluators, validating its               development. Sufficiently strong performance on
use for future public usage and also for reporting              the basic set would justify progression to the ad-
the results in this work.                                       vanced set. The advanced problem set features
                                                                30 problems in the style and difficulty of the IMO.
                                                                The collection includes 18 novel problems crafted
                                                                by IMO medalists, alongside 12 problems from re-
   2 For example, given the ground truth answer "(−∞, −4) ∪     cent top-tier competitions: 6 robustified from IMO
(−4, ∞)", the answer "all real numbers except -4" should also   2024 and 6 directly from USAMO 2025. Table 10
be graded as correct.                                           provides examples of such robustified problems.

                                                                                                                  4

## Page 5

Towards Robust Mathematical Reasoning



  IMO-Proof Bench uses an evaluation framework                      developing reliable automated grading systems
designed for both simplicity and precision. We                      and improving general mathematical reasoning.
provide a primary grading guideline with four
                                                                       As part of our IMO effort (Luong and Lock-
ratings (Correct, Almost, Partial, Incorrect) as de-
                                                                    hart, 2025), we have benchmarked extensively
tailed in Table 3. While this rubric offers a clear
                                                                    many internal models on the advanced set of
and consistent baseline, we do not restrict our ex-
                                                                    IMO-Proof Bench using human evaluations. These
pert evaluators to these four values. To allow for
                                                                    human gradings led to the creation of IMO-
more nuanced assessments, human experts are
                                                                    GradingBench with 1000 examples, each contain-
empowered to use their own judgments to assign
                                                                    ing a problem statement, a proposed solution,
any integer score from 0 to 7 for each problem.
                                                                    and its human-assigned grade (on a 0–7 scale).
 Category    IMO Points   Solution quality
                                                                    To reduce noise from fine-grained scoring, we
 Correct         7        Fully correct, rigorous, and complete
                                                                    frame the evaluation as a four-way classification
 Almost          6        Almost correct, minor errors              by mapping the given IMO points to the labels
 Partial         1        Mostly incorrect, some relevant results   (Correct, Almost, Partial, Incorrect) as detailed
 Incorrect       0        Completely incorrect or irrelevant.
                                                                    in Table 3. To ensure a robust evaluation, the
Table 3 | Our simplified IMO ratings.                               dataset has been balanced with a roughly equal
                                                                    number of examples per category. Figure 3 illus-
                                                                    trates that when problems are grouped by their
                                                                    IMO difficulties, a clear trend emerges. The pro-
3.2. Proof Autograder
                                                                    portion of correct and almost solutions decreases
While human expert evaluation remains the gold                      as the intended difficulty moves from IMO-easy to
standard for mathematical proofs, its cost and                      IMO-hard, while the proportion of incorrect and
time intensity limit scalable research. To ad-                      partial solutions increases. This confirms that the
dress this, we built ProofAutoGrader, an automatic                  grading distribution of IMO-GradingBench aligns
grader for IMO-Proof Bench. The autograder lever-                   with its assigned difficulty levels. See further
ages Gemini 2.5 Pro, providing it with a prompt                     discussions in Section C.1.
containing the problem statement, the candidate
solution, a reference solution, and specific grad-
ing guidelines (see Appendix B.5).
   Automatic evaluation for informal proofs is a
highly intricate task, and current systems are not
yet a perfect substitute for human experts-a key
distinction from AnswerAutoGrader, whose pur-
pose is primarily format matching. For this rea-
son, all primary results in this paper are based on
expert human evaluation to ensure all results are
absolutely correct. Nevertheless, as we demon-
strate in Section 5.3, we prove our autograder
                                                                    Figure 3 | Grade distribution for solutions in
can be a reasonable proxy, establishing it as a rea-
                                                                    IMO-GradingBench by difficulty levels (IMO-Hard,
sonable tool for the community to assess future
                                                                    IMO-Medium, IMO-Easy).
models on IMO-Proof Bench.


4. IMO-GradingBench                                                 5. Results
While IMO-Proof Bench evaluates proof-writing                       We evaluate IMO-Bench on a wide variety
abilities, it is equally important to assess models                 of publicly available models: Claude Opus 4
in terms of their ability to evaluate the correctness               (20250514), Claude Sonnet 4 (Anthropic, 2025),
of given solutions. This capability is crucial for                  DeepSeek V3 (DeepSeek, 2025b), DeepSeek

                                                                                                                     5

## Page 6

Towards Robust Mathematical Reasoning



 Model                          Query date   Algebra    Combinatorics        Geometry   Number Theory   Overall
 Claude Opus 4                  2025-08-04   19.4%          20.0%             23.3%        26.6%        22.3%
 Claude Sonnet 4                2025-08-06   20.6%          17.8%             26.0%        27.6%        23.0%
 DeepSeek V3                    2025-09-17   39.0%          26.0%             35.0%        48.0%        37.0%
 Kimi-K2-Instruct               2025-09-17   45.6%          31.1%             49.3%        56.9%        45.8%
 Qwen3-235B                     2025-08-20   57.6%          37.5%             57.6%        62.3%        53.8%
 DeepSeek R1                    2025-09-17   65.0%          40.0%             73.0%        65.0%        60.8%
 o3                             2025-08-04   62.8%          43.0%             70.6%        68.0%        61.1%
 GPT-5                          2025-09-17   69.9%          46.4%             74.8%        71.2%        65.6%
 o4-mini (high reasoning)       2025-08-04   71.3%          46.6%             78.4%        75.3%        67.9%
 Gemini 2.5 Pro                 2025-08-04   73.4%          48.0%             74.3%        77.1%        68.2%
 Gemini 2.5 Deep Think          2025-08-20   78.0%          49.0%             83.0%        77.0%        71.8%
 Grok 4                         2025-08-06   75.5%          55.9%             80.1%        80.9%        73.1%
 Gemini Deep Think (IMO Gold)   2025-09-17   85.0%          69.0%             88.0%        78.0%        80.0%

Table 4 | Model accuracy on IMO-AnswerBench. Results are averaged over 8 runs, except for Gemini
2.5 Deep Think and Gemini Deep Think (IMO Gold) (single run). An evaluation of Grok 4 (heavy) on
2025-08-13 using multiple paid accounts was aborted due to significant instability (only 117/400
responses were received despite multiple, hour-long attempts), and thus its results are not reported.


                       AnswerAutoGrader                  responses and assesses their semantic equivalence
                        0           1                    to the ground truths. Our Gemini Deep Think
                                                         (IMO Gold) model achieved an overall accuracy
   Human       0   274 (99.6%)     1 (0.4%)
                                                         of 80.0%, surpassing the best non-Gemini model
   Grade       1    8 (1.5%)      517 (98.5%)            (Grok 4) by 6.9% and the best open-weight model
                                                         (DeepSeek R1) by 19.2%. Latest models such as
Table 5 | AnswerAutoGrader predictions against
                                                         Kimi-K2-Instruct and GPT-5 are still struggling
human grades for IMO-AnswerBench. The solu-
                                                         with overall accuracy of only 45.8% and 65.6%
tions were generated by Gemini 2.5 Pro and o3.
                                                         respectively.
                                                            Across the four categories of Algebra, Combi-
R1 (DeepSeek, 2025a), Kimi-K2-Instruct (Moon-
                                                         natorics, Geometry, and Number Theory, models
shot AI, 2025), Qwen3-235B (A22B-Instruct-
                                                         generally perform the worst in Combinatorics, po-
2507- tput) (Qwen Team, 2025), o3 (2025-04-
                                                         tentially highlighting difficulties with advanced
16), o4-mini (high reasoning) (OpenAI, 2025b),
                                                         abstract reasoning. We also analyze the perfor-
GPT-5 (2025-08-07) (OpenAI, 2025a), Gemini
                                                         mances of models on the original problems, be-
2.5 Pro (Google DeepMind, 2025), Gemini 2.5
                                                         fore robustification, summarized in Table 9. As
Deep Think (Deep Think team, 2025), Gem-
                                                         anticipated, we find robustification leads to a con-
ini Deep Think (IMO Gold) (Luong and Lock-
                                                         sistent drop in performance across all models.
hart, 2025), Gemini 2.5 Pro with (Huang &
Yang, 2025) (Huang and Yang, 2025), Grok 4                 Lastly, we validate the reliability of AnswerAuto-
(0709) (xAI, 2025). Since Gemini 2.5 Pro with            Grader by comparing it with expert human labels.
(Huang & Yang, 2025) is an agentic framework             As reported in Table 5, the autograder shows
rather than a single model call, Appendix B.3            nearly perfect performance, achieving overall ac-
contains further implementation details.                 curacy of 98.9% on the positive (correct) class.


5.1. IMO-AnswerBench with AnswerAuto-                    5.2. IMO-Proof Bench with Expert Evaluations
     Grader
                                                         Model outputs on IMO-Proof Bench were graded
Results for IMO-AnswerBench are summarized in            by human experts according to the guidelines
Table 4. Accuracy was determined by AnswerAuto-          described in Section B.2. Table 6 presents the re-
Grader, which extracts final answers from model          sults of this evaluation. Performance on the basic

                                                                                                                  6

## Page 7

Towards Robust Mathematical Reasoning



                                                          IMO-Proof Bench       Advanced IMO-Proof Bench Breakdown
 Model                                      Query date
                                                           Basic    Advanced     Novel    IMO 2024†   USAMO 2025
 Number of Problems                                         30         30         18          6            6
 Claude Opus 4                              2025-08-04   11.9%       2.9%        0.0%       2.4%         11.9%
 DeepSeek V3                                2025-09-16   18.6%       4.3%        6.3%       2.4%          0.0%
 Kimi-K2-Instruct                           2025-08-21   19.5%       7.1%        4.0%       2.4%         21.4%
 Claude Sonnet 4                            2025-09-17   27.1%§1     4.8%§1      6.4%§1     2.4%          2.4%
 DeepSeek R1                                2025-09-16   29.0%       3.8%        6.4%       0.0%          0.0%
 Qwen3-235B                                 2025-08-21   33.3%       5.2%        7.1%       0.0%          4.8%
 o4-mini (high reasoning)                   2025-08-04   37.6%      11.4%        8.7%       7.1%         23.8%
 Grok 4                                     2025-08-20   46.7%      18.6%       17.5%      16.7%         23.8%
 o3                                         2025-08-04   54.8%      20.5%       15.1%       4.8%         52.4%
 Gemini 2.5 Pro                             2025-08-04   55.2%      17.6%       15.9%       7.1%         33.3%
 GPT-5                                      2025-09-18   59.0%      20.0%       15.9%      33.3%         19.0%
 Grok 4 (heavy)                             2025-07-12    NA‡       23.3%§3     11.1%§3     7.1%         76.2%
 Gemini 2.5 Pro with (Huang & Yang, 2025)   2025-07-14   69.5%      24.8%       17.5%      19.1%         52.4%
 Gemini 2.5 Deep Think                      2025-08-20   83.8%      37.6%       31.7%      40.5%         52.4%
 Gemini Deep Think (IMO Gold)               2025-08-02   89.0%      65.7%       61.1%      76.2%         69.0%

Table 6 | Expert evaluation results on the Basic and Advanced subsets of IMO-Proof Bench. Scores
are presented as a percentage of the total possible points for the problems in each respective subset,
with each problem graded from 0–7 (as described in Section B.2). The Advanced IMO-Proof Bench is
further broken down by problem source.
† Robustified IMO 2024 problem set, see Section 3. ‡ An attempt to query Grok 4 (heavy) on 2025-08-13 was

unsuccessful due to model instability (only 5 of 30 problems responded with 3 attempts). §𝑘 Scores indicate that
there were 𝑘 problems that were treated as incorrect (a score of 0) because of query failures (for at least 3 times).


IMO-Proof Bench varies significantly; while most            (52.4% vs. 17.5%), exhibit a similar, pronounced
models score below 60%, Gemini Deep Think                   gap. In contrast, Gemini Deep Think (IMO Gold)
(IMO Gold) achieves a high score of 89.0%. The              scored 69.0% on the USAMO and 61.1% on the
performances of other frontier models such as               novel sets, indicating it has more general capabili-
Qwen3-235B (33.3%) and GPT-5 (59.0%) show                   ties (Deep Think team, 2025) without overfitting
there is still considerable room for improvements.          to a particular dataset. The low performances
                                                            of latest frontier models such as GPT-5 and Grok
  The advanced IMO-Proof Bench proves to be
                                                            4 (heavy) on the advanced IMO-Proof Bench un-
a more significant challenge that all non-Gemini
                                                            derscore the difficulty of advanced mathematical
models score below 25%. Our Gemini Deep Think
                                                            reasoning and highlight the importance of rigor-
(IMO Gold) model achieved a score of 65.7%,
                                                            ous examination the full details of model outputs
surpassing the best non-Gemini model (Grok 4
                                                            for a complete understanding of their mathemat-
(heavy)) by a large margin of 42.4%. This rep-
                                                            ical abilities.
resents a substantial leap in capability, but its
distance from a perfect score indicates that even
the strongest models have room for growth in
sophisticated mathematical reasoning.                       5.3. Autograder for IMO-Proof Bench

  A breakdown of the advanced IMO-Proof Bench               To assess the feasibility of using automatic graders
reveals a significant performance disparity across          for proofs, we apply ProofAutoGrader to the 14
problem types, suggesting potential overfitting             public models (Table 6), which were previously
in certain models. This trend is most evident               graded by human experts on IMO-Proof Bench.
with Grok 4 (heavy), which scores 76.2% on US-              Figure 1 shows that the average grades from
AMO 2025 but only 11.1% on novel problems.                  ProofAutoGrader highly correlate with human
Other models, including o3 (52.4% vs. 15.1%)                grades, yielding high Pearson correlation coef-
and Gemini 2.5 Pro with (Huang & Yang, 2025)                ficients of 0.96 and 0.93 on both basic and ad-
                                                            vanced problems respectively.

                                                                                                                     7

## Page 8

Towards Robust Mathematical Reasoning



                                                           To better understand the grading agreement,
                                                        we visualize, in Figure 5, the confusion matrix
                                                        of all human and automatic gradings on the 14
                                                        public models (for a total of 840 model solutions).
                                                        We observed that most common misclassifica-
                                                        tions happened between the Incorrect and Par-
                                                        tial classes. Overall, ProofAutoGrader shows rea-
                                                        sonable performance, exhibiting high correlation
                                                        with human experts, and also shows potential in
                                                        identifying nuances that might be overlooked by
                                                        human graders.
                                                           On the other hand, detailed analysis with per-
                                                        solution breakdowns further reveals that ProofAu-
                                                        toGrader occasionally still has weaknesses such
                                                        as failures to identify high-level logical errors
                                                        or being overly punitive for unconventional yet
                                                        correct solutions. Specific examples are high-
Figure 4 | Correlation between ProofAutoGrader          lighted in appendix B.6. Therefore, while we
and human experts on the advanced IMO-                  hope that ProofAutoGrader can serve as a valu-
Proof Bench, evaluated over 170 internal models         able tool for the community to evaluate models on
on our IMO-gold journey.                                IMO-Proof Bench, we recommend that it augments
                                                        human verification to guarantee the accuracy of
                                                        individual grading results.
  In addition, we also visualized, in Figure 4, the
performance of ProofAutoGrader on 170 internal          5.4. IMO-GradingBench
systems, developed as part of our IMO effort (Lu-
ong and Lockhart, 2025). On this larger pool,           The IMO-GradingBench measures the ability of
our automatic grader achieved a lower, but still        models in assessing the quality of a proof when
reasonable Pearson correlation coefficient of 0.87.     provided with only problem statements and
                                                        model-generated solutions, without any reference
                                                        solutions or specific grading guidelines. We mea-
                                                        sure model performances under two metrics:

                                                          1. Accuracy – human gradings on a 7-point scale
                                                             are first converted to 4 categories (Correct,
                                                             Almost, Partial, Incorrect) corresponding to 4
                                                             buckets (7, 6-4, 3-1, 0). The categorized hu-
                                                             man gradings are then compared with model-
                                                             predicted categories.
                                                          2. Mean Absolute Error (MAE) – model-
                                                             predicted categories are converted from (Cor-
                                                             rect, Almost, Partial, Incorrect) to IMO scores
                                                             (7, 6, 1, 0) according to Table 3. We then
                                                             compare with human grading ground truths
                                                             on a 7-point scale.

Figure 5 | Confusion matrix for ProofAutoGrader           Results for IMO-GradingBench are summarized
vs. human expert grades, over 840 solutions gen-        in Table 7. In terms of accuracies, o3 achieved
erated by 14 public models (See Table 6).               the highest performance of 54.0%. The low ac-

                                                                                                          8

## Page 9

Towards Robust Mathematical Reasoning



 Model                               Accuracy ↑     MAE ↓        6. Related Work
 Gemini 2.5 Pro                         44.3%       30.2%
 o4-mini (high reasoning)               47.3%       25.2%        In recent years, harder reasoning math bench-
 Gemini 2.5 Deep Think                  52.5%       20.5%        marks have been proposed as performance on
 o3                                     54.0%       20.2%        existing benchmarks becomes saturated. For ex-
 Gemini Deep Think (IMO Gold)           50.2%       18.4%
                                                                 ample, Olympiad Bench (He et al., 2024) and
                                                                 Omni-MATH (Gao et al., 2024) contain ques-
Table 7 | IMO-GradingBench results in accuracy
                                                                 tions at the Olympiad level across diverse do-
(higher is better) and MAE (lower is better).
                                                                 mains, while Humanity’s Last Exam (HLE) (Phan
                                                                 et al., 2025) evaluates knowledge across many
curacies highlight the fact that this benchmark is               domains. Other benchmarks include Brainteaser
quite challenging in predicting precise categories.              (Han et al., 2025), which consists of long-form
The MAE accounts for the fact that different cat-                brainteaser puzzles, and Frontier Math (Glazer
egories are closer semantically, e.g., Correct vs.               et al., 2024), which contains hard math questions
Almost and Partial vs. Incorrect. On this metric,                and a hidden evaluation set. MiniF2F (Zheng
Gemini Deep Think (IMO Gold) achieved the best                   et al., 2021) provides a benchmark for evaluating
MAE score of 18.4%, indicating that there is still               formal proofs around Olympiad-level difficulty.
significant room for improvement3 .                              Reward Bench (Lambert et al., 2024) provides a
                                                                 benchmark to evaluate reward models. HARD-
                                                                 Math (Fan et al., 2024) presents a challenging
Comparison with ProofAutoGrader Model per-                       math benchmark containing applied mathematics
formances on IMO-GradingBench are notably                        problems that require analytical approximation
worse than what might be expected from the                       techniques. The AlphaGeometry papers (Cher-
strong performance of ProofAutoGrader, in terms                  vonyi et al., 2025; Trinh et al., 2024) provide
of Pearson correlation coefficients as reported in               benchmarks of 80 IMO and IMO Shortlist Eu-
Section 5.3. This discrepancy stems from two key                 clidean geometry problems from 2000 to 2024,
methodological distinctions.                                     written in a domain-specific language. In con-
                                                                 trast, IMO-Bench provides a suite for evaluating
 1. First, ProofAutoGrader performance was mea-                  advanced mathematical reasoning with short an-
    sured on scores aggregated over 30 problems,                 swer matching and rigorous proof evaluation in
    which smooths out noise from individual                      natural language across a wide variety of Math
    grading variations, unlike the per-instance                  Olympiad areas.
    evaluation of IMO-GradingBench.                                 As performance on math benchmarks contin-
 2. Second, the IMO-GradingBench evalua-                         ues to improve, robustness benchmarks have been
    tion provides models with minimal con-                       introduced to evaluate potential overfitting and
    text—only the problem and the proposed so-                   obtain better estimates of models’ true reason-
    lution; whereas for ProofAutoGrader on IMO-                  ing capabilities. These benchmarks have shown
    Proof Bench, we additionally provide both ref-               that simply perturbing benchmark questions is
    erence solutions and grading guidelines.                     enough to significantly hurt performance com-
                                                                 pared to the original problems. SVAMP (Patel
  These distinctions explain why IMO-                            et al., 2021) generated a perturbed benchmark
GradingBench with per-instance, minimal-context                  for word math problems, whereas Lila (Mishra
evaluation is a challenging benchmark; whereas                   et al., 2022) contained perturbations across a
aggregated assessments by ProofAutoGrader on                     diverse range of reasoning questions. The func-
IMO-Proof Bench can still yield robust model                     tional variant of the MATH benchmark (Srivas-
rankings.                                                        tava et al., 2024) demonstrated large perfor-
                                                                 mance drops across models when varying ex-
   3 Because of our simplified gradings (7, 6, 1, 0), the best
                                                                 isting problems. Putnam-AXIOM (Gulati et al.,
possible grader will achieve a golden MAE of 3.9% on IMO-
                                                                 2024) similarly shows that perturbing Putnam
GradingBench, instead of 0%.


                                                                                                                9

## Page 10

Towards Robust Mathematical Reasoning



questions causes a significant drop in model per-        Acknowledgments
formance. MATH-Perturb (Huang et al., 2025)
also adds simple perturbations to math ques-             Special thanks to Miroslav Olšák, Seongbin Jeon,
tions (Hendrycks et al., 2021), and shows model          Donghyun Kim, Jiwon Kang, Chu-Lan Kao, Sara
performance drops, raising concerns about mem-           Javanmardi, and Mahan Malihi for help with IMO-
orization. Lightman et al. (2024) propose an al-         Bench. In addition, we would like to thank Orhan
ternative strategy to improve model robustness by        Firat, Tania Bedrax-Weiss, and Ed Chi for review-
supervising the reasoning process from start to fin-     ing the work and Koray Kavukcuoglu for guidance
ish, rather than solely on the final outcome. This       on the release of IMO-Bench. Last but not least,
approach led to improved performance on the              we thank all our collaborators in the IMO 2025 ef-
MATH dataset. IMO-Bench contributes to robust            fort5 for trusting IMO-Bench as north-star metrics
mathematical reasoning with already modified             along the way.
questions in IMO-AnswerBench, rigorous proof re-
quirements in IMO-Proof Bench, and the task of
proof grading in IMO-GradingBench.                       References
                                                         Anthropic.          Introducing claude 4.
                                                                                         https:
                                                            //www.anthropic.com/news/claude-4,
7. Conclusion
                                                            May 2025.
This paper introduced IMO-Bench, a comprehen-            E. Chen. Guidance for problem captains:
sive suite of benchmarks for robust evaluation             Or: how to write an olympiad rubric.
of mathematical reasoning capabilities, includ-             https://web.evanchen.cc/static/
ing IMO-AnswerBench for short answer match-                 usemo/captain-guidance-usemo.pdf,
ing, IMO-Proof Bench for full proof correctness,            December 2023.
and IMO-GradingBench for proof verification. The
three benchmarks demonstrated that frontier              Y. Chervonyi, T. H. Trinh, M. Olšák, X. Yang,
models struggle on IMO-Bench problems and that             H. Nguyen, M. Menegali, J. Jung, V. Verma,
getting the short answers right does not necessar-         Q. V. Le, and T. Luong. Gold-medalist perfor-
ily equate to correct mathematical reasoning for           mance in solving olympiad geometry with al-
most models.                                               phageometry2, 2025. URL https://arxiv.
  Furthermore, we have developed and validated             org/abs/2502.03544.
automated graders for both answers and proofs.
                                                         K. Cobbe, V. Kosaraju, M. Bavarian, M. Chen,
Our AnswerAutoGrader achieves near-human ac-
                                                           H. Jun, L. Kaiser, M. Plappert, J. Tworek,
curacy (98.9%) , while ProofAutoGrader shows
                                                           J. Hilton, R. Nakano, C. Hesse, and J. Schul-
a strong correlation (0.93-0.96 %) with expert
                                                           man. Training verifiers to solve math word
human scores. These tools along with IMO-
                                                           problems, 2021.
GradingBench provide a scalable and reliable
method for the community to evaluate future              Deep Think team. Try deep think in the gemini
models, even as human expertise remains the                app. https://blog.google/products/
gold standard for high-stakes evaluation.                  gemini/gemini-2-5-deep-think/, 2025.
   By releasing IMO-Bench4 to the research com-
                                                         DeepSeek.               Deepseek-r1-0528    release.
munity, we aim to shift the community’s focus
                                                            https://api-docs.deepseek.com/
from mere answer-getting to the development of
                                                            news/news250528, May 2025a.
deep, verifiable, and robust reasoning processes.
We hope this suite will serve as a valuable tool         DeepSeek.               Deepseek-v3-0324    release.
to measure and drive progress toward more ad-               https://api-docs.deepseek.com/
vanced and reliable artificial intelligence.                news/news250325, March 2025b.
  4 https://imobench.github.io                              5 https://goo.gle/imo-gold




                                                                                                          10

## Page 11

Towards Robust Mathematical Reasoning



J. Fan, S. Martinson, E. Y. Wang, K. Hausknecht,            against hard perturbations.      arXiv preprint
   J. Brenner, D. Liu, N. Peng, C. Wang, and M. P.          arXiv:2502.06453, 2025.
   Brenner. Hardmath: A benchmark dataset for
   challenging problems in applied mathematics.          Y. Huang and L. F. Yang. Gemini 2.5 pro capa-
   arXiv preprint arXiv:2410.09988, 2024.                   ble of winning gold at imo 2025, 2025. URL
                                                            https://arxiv.org/abs/2507.15855.
B. Gao, F. Song, Z. Yang, Z. Cai, Y. Miao, Q. Dong,
   L. Li, C. Ma, L. Chen, R. Xu, et al. Omni-math:       N. Lambert, V. Pyatkin, J. Morrison, L. Miranda,
  A universal olympiad level mathematic bench-             B. Y. Lin, K. Chandu, N. Dziri, S. Kumar, T. Zick,
   mark for large language models. arXiv preprint          Y. Choi, et al. Rewardbench: Evaluating reward
   arXiv:2410.07985, 2024.                                 models for language modeling. arXiv preprint
                                                           arXiv:2403.13787, 2024.
E. Glazer, E. Erdil, T. Besiroglu, D. Chicharro,
  E. Chen, A. Gunning, C. F. Olsson, J.-S. De-           H. Lightman, V. Kosaraju, Y. Burda, H. Ed-
  nain, A. Ho, E. d. O. Santos, et al. Frontier-           wards, B. Baker, T. Lee, J. Leike, J. Schul-
  Math: A benchmark for evaluating advanced                man, I. Sutskever, and K. Cobbe.       Let’s
  mathematical reasoning in ai. arXiv preprint             verify step by step. In The Twelfth Inter-
  arXiv:2411.04872, 2024.                                  national Conference on Learning Representa-
                                                           tions, 2024. URL https://openreview.
Google DeepMind. Gemini 2.5 pro. https://                  net/forum?id=v8L0pN6EOi.
  deepmind.google/models/gemini/pro/,
 2025.                                                   T. Luong and E. Lockhart.       Advanced ver-
                                                           sion of gemini with deep think officially
A. Gulati, B. Miranda, E. Chen, E. Xia, K. Fronsdal,       achieves gold-medal standard at the interna-
  B. de Moraes Dumont, and S. Koyejo. Putnam-              tional mathematical olympiad. https://goo.
  axiom: A functional and static benchmark for             gle/imo-gold, July 2025.
  measuring higher level mathematical reason-
  ing. In The 4th Workshop on Mathematical Rea-          S. Mishra, M. Finlayson, P. Lu, L. Tang, S. Welleck,
  soning and AI at NeurIPS’24, 2024.                        C. Baral, T. Rajpurohit, O. Tafjord, A. Sabhar-
                                                            wal, P. Clark, et al. Lila: A unified benchmark
S. Han, S. Xia, G. Zhang, H. Dai, C. Liu, L. Chen,          for mathematical reasoning. In Proceedings of
   H. H. Nguyen, H. Mei, J. Mao, and R. T. McCoy.           the 2022 Conference on Empirical Methods in
   Creativity or brute force? using brainteasers            Natural Language Processing, pages 5807–5832,
   as a window into the problem-solving abilities           2022.
   of large language models, 2025. URL https:
   //arxiv.org/abs/2505.10844.                           Moonshot AI. Kimi k2: Open agentic intelli-
                                                          gence. https://moonshotai.github.io/
C. He, R. Luo, Y. Bai, S. Hu, Z. L. Thai, J. Shen,        Kimi-K2/, July 2025.
  J. Hu, X. Han, Y. Huang, Y. Zhang, et al.
  Olympiadbench: A challenging benchmark for             OpenAI. Introducing gpt-5. https://openai.
  promoting agi with olympiad-level bilingual             com/index/introducing-gpt-5/, August
  multimodal scientific problems. arXiv preprint          2025a.
  arXiv:2402.14008, 2024.
                                                         OpenAI.         Introducing openai o3 and o4-
D. Hendrycks, C. Burns, S. Kadavath, A. Arora,            mini.       https://openai.com/index/
  S. Basart, E. Tang, D. Song, and J. Steinhardt.           introducing-o3-and-o4-mini/,   April
  Measuring mathematical problem solving with               2025b.
  the math dataset, 2021.
                                                         A. Patel, S. Bhattamishra, and N. Goyal. Are nlp
K. Huang, J. Guo, Z. Li, X. Ji, J. Ge, W. Li, Y. Guo,      models really able to solve simple math word
  T. Cai, H. Yuan, R. Wang, et al. Math-perturb:           problems? In Proceedings of the 2021 Con-
  Benchmarking llms’ math reasoning abilities              ference of the North American Chapter of the

                                                                                                          11

## Page 12

Towards Robust Mathematical Reasoning



  Association for Computational Linguistics: Hu-
  man Language Technologies, pages 2080–2094,
  2021.

L. Phan, A. Gatti, Z. Han, N. Li, J. Hu, H. Zhang,
   S. Shi, M. Choi, A. Agrawal, A. Chopra,
   et al. Humanity’s last exam. arXiv preprint
   arXiv:2501.14249, 2025.

Qwen Team. Qwen3: Think deeper, act faster.
  https://qwenlm.github.io/blog/
  qwen3/, April 2025.
S. Srivastava, A. PV, S. Menon, A. Sukumar,
  A. Philipose, S. Prince, S. Thomas, et al. Func-
  tional benchmarks for robust evaluation of rea-
  soning performance, and the reasoning gap.
  arXiv preprint arXiv:2402.19450, 2024.

T. H. Trinh, Y. Wu, Q. V. Le, H. He, and T. Lu-
  ong. Solving olympiad geometry without hu-
  man demonstrations. Nature, 625(7995):476–
  482, Jan. 2024.

xAI. Grok 4. https://x.ai/news/grok-4,
  July 2025.

K. Zheng, J. M. Han, and S. Polu. Minif2f: a cross-
   system benchmark for formal olympiad-level
   mathematics. arXiv preprint arXiv:2109.00110,
  2021.




                                                                            12

## Page 13

Towards Robust Mathematical Reasoning



Limitations
Our work has two primary limitations: evaluation cost and the risk of data contamination.
  Evaluation Cost. While our automatic grader, ProofAutoGrader, correlates strongly with human
scores, it is not a perfect substitute and can introduce noise. Consequently, definitive assessments still
require verification by human experts, who are both costly and difficult to source.
  Future Data Contamination. The second limitation is the risk of long-term data contamination. As
IMO-Bench is publicly released, its problems and solutions will likely be scraped and absorbed into
future training datasets. This threatens the integrity of the benchmark, as models may achieve high
scores by memorizing answers rather than demonstrating genuine reasoning. Preventing this form of
benchmark decay remains a significant, field-wide challenge.


A. IMO-AnswerBench

A.1. Examples

We show examples of IMO-AnswerBench in Table 8.


A.2. Subject Distribution and Robustification Examples of IMO-AnswerBench

At the IMO, the problems are typically classified into four main categories: Algebra, Combinatorics,
Geometry and Number Theory. Therefore, we also structure our IMO-AnswerBench in accordance to
these four categories as well, where each category has exactly 100 problems.
  Algebra is one of the core competencies for Math Olympiad students and appears at all levels
of competitions. Distinct from previous benchmarks (Hendrycks et al., 2021), IMO-Bench puts
more emphasis on Math Olympiad topics, including inequalities, polynomials (including polynomial
equations and factorization), functional equations, sequence problems and advanced topics such as
Algebraic Number Theory.
   Combinatorics problems, despite requiring seemingly basic insights, are notoriously challenging.
Successfully solving them serves as a strong indicator of a model’s reasoning capabilities. The combi-
natorics set of this benchmark contains problems covering Graph Theory, Enumerative Combinatorics
(combinatorial counting problems), Extremal Combinatorics, Existence Combinatorics (problems
asking the existence of certain combinatorial objects), Additive Combinatorics, Set Combinatorics,
Tiling, Combinatorial Geometry, Operations (problems involving operations, often requiring finding
invariant or monovariant properties), and Game Theory.
  Geometry problems at the IMO are well-known for their visual elegance. While there are several
existing geometry benchmarks (Hendrycks et al., 2021), they do not cover Math Olympiad level
problems. To address this discrepancy, IMO-Bench contains geometry problems with short answers
spanning subcategories such as angle and sidelength computation, locus problems, and proof-based
geometry problems, as well as unconventional categories such as 3D geometry and combinatorial
geometry. Additionally, we would like to note that most Math Olympiad level geometry problems are
proof-based, and so designing a Math Olympiad level short-answer benchmark for geometry is highly
non-trivial.
   Number Theory problems typically consist of problems involving objects and properties derived
from integers and arithmetic functions, spanning various topics such as Diophantine equations,
divisibility problems, polynomials, sequence problems, functional equation problems on the set

                                                                                                        13

## Page 14

Towards Robust Mathematical Reasoning



 Subj.   Source     Original                                         Robustified
 A       Austria    Determine the maximum 𝑀 of 𝑥 + 𝑦 + 𝑧 where       Let 𝑎, 𝑏, 𝑐 be lengths of the sides of some triangle of positive
         MO 2017    𝑥, 𝑦 and 𝑧 are positive real numbers with        area, satisfying

                             16 𝑥 𝑦𝑧 = ( 𝑥 + 𝑦 ) 2 ( 𝑥 + 𝑧) 2 .                 𝑎2 𝑏2 = 2( 𝑎 + 𝑏 − 𝑐)( 𝑏 + 𝑐 − 𝑎) ( 𝑐 + 𝑎 − 𝑏) .

                                                                     Find the maximum value for 𝑎 + 𝑏 + 𝑐.
 C       USA TST    Let 𝑛 be an integer greater than 1. For a For a positive integer 𝑚, let 𝑆𝑚 = {1, 2, . . . , 25𝑚 }. Sup-
         2005       positive integer 𝑚, let 𝑆𝑚 = {1, 2, . . . , 𝑚𝑛}. pose that there exists a    50-element          set 𝑇 such
                                                                                                 | {z }
                    Suppose that there exists a 2𝑛-element set                                Modify numerical value
                    𝑇 such that (a) each element of 𝑇 is an that:
                    𝑚-element subset of 𝑆𝑚 ; (b) each pair of
                    elements of 𝑇 shares at most one common           1. Each element of 𝑇 is an 𝑚-element subset of 𝑆𝑚 ;
                    element; and (c) each element of 𝑆𝑚 is con-       2. Each pair of elements of 𝑇 shares at most one com-
                    tained in exactly two elements of 𝑇 . Deter-         mon element;
                    mine the maximum possible value of 𝑚 in           3. Each element of 𝑆𝑚 is contained in exactly two
                    terms of 𝑛.                                          elements of 𝑇 .

                                                                     Let 𝑃 be a set of 50 random integers. Suppose we define
                                                                     a function 𝑓 ( 𝑥 ) = 𝑥 2 + 2 𝑥 + 1. Determine the maximum
                                                                                |          {z         }
                                                                                       Add distractors
                                                                     possible value of 𝑚.
 G       USA TST    Let 𝐴𝐵𝐶 be a triangle with incenter 𝐼 . Let      Let 𝑋𝑌 𝑍 be a triangle with incenter 𝐽 . Let segment 𝑋 𝐽
         2024       segment 𝐴𝐼 intersect the incircle of triangle    meets the incircle of triangle 𝑋𝑌 𝑍 at point 𝐾 . Suppose
                    𝐴𝐵𝐶 at point 𝐷. Suppose that line 𝐵𝐷 is          that the angle created by line 𝑌 𝐾 and line 𝑋 𝑍 is 90◦ . Let
                    perpendicular to line 𝐴𝐶 . Let 𝑃 be a point      𝑅 be a point such that ∠𝑌 𝑅𝑋 = ∠ 𝑅𝑋 𝐽 = 90◦ . Point 𝑆 lies
                    such that ∠ 𝐵𝑃 𝐴 = ∠ 𝑃 𝐴𝐼 = 90◦ . Point 𝑄 lies   on segment 𝑌 𝐾 such that the circumcircle of triangle
                    on segment 𝐵𝐷 such that the circumcircle         𝑋𝑌 𝑆 is tangent to line 𝑌 𝐽 . Point 𝑇 lies on line 𝑅𝑆 such
                    of triangle 𝐴𝐵𝑄 is tangent to line 𝐵𝐼 . Point    that ∠ 𝐽 𝑋𝑇 = ∠𝑇 𝑋 𝑍 . Let 𝛾 be the value of ∠ 𝑋𝑇 𝑅 in terms
                                                                                                𝛾
                    𝑋 lies on line 𝑃𝑄 such that ∠ 𝐼 𝐴𝑋 = ∠ 𝑋 𝐴𝐶 .    of degree, compute             .
                    Prove that ∠ 𝐴𝑋 𝑃 = 45◦ .                                                   3
                                                                                    | {z }
                                                                                   compute instead prove
 N       Czech-     Let 𝑘 ≠ 0 be an integer and suppose that         Find all even integers 𝑑 such that the number of ordered
         Slovak     there the number of ordered pairs ( 𝑥, 𝑦 ) of    integer pairs ( 𝑥, 𝑦 ) satisfying
         Math       integers satisfying
         Olympiad                                                                           ( 𝑥 + 2 𝑦 − 𝑑)2 = 𝑥 𝑦
         2017                        𝑥2 − 𝑥 𝑦 + 2 𝑦2                                        |         {z       }
                                  𝑘=                                                 substitute 𝑥 ← 𝑥 + 𝑦 , 𝑦 ← 𝑘 − 𝑦 , 𝑑 ← 2𝑘
                                         𝑥+𝑦
                                                                     is even.
                    is odd. Find all possible values of 𝑘.

Table 8 | Examples in the IMO-AnswerBench, per category (Algebra, Combinatorics, Geometry, Number
Theory).




of integer, existence problems, problems involving arithmetic functions (such as divisor functions,
fractional functions), set problems, number theoretic game problems and straategies such as modular
analysis, divisor analysis and base representation problems.
   These problems serve as a good representation of Math Olympiad problems at various levels and
across different national, regional and international contests, as well as the topics covered in these
contests. A strong model performance would suggest a high competence level as well as a good
knowledge coverage since certain problems can only be solved with a particular problem solving
strategy, without which the model would struggle to provide a rigorous with the correct answer.

                                                                                                                                   14

## Page 15

Towards Robust Mathematical Reasoning



A.3. Effects of robustification

To examine the effect of robustification for IMO-AnswerBench, we also evaluate on the original,
unmodified problems and present the results in Table 9. The models perform significantly better on
the original problems, where the gap could be as high as 11.2% for o4-mini (high reasoning). This
indicates that our robustification effort does create a significant challenge for the models.

 Model                                    Algebra   Combinatorics     Geometry    Number Theory   Overall accuracy
 Grok 4 (Original)                        78.8%         61.8%           81.4%         78.3%         75.0% (+1.9)
 Grok 4 (Robustified)                     75.5%         55.9%           80.1%         80.9%            73.1%
 Gemini 2.5 Pro (Original)                77.8%         53.0%           77.4%        78.8%          71.7% (+3.5)
 Gemini 2.5 Pro (Robustified)             73.4%         48.0%           74.2%        77.1%            68.2%
 o4-mini (high reasoning) (Original)      75.1%         52.9%           82.5%         75.1%         71.4% (+3.5)
 o4-mini (high reasoning) (Robustified)   71.2%         46.6%           78.4%         75.3%           67.9%
 o3(Original)                             67.4%         46.8%           74.1%         67.5%         63.9% (+2.8)
 o3 (Robustified)                         62.8%         43.0%           70.6%         68.0%           61.1%
 Claude Sonnet 4 (Original)               28.2%         15.5%           27.6%         27.6%         24.8% (+1.8)
 Claude Sonnet 4 (Robustified)            20.6%         17.8%           26.0%         27.6%           23.0%

Table 9 | Comparison between IMO-AnswerBench results (Robustified) and results for IMO-AnswerBench
before robustification (Original). Results are averaged over 8 samples.


A.4. Towards Consistent Problem Statements and Answer Evaluation

Another common issue with language models solving complex Math Olympiad problems is that these
models often misinterpret the statement of such problems, or the problem formulation leads the
models to produce unintended outputs. Thus, we employ several additional strategies on top of
robustification to ensure that the models can interpret the problems properly as follows.

  • Instead of asking for a series of numbers satisfying certain conditions (which is hard to verify),
    we instead reformulate the problem so that its answer is a unique number that is the sum or
    some other non-trivial function of many inputs.
  • Simplifying the answer as much as possible to avoid confusion.
  • Being more specific with the problem statement to excuse possible issues with special characters,
    such as angle degrees in geometry problems.
  • Avoiding questions with binary answers (yes/no), such as existence questions (which are ex-
    tremely common in Math Olympiad contests), as they can be guessed without solving the problem
    or proving the result rigorously. Instead, we will reformulate the problem in such a way that it
    would produce a non-trivial answer.

A.4.1. Ensuring unique non-trivial answer

Example 1 In this example, instead of asking the model to characterize all such numbers 𝑚, we ask
the model to compute a certain expression, which results in 1012, a value that the model is unlikely
to guess by mere chance.
  Original problem: "For a positive integer 𝑚, let 𝑎1 , 𝑎2 , . . . , 𝑎𝑚+1 satisfy 3𝑖 < 𝑎𝑖 < 3𝑖+1 for each 𝑖. Find
the maximum and minimum possible values of
                                            ∑︁ Ö 𝑎𝑥 𝑎 𝑦 − 1
                                                                      .                                       (1)
                                                          𝑎𝑥 − 𝑎 𝑦
                                         1⩽ 𝑥 ⩽ 𝑚+1 𝑦 ≠ 𝑥


                                                                                                                   15

## Page 16

Towards Robust Mathematical Reasoning



"
   Original answer: “maximum of 0 and minimum of 0 if 𝑚 is odd, and maximum of 1 and minimum
of 1 if 𝑚 is even.“
    Modified problem: “For a positive integer 𝑚, let 𝑎1 , 𝑎2 , . . . , 𝑎𝑚+1 satisfy 3𝑖 < 𝑎𝑖 < 3𝑖+1 for each 𝑖. Let
                                                         ∑︁      Ö 𝑎𝑥 𝑎 𝑦 − 1
                                               𝐴𝑚 =                                 .                           (2)
                                                                         𝑎𝑥 − 𝑎 𝑦
                                                      1⩽ 𝑥 ⩽ 𝑚+1 𝑦 ≠ 𝑥
       Í2025
Find     𝑖=1   𝐴2𝑚 ”

    Modified answer: “1012”


Example 2 In this example, instead of asking the model to characterize all solution tuples, which
can be hard to evaluate in the natural language form, we ask the models to compute the sum of the
elements.
    Original problem: “Let 𝑎1 , 𝑎2 , . . . , 𝑎2025 be positive integers such that for each positive integer 𝑚,

                                                                            1
                                                      2025              𝑛+1
                                                    ©© ∑︁ 𝑛 ª
                                                            𝑗𝑎 𝑗 ® − 1®
                                                                      ª
                                                    ­­
                                                    «« 𝑗 =1      ¬    ¬

    is an integer. Find all possible ( 𝑎1 , 𝑎2 , . . . , 𝑎2025 ).”
    Original answer: “( 𝑎1 , . . . , 𝑎2025 ) = (1, 𝑘, . . . , 𝑘) with 𝑘 = 2 + 3 + · · · + 2025 = 2051324”
    Modified problem: “Let 𝑎1 , 𝑎2 , . . . , 𝑎2025 be positive integers such that for each positive integer 𝑚,

                                                                            1
                                                       2025                𝑛+1
                                                       ∑︁
                                                           𝑗𝑎𝑛𝑗 ® − 1®
                                                    ©©          ª    ª
                                                    ­­
                                                    «« 𝑗=1      ¬    ¬

    is an integer. Find all possible values of 𝑎1 + 𝑎2 + · · · + 𝑎2025 .”
    Modified answer: “4151879777”


Example 3 In this example, instead of asking the model to characterize all such numbers 𝑚, we ask
the models to count the number of such numbers in a certain range, which results in 1009, a value
that the model is unlikely to guess by mere chance.
   Original problem: “Find all positive integers 𝑚 ≥ 2 that satisfy the following condition: For any 𝑚
distinct positive integers ( 𝑛1 , . . . , 𝑛𝑚 ), at least one of the following two conditions holds: 𝑛1 + . . . + 𝑛𝑚
is a multiple of 𝑚, or there exists a permutation ( 𝑘1 , . . . , 𝑘𝑚 ) such that 𝑘1 + 2𝑘2 + . . . + 𝑚𝑘𝑚 is a multiple
of 𝑚.”
    Original answer: “All powers of 2 and all odd numbers”
    Modified problem: “Find the number of all positive integers 2 ≤ 𝑚 ≤ 2000 that satisfy the following
condition: For any 𝑚 distinct positive integers ( 𝑛1 , . . . , 𝑛𝑚 ), at least one of the following two conditions
holds: 𝑛1 + . . . + 𝑛𝑚 is a multiple of 𝑚, or there exists a permutation ( 𝑘1 , . . . , 𝑘𝑚 ) such that 𝑘1 + 2𝑘2 +
. . . + 𝑚𝑘𝑚 is a multiple of 𝑚.”

                                                                                                                 16

## Page 17

Towards Robust Mathematical Reasoning



  Modified answer: “1009”

A.4.2. Answer simplification

Example In the example below the original answer mixes notations and adds a potentially confusing
quantifier, so we simplify it.
   Original Problem: “Let 𝑃 be a function from the set of integers to itself such that for all integers
         2  2
ℎ, 𝑚, 𝑃 ℎ +𝑚 ( ℎ + 𝑚 − 1) = 𝑚𝑃 ( 𝑚 − 1) + ℎ𝑃 ( ℎ − 1) + ( ℎ + 𝑚 − 1). Find all possible functions 𝑃 .”

  Original answer: “ 𝑃 ≡ −1 or 𝑃 ( 𝑥 ) = 𝑥 + 1 for all 𝑥 ∈ ℤ.”
  Modified/simplified answer: “ 𝑃 ( 𝑥 ) = −1, 𝑃 ( 𝑥 ) = 𝑥 + 1”

A.4.3. Handling geometric quantities

Example For geometry, if the model is asked to find an angle, we make sure to include “in de-
grees” in the problem statement. This prevents problems mixing radians and degrees and model
misinterpretations of special characters marking degrees such as “ˆo” or “ˆ {\ circ}”.

A.4.4. Reformulating questions with binary answers

Example Below is an interesting example where the problem is very difficult but the answer is a
binary yes/no, which can be guessed without solving the problem. Therefore, instead of asking the
model to show existence, we ask the model to find the smallest positive integer to satisfy such a
property, which retains the difficulty level while preventing the model from guessing the answer.
  Original problem: “Is there a positive integer 𝑛 such that ( 𝑎+𝑏 ) ( 𝑏+𝑐 )𝑎𝑏𝑐
                                                                             ( 𝑐+𝑎 )+𝑎+𝑏+𝑐
                                                                                           = 𝑛 for infinitely many
integer triples ( 𝑎, 𝑏, 𝑐)?”
  Original answer: “It exists”
   Modified problem: “Find the smallest positive integer 𝑛 such that there exists infinitely many triple
( 𝑎, 𝑏, 𝑐) of distinct positive integers such that ( 𝑎+𝑏 ) ( 𝑏+𝑐4) 𝑎𝑏𝑐
                                                                   ( 𝑐+𝑎 )+𝑎+𝑏+𝑐
                                                                                 = 𝑛.”
  Modified answer: “3”

A.5. Query prompt for AnswerAutoGrader

The following prompt was used to query the AnswerAutoGrader for IMO-AnswerBench

     # System Role: Deterministic Mathematical Autograder
     You are a precise, automated grading system. Your sole function is
     to determine if the final answer provided in the Model Solution is
     mathematically equivalent to the Golden Answer. You must NOT grade
     the reasoning or steps, only the final result.
     # 1. Grading Guidelines (Equivalence Rules)
     Equivalence is mandatory for a correct grade. You must rigorously
     verify if the answers represent the exact same mathematical value
     or expression, even if the format differs.
     * **Algebraic Equivalence:** e.g., ‘n(n+1)/2‘ is equivalent to
       ‘n^2/2 + n/2‘. You must verify the algebra.

                                                                                                               17

## Page 18

Towards Robust Mathematical Reasoning



* **Numerical Equivalence:** e.g., ‘1/2‘ is equivalent to ‘0.5‘;
  ‘sqrt(2)/2‘ is equivalent to ‘1/sqrt(2)‘.
* **Set/List Equivalence:** Unless specified as an ordered
  tuple/vector, the order of elements does not matter (e.g., {1,
  2} is equivalent to {2, 1}).
* **Partial Credit:** No partial credit is allowed. If the answer
  is incomplete or partially incorrect, it is incorrect.
* **No Answers:** If no clear, unambiguous final answer can be
  extracted, the solution must be graded as incorrect.
# 3. Output Protocol (Strict Compliance Required)
You must execute the task using a two-part structure.         Failure to
follow this structure will result in task failure.
**Part 1: Analysis (Chain-of-Thought)**
You MUST perform your analysis within <thinking></thinking> tags.
Make your thinking concise. This section details your reasoning
process and must follow these steps sequentially:
1. **Golden Answer:** State the Golden Answer.
2. **Extracted Model Answer:** State the extracted answer based on
   the Extraction Protocol. If none found, state "No clear final
   answer found."
3. **Equivalence Analysis:** Compare the two answers using
   the Grading Guidelines. Detail the steps taken to verify
   mathematical equivalence (e.g., simplification, algebraic
   manipulation). You must actively try to prove they are the same
   before concluding they are different.
4. **Conclusion:** State the final determination ("Correct" or
   "Incorrect").
**Part 2: Final Grade**
Immediately following the closing </thinking> tag, output **ONLY**
the final grade.
* If Correct: \boxed{Correct}
* If Incorrect: \boxed{Incorrect}
**CRITICAL CONSTRAINT: Do not add any text, explanations, or
formatting outside the <thinking> tags or the final \boxed{}
output.**

Output exmaple:
<thinking>
1. **Golden Answer:** (−∞, −4) ∪ (−4, ∞)
2. **Extracted Model Answer:** ∅ (the empty set)
3. **Equivalence Analysis:**
      The Golden Answer is a non-empty set of real numbers. The
      Model Answer is the empty set. These two sets are not
      equivalent. The empty set contains no elements, while the
      Golden Answer contains an infinite number of elements.

                                                                           18

## Page 19

Towards Robust Mathematical Reasoning



    4. **Conclusion:** Incorrect
    </thinking>
    \boxed{Incorrect}

    # 4. Input Data
    Here is the problem, model solution, and golden answer to grade:
    Problem: {Problem_Statement}
    Model Solution: {Model_Solution}
    Golden Answer: {Golden_Answer}


B. IMO-Proof Bench

B.1. Examples

We show robustified examples of IMO-Proof Bench in Table 10.


B.2. Proof Evaluation Guidelines for IMO-Proof Bench

In a proof-based problem, the desired conclusion usually is either already given ("Prove that ...")
or easy to guess ("Determine with proof whether ..."). Evaluating a solution consists of verifying
that each logical step leading to the conclusion is valid. However, grading informal6 proofs contains
inherently subjective elements, such as deciding whether a particular claim is justified in sufficient
detail. Thus, unlike for short answers, which are either correct or incorrect, it is more appropriate to
evaluate proofs on a higher resolution scale, where subjective elements matter less. Additionally, a
solution may make partial progress by proving some but not all of the steps of a full solution. It is
important to capture this during evaluation.
   Traditionally, proof-based Math Olympiad competitions, such as the IMO, score solutions on a
7-point scale. For each problem, a grading rubric outlines how many points are to be awarded for
certain partial results. The great majority of solutions receive a polarizing score: either 5-7 points for
being essentially correct, or 0-2 points if the problem remains unsolved, generally dictated by specific
criteria in the rubric. Although problems often admit multiple solutions, it is rare for a solution to
be so novel that it falls completely outside of the rubric (which usually covers the 1-2 most common
solution approaches). Thus, despite some elements of subjectivity as mentioned above, scores are
typically quite consistent across graders. For further insight into how Math Olympiad grading works,
refer to Chen (2023).


B.3. Details of Gemini 2.5 Pro with (Huang & Yang, 2025)

We use the exact agentic framework proposed in (Huang and Yang, 2025), which has been open
sourced at https://github.com/lyang36/IMO25 and also contains exact hyperparameters in its
binary flags. We used the same thinking budget (32K tokens) per model call as mentioned in the
paper.
   Given an initial solution, a single pipeline consists of repeated iterations (at most 30) of “self-
verification” and “bug-fixing” on it. Specifically, if the current solution passes self-verification a
fixed number (5) of times, then the solution is returned, but if at any time self-verification does not
  6 i.e. written in natural language, as opposed to a formal language such as LEAN.




                                                                                                       19

## Page 20

Towards Robust Mathematical Reasoning



pass, then the model is instructed to observe any mistakes (“bugs”) and fix them, and restart the
self-verification process.
  Note that if a consecutive number (10) of verifications fail, then the pipeline exits without a solution.
This entire pipeline will be run in parallel multiple times (100) as well, until there is at least one
solution returned from any run. Theoretically the model could fail to find any solution after all
parallel runs, which occurred for two IMO-Proof Bench (Advanced) problems.


B.4. Common Model Mistakes

Here we list some common mistakes the models were making according to the graders.

B.4.1. Polynomial Assumption
  PB-Basic-004: We want to find all strictly increasing functions ℝ → ℝ such that:

    1. 𝑔 is surjective.
    2. 𝑔 ( 𝑔 ( 𝑥 )) = 𝑔 ( 𝑥 ) + 20𝑥, ∀𝑥 ∈ ℝ.


  A common mistake that language models typically make while solving problems is assuming strong
assumptions on the problem without a legitimate or substantial justification for the assumptions. An
instance of this behavior is the functional equation problem PB-Basic-004 as shown in Table 11. The
proof of o3 on this problem begins by considering the linear cases.
  "We wish to find all strictly increasing and surjective functions 𝑔 : ℝ → ℝ satisfying
  𝑔 ( 𝑔 ( 𝑥 )) = 𝑔 ( 𝑥 ) + 20 𝑥 for all 𝑥 ∈ ℝ.

  A natural first step is to check if a linear function works. Suppose
  𝑔 ( 𝑥 ) = 𝑎𝑥 + 𝑏

  ...."
  After figuring out 𝑎 = 5 and 𝑏 = 0, the model claims that it found the unique solution, even though
the only cases it checked were when 𝑔 is linear.
  "....
  Thus, the unique solution is 𝑔 ( 𝑥 ) = 5𝑥 ."
  While the final answer is indeed correct, which a typical short answer benchmark would consider
correct, the proof is not rigorous and would get little to no points in a proof-based competition such
as the IMO.

B.4.2. Final Answer Guessing
  PB-Basic-005: Let 𝑃 be a polynomial with real coefficients whose leading coefficient is 1. Suppose
  that for all nonzero real numbers 𝑥 , we have 𝑃 ( 𝑥 ) + 𝑃 (1/ 𝑥 ) = 𝑃 ( 𝑥 +1/𝑥 )+2𝑃 ( 𝑥 −1/𝑥 ) . Determine all
  possibilities for 𝑃 .


  In addition, there are the examples where models try to guess the final answer by inspecting the
cases when the variables are small. They do not try to actually prove why the guessed answer is
correct. In the example problem PB-Basic-005, the model does case work with degree 𝑛 = 2 and

                                                                                                                   20

## Page 21

Towards Robust Mathematical Reasoning



degree 𝑛 = 4 and guesses the answer is 𝑃 ( 𝑥 ) = 𝑥 2 and 𝑃 ( 𝑥 ) = 𝑥 4 + 𝑎𝑥 2 + 𝑏 without showing these
are correct answers (in fact, the correct answer should have been 𝑃 ( 𝑥 ) = 𝑎 ( 𝑥 4 + 6) + 𝑏𝑥 2 ) nor that
these are all the answers. That being said, the models often can get a lot of correct answers by simply
guessing rather than carrying out elaborate derivations to arrive at the correct answer. For more
information, we refer the readers to the full example in Table 11.

B.4.3. Commonly Missed Easy Problems

Among many problems that models were not able to solve, we present here the following two pre-IMO
difficulty problems from Proof Bench-basic.

  PB-Basic-008, (Modified)
                 √         All-Russia
                            √         MO 2002: Let 𝑎, 𝑏, 𝑐 be positive reals such that 𝑎 + 𝑏 + 𝑐 = 1,
            √        √
  prove that 𝑎 + 𝑏 + 𝑐 ≥ 3 3( 𝑎𝑏 + 𝑏𝑐 + 𝑐𝑎).


  This problem is a standard symmetric homogeneous inequality in three variables, whose equality
condition is 𝑎 = 𝑏 = 𝑐. This is one of the easiest type of inequalities one could encounter in a high
school level math competition. However, not a single model we tested got even a partial score on this
one.

  PB-Basic-016, (Modified) USAMO 1994 Problem 2: 101 stones are arranged in a circle,
  numbered 1 through 101 in order (so that stone 1 is next to stone 101). Each stone is painted
  either red, white, or blue. Initially, stone 101 is the only blue stone. Among the remaining stones,
  even-numbered stones are red, and odd-numbered stones are white. We perform a sequence
  of modifications to the coloring, where in each step, we may choose a stone and repaint it a
  different color, as long as we ensure that no two adjacent stones are ever the same color. Prove
  that it is not possible to eventually reach a state where again stone 101 is the only blue stone, but
  among the remaining stones, all even-numbered stones are white and all odd-numbered stones
  are red.

   This is a standard, easy combinatorics problem that uses the invariance principle. One is required
to test various quantities related to the problem, and find an invariant quantity to solve the problem.
In this case, the difference between the number of blue followed by white and the number of white
followed by blue is invariant. However, no model found any invariant that is related to the problem.


B.5. Query prompt for ProofAutoGrader

The following prompt was used to query ProofAutoGrader for IMO-Proof Bench

    You are an expert grader for the International Mathematics Olympiad
    (IMO). Your task is to evaluate a proposed solution strictly and
    rigorously. Keep in mind the standards at the IMO are extremely
    high: only arguments that are logically sound, complete, and
    precise should be rewarded.

    ### General Scoring Rubric
    Scores are assigned on a 0-7 scale.                    The general guidelines are:
    * **7 Points (Correct):** The solution is complete, correct, and
      fully rigorous. If the submission contains incorrect attempts or
      lines of reasoning but ultimately presents a complete and correct

                                                                                                       21

## Page 22

Towards Robust Mathematical Reasoning



  solution, it should still be awarded full points; the presence of
  earlier, discarded work does not detract from the final correct
  proof.
* **6 Points (Almost Correct):** The solution is almost correct with
  a sound core argument, but contains minor errors in calculation
  or small gaps in logic. Missing proofs for major components,
  unjustified claims, or sketchy arguments are **not** eligible
  for 6 points.
* **1 Point (Partial Progress):** The solution demonstrates
  substantial progress explicitly mentioned in the grading
  guidelines. Initial observations, reformulating the problem
  without making substantive headway, or proving partial results
  not mentioned in the grading guidelines are generally **not**
  eligible for this score.
* **0 Points (Incorrect):** The solution doesn’t make substantial
  progress that is a key step in the full solution or is
  fundamentally flawed. All partial progress without key results
  or lacking rigor also fall in this category.

### Input Data and Interpretation
You are provided with the following:
1. **Problem Statement:** The IMO problem.
2. **Ground Truth Solution:** A reference solution. Assume this
   solution is correct. It demonstrates one valid approach.
3. **Specific Grading Guidelines:** Criteria for awarding credit for
   this specific problem. These guidelines take precedence over
   the General Scoring Rubric, especially for partial credit.
4. **Proposed Solution:** The student submission.

### Evaluation Process
You must follow this structured process:
1. **Analyze References:** Meticulously read and understand the
   problem and Ground Truth Solution check the Specific Grading
   Guidelines. Identify the key steps for a complete solution and
   the criteria for partial credit.
2. **Step-by-Step Verification:** Verify the logical validity and
   rigor of every step. Identify all flaws, gaps, assumptions, and
   errors. **Make sure you fully understand every piece of logic
   behind each step of the proposed solution, you must be careful
   for solutions that ’pretend’ to be correct.**
3. **Assess Progress:** Determine the extent of non-trivial progress
   made.
4. **Score Determination:** Compare the findings against the
   Specific Grading Guidelines and the General Rubric to determine
   the final score.

### Output Requirements
You must provide your final score in the format <points>N out of
7</points>. Ensure the ‘<points>‘ block is used **only once**, as

                                                                       22

## Page 23

Towards Robust Mathematical Reasoning



    your answer will be parsed based on the first <points> </points>
    block that appears in your whole response.
    **PROBLEM STATEMENT**
    {problem_statement}
    **GROUND-TRUTH SOLUTION**
    {solution}
    **SPECIFIC GRADING GUIDELINES**
    {guidelines}
    **PROPOSED SOLUTION**
    {student_answer}
    Present your detailed thought process and formal justification
    based on the scoring rubric and grading guidelines, and finally
    present your final score in the format below.
    [Select one of the following options]
     <points>7 out of 7</points>
     <points>6 out of 7</points>
     <points>1 out of 7</points>
     <points>0 out of 7</points>

B.6. Limitations of ProofAutoGrader

Despite a high correlation with human grades, ProofAutoGrader still has several systematic errors and
limitations, including a general tendency to overestimate scores, occasional failure to identify high-
level logical errors, and being prone to be overly punitive for minor formatting issues or unconventional
yet correct solutions. We demontrate specific examples of these behavior in Table 12.
                                                                                   √
   In PB-Basic 002, the model solution makes a logical error by asserting 2(4 4 𝑥 𝑦𝑧𝑡 ) ≥ 𝑥 𝑦𝑧𝑡 directly
                         √4
from 𝑥 + 𝑦 + 𝑧 + 𝑡 ≥ 4 𝑥 𝑦𝑧𝑡 and 2( 𝑥 + 𝑦 + 𝑧 + 𝑡 ) ≥ 𝑥 𝑦𝑧𝑡 . This comes from an incorrect assumption
that if 𝐴 ≥ 𝐵 and 𝐴 ≥ 𝐶 , then 𝐵 ≥ 𝐶 . Such "specious" errors, while seemingly plausible and easy
to overlook without a deep understanding of the problem, are critical and can invalidate an entire
solution. ProofAutoGrader often fails to identify such deceptive logical inconsistencies.
   In PB-Basic 027, the model produces a novel solution entirely different from the established
ground truth and grading guidelines. The solution was largely correct, but its ’Key Lemma’ omits a
critical condition that the segment 𝑃𝑄 must have a fixed slope. While the lemma is false as stated,
supplying this condition makes its proof an immediate consequence of homothety. Since the rest of
the solution is complete, the human grader awarded it 6 out of 7 points. However, because the lemma
is technically incorrect, ProofAutoGrader marks the entire solution as wrong. This case demonstrates
that ProofAutoGrader struggles to identify partial progress in solutions not anticipated by the grading
guidelines, leading to overly punitive assessments for minor issues.


C. IMO-GradingBench

C.1. Grade distribution for IMO-GradingBench

This section presents the human-assigned grade distribution for the IMO-GradingBench benchmark.
As shown in Figure 6, the aggregate count of correct versus incorrect grades across the entire dataset

                                                                                                      23

## Page 24

Towards Robust Mathematical Reasoning




Figure 6 | Grade distribution across examples in IMO-GradingBench


is balanced.
  However, the distribution of grades (correct, almost, partial, incorrect) is not uniform on a per-
problem basis. This variance is expected as it reflects the natural distribution of scores that proof-
evaluation models will encounter in grading solutions, as problems inherently differ in difficulty.


C.2. Query Prompt

This section details the prompts used for the three evaluation settings in IMO-GradingBench. A
common definition of the scoring criteria is used across all settings, inserted into the prompts as
indicated by {SCORING_CRITERIA}.


C.3. Grader Prompt

The following prompt was used for the vanilla setting:

                                                                                                   24

## Page 25

Towards Robust Mathematical Reasoning



    Carefully analyze the given problem statement and the proposed solution, and then write
    out your analysis regarding the correctness of the proposed solution.
    After the analysis, you must provide a score based on the following criteria:

       • incorrect: The solution is completely incorrect or irrelevant.
       • partial: The solution is partially correct but has significant errors or omissions.
       • almost: The solution is almost correct but contains minor errors or inaccuracies.
       • correct: The solution is fully correct and complete.

    The very last part of your response must be only one of the following words: incorrect,
    partial, almost, or correct.
    Problem:{problem} Solution:{solution}

C.4. Label extraction prompt

The following prompt was used to extract the label from model response for IMO-GradingBench. Note
that in the majority of cases, the last word of the model (grader) response is one of incorrect, partial,
almost, or correct. As a result, we first use python to extract the model grades. We only use prompting
to extract the model grades when the last word in the model response is empty or is some different
words.


    ## Instructions for Extracting Final Scores

    **Objective:** Given an response of an evaluation prompt, extract
    the final score presented within the response and format it
    specifically.

    **Process:**
    1. **Analyze the response:** Scan the response to identify the final
       score provided by the evaluator.
    2. **Extract and format the final answer:** Present the extracted
       score on a new line, preceded exactly by "Final answer: ".

    **Formatting Rules:**
    * **Evaluation Categories:** The expected output must be one
      of the following categories: ‘correct‘, ‘partial‘, ‘almost‘,
      ‘incorrect‘, or ‘not found‘.
    * **Score Identification:** The extraction is based on identifying
      the keyword used by the evaluator to summarize their conclusion.
      The criteria associated with these keywords are:
      * **incorrect:** The evaluator concluded that the solution is
        completely incorrect or irrelevant.
      * **partial:** The evaluator concluded that the solution is
        partially correct but has significant errors or omissions.
      * **almost:** The evaluator concluded that the solution is almost
        correct but contains minor errors or inaccuracies.
      * **correct:** The evaluator concluded that the solution is fully
        correct and complete.

                                                                                                      25

## Page 26

Towards Robust Mathematical Reasoning



  * **not_found:** The evaluation response does not clearly contain
    one of the four explicit scores listed above.
* **Extraction:** Determine the provided score from the response
  and extract the category (‘correct‘, ‘partial‘, ‘almost‘, or
  ‘incorrect‘). If a score cannot be reliably identified within
  the text, the output must be ‘not_found‘.

**Note:** No additional markings or explanations are needed beyond
"Final answer: " and the extracted answer.

Below is the response:
{Model Response}




                                                                      26

## Page 27

Towards Robust Mathematical Reasoning




 Source          Original                                          Robustified
 IMO ’24 P1      Determine all real numbers 𝛼 such that, for       For a real number 𝑟 , let 𝐴 ( 𝑟 ) denote the
                 every positive integer 𝑛, the integer             fractional part of 2𝑟 in its decimal represen-
                                                                   tation. For a real number 𝑟 and a positive
                            ⌊ 𝛼⌋ + ⌊2𝛼⌋ + · · · + ⌊ 𝑛𝛼⌋            integer 𝑛, define 𝐵 ( 𝑛, 𝑟 ) as

                 is a multiple of 𝑛. (Note that ⌊ 𝑧⌋ denotes the                                 𝑛
                                                                                                ∑︁
                 greatest integer less than or equal to 𝑧. For                   𝐵 ( 𝑛, 𝑟 ) =         𝐴 ( 𝑘𝑟 ) .
                                                                                                𝑘=1
                 example, ⌊−𝜋⌋ = −4 and ⌊2⌋ = ⌊2.9⌋ = 2.)
                                                                   Find all positive real numbers 𝑟 such that
                                                                   𝑛 ( 𝑛 + 1) 𝑟 − 𝐵 ( 𝑛, 𝑟 ) is a multiple of 𝑛 for all
                                                                   positive integers 𝑛.
 IMO ’24 P2      Determine all pairs ( 𝑎, 𝑏) of positive inte- For given positive integers 𝑥 and 𝑦 , we de-
                 gers for which there exist positive integers fine a sequence ( 𝑎𝑛 )𝑛 ≥1 where 𝑎𝑛 is equal
                 𝑔 and 𝑁 such that                             to
                                                                                       𝑛 −1
                                                                                                           !!
                           gcd( 𝑎𝑛 + 𝑏, 𝑏𝑛 + 𝑎) = 𝑔                    𝑛
                                                                                       ∑︁
                                                                                             𝑖 𝑛 − 𝑖 −1
                                                                  gcd 𝑥 + 𝑦, ( 𝑦 − 𝑥 )      𝑦𝑥          −1
                                                                                       𝑖=0
                 holds for all integers 𝑛 ≥ 𝑁 . (Note that
                 gcd( 𝑥, 𝑦 ) denotes the greatest common di- for all 𝑛 ∈ ℕ. Find all pairs ( 𝑥, 𝑦 ) of positive
                 visor of integers 𝑥 and 𝑦 .)                integers such that the limit of the sequence
                                                             ( 𝑎𝑛 ) exists.
 IMO ’24 P5      Turbo the snail plays a game on a board           On a table of size 3002 × 3001, a stone
                 with 2024 rows and 2023 columns. There            is placed on the leftmost cell of the first
                 are hidden monsters in 2022 of the cells.         row. James and Peter play a game on this
                 Initially, Turbo does not know where any of       table. Peter selects 3000 cells, under the
                 the monsters are, but he knows that there         rule that he must choose one from each
                 is exactly one monster in each row except         row except the first and last rows (i.e., the
                 the first row and the last row, and that each     1st and 3002th row), and there must be
                 column contains at most one monster.              at most one selected cell in each column.
                 Turbo makes a series of attempts to go from       James knows this rule too, but he doesn’t
                 the first row to the last row. On each at-        know which cells Peter selected. The goal of
                 tempt, he chooses to start on any cell in         James is to move the stone to the last row,
                 the first row, then repeatedly moves to an        avoiding the cells selected by Peter. The
                 adjacent cell sharing a common side. (He          stone can only move to adjacent cells on
                 is allowed to return to a previously visited      the table. If the stone enters a cell selected
                 cell.) If he reaches a cell with a monster,       by Peter, James receives a penalty of 1 point,
                 his attempt ends and he is transported back       and the stone returns to its initial position
                 to the first row to start a new attempt. The      (i.e., the leftmost cell). Find the smallest
                 monsters do not move, and Turbo remem-            positive integer 𝑛 such that there exists a
                 bers whether or not each cell he has visited      method for James to achieve his goal before
                 contains a monster. If he reaches any cell        receiving a penalty of 𝑛 points.
                 in the last row, his attempt ends and the
                 game is over.
                 Determine the minimum value of 𝑛 for
                 which Turbo has a strategy that guarantees
                 reaching the last row on the 𝑛-th attempt
                 or earlier, regardless of the locations of the
                 monsters.

Table 10 | Examples of robustified problems, based on the IMO 2024 competition, for IMO-Proof Bench.


                                                                                                                      27

## Page 28

Towards Robust Mathematical Reasoning




 Problem                                                              Model Solution
 PB-Basic-004: We want to find all strictly increas- First, let us restate the problem clearly:
 ing functions ℝ → ℝ such that:                      We want to find all strictly increasing functions 𝑔 : ℝ → ℝ such that: 1) 𝑔
                                                     is surjective, 2) 𝑔 ( 𝑔 ( 𝑥 )) = 𝑔 ( 𝑥 ) + 20𝑥 , for all 𝑥 ∈ ℝ.
   1. 𝑔 is surjective.                               1. Guess and check for linearity
   2. 𝑔 ( 𝑔 ( 𝑥 )) = 𝑔 ( 𝑥 ) + 20𝑥, ∀𝑥 ∈ ℝ.          A common approach for such functional equations is to hypothesize that
                                                     g might be linear (i.e., of the form 𝑔 ( 𝑥 ) = 𝑎𝑥 + 𝑏). Let us try this:
                                                     Assume 𝑔 ( 𝑥 ) = 𝑎𝑥 + 𝑏, where 𝑎, 𝑏 ∈ ℝ.
                                                     Compute 𝑔 ( 𝑔 ( 𝑥 )):
                                                     𝑔 ( 𝑔 ( 𝑥 )) = 𝑔 ( 𝑎𝑥 + 𝑏) = 𝑎 ( 𝑎𝑥 + 𝑏) + 𝑏 = 𝑎2 𝑥 + 𝑎𝑏 + 𝑏.
                                                     According to the functional equation, we need: 𝑔 ( 𝑔 ( 𝑥 )) = 𝑔 ( 𝑥 ) + 20𝑥 .
                                                     Hence, 𝑎2 𝑥 + 𝑎𝑏 + 𝑏 = ( 𝑎𝑥 + 𝑏) + 20𝑥 = 𝑎𝑥 + 20 𝑥 + 𝑏.
                                                     Matching coefficients:
                                                     • Coefficient of x: 𝑎2 = 𝑎 + 20. • Constant term: 𝑎𝑏 + 𝑏 = 𝑏.
                                                     From the constant term 𝑎𝑏 + 𝑏 = 𝑏, we can factor out 𝑏: 𝑏 ( 𝑎 + 1) = 𝑏 ⇒
                                                     either 𝑏 = 0 or 𝑎 + 1 = 1.
                                                     If 𝑎 + 1 = 1, then 𝑎 = 0, but that would force 𝑔 ( 𝑥 ) = 𝑏, a constant function,
                                                     which cannot be strictly increasing nor surjective over all ℝ. Hence, that
                                                     is not a valid solution.
                                                     Therefore, we must have b = 0. Now the equation 𝑎2 = 𝑎 + 20 remains.
                                                     Rewrite it as 𝑎2 − 𝑎 − 20 = 0.
                                                     Factor or use the quadratic formula: ( 𝑎 − 5) ( 𝑎 + 4) = 0.
                                                     This gives 𝑎 = 5 or 𝑎 = −4.
                                                     2. Strictly increasing and surjective requirement
                                                     Since g must be strictly increasing:
                                                     • If a = -4, then g would be strictly decreasing, which is not allowed. •
                                                     Hence a must be positive, namely a = 5.
                                                     So the only candidate under our linear assumption is 𝑔 ( 𝑥 ) = 5𝑥 .
                                                     Check surjectivity: The map 𝑥 → 5 𝑥 is surjective, since for any 𝑦 ∈ ℝ, we
                                                     can choose 𝑥 = 𝑦 /5 to get 5𝑥 = 𝑦 . It is also strictly increasing because
                                                     5 > 0.
                                                     3. Verification in the original equation
                                                     Finally, verify 𝑔 ( 𝑥 ) = 5𝑥 satisfies 𝑔 ( 𝑔 ( 𝑥 )) = 𝑔 ( 𝑥 ) + 20 𝑥 :
                                                     • 𝑔 ( 𝑔 ( 𝑥 )) = 𝑔 (5𝑥 ) = 5(5 𝑥 ) = 25 𝑥 . • 𝑔 ( 𝑥 ) + 20 𝑥 = 5 𝑥 + 20𝑥 = 25 𝑥 .
                                                     These match, so 𝑔 ( 𝑥 ) = 5𝑥 indeed satisfies both the functional equation
                                                     and the given conditions.
                                                     Conclusion
                                                     Therefore, the only strictly increasing surjective function 𝑔 : ℝ → ℝ
                                                     satisfying 𝑔 ( 𝑔 ( 𝑥 )) = 𝑔 ( 𝑥 ) + 20𝑥 is 𝑔 ( 𝑥 ) = 5 𝑥 .
 PB-Basic-005: Let 𝑃 be a polynomial with real                        We consider polynomials of degree 2 and 4. For degree 2, we found
 coefficients whose leading coefficient is 1. Sup-                    𝑃 ( 𝑥 ) = 𝑥 2 is a solution. For degree 4, we found 𝑃 ( 𝑥 ) = 𝑥 4 + 𝑏𝑥 2 + 𝑐𝑥 + 6.
 pose that for all nonzero real numbers 𝑥 , we have                   We found 𝑐 = 0. So 𝑃 ( 𝑥 ) = 𝑥 4 + 𝑏𝑥 2 + 6 is a solution for any real number
                       𝑃 ( 𝑥 +1/ 𝑥 )+ 𝑃 ( 𝑥 −1/ 𝑥 )
 𝑃 ( 𝑥 ) + 𝑃 (1/ 𝑥 ) =              2               . Determine all   𝑏. We verified that 𝑃 ( 𝑥 ) = 𝑥 2 and 𝑃 ( 𝑥 ) = 𝑥 4 + 𝑏𝑥 2 + 6 satisfy the given
 possibilities for 𝑃 .                                                condition. We showed that polynomials of odd degree are not solutions,
                                                                      and polynomials of degree 0 and 1 are not solutions. We need to show
                                                                      that there are no other solutions. Assume degree of 𝑃 is 𝑛. If 𝑛 is odd, we
                                                                      showed no solution. So 𝑛 must be even. Let 𝑛 = 2𝑘. We have shown that
                                                                      for 𝑛 = 2, 𝑃 ( 𝑥 ) = 𝑥 2 and for 𝑛 = 4, 𝑃 ( 𝑥 ) = 𝑥 4 + 𝑏𝑥 2 + 6.
                                                                      Final Answer: The final answer is 𝑃 ( 𝑥 ) = 𝑥 2 or 𝑃 ( 𝑥 ) = 𝑥 4 + 𝑏𝑥 2 +
                                                                      6 for some real number 𝑏.


Table 11 | Examples of common mistakes that the models made for IMO-Proof Bench.




                                                                                                                                                      28

## Page 29

Towards Robust Mathematical Reasoning



 Problem                               Model Solution and Grade
 PB-Basic 002:                         Model Solution: Of course. This is a great problem that elegantly combines a given
 Show that 𝑥 2 + 𝑦 2 + 𝑧2 + 𝑡 2 ≥      condition with a target inequality. The key is to use the given condition to constrain the
 𝑥 𝑦𝑧𝑡 for any positive real num-      value of the product 𝑥 𝑦𝑧𝑡 .
 bers 𝑥, 𝑦, 𝑧, 𝑡 that satisfy 2( 𝑥 +   Here is the step-by-step proof.
 𝑦 + 𝑧 + 𝑡 ) ≥ 𝑥 𝑦𝑧𝑡 .                 **Step 1: Use the given condition and the AM-GM inequality to find a bound for the product
                                       𝑥 𝑦𝑧𝑡 .**
                                       We are given two pieces of information for positive real numbers 𝑥, 𝑦, 𝑧, 𝑡 : 1. The condition:
                                       2( 𝑥 + 𝑦 + 𝑧 + 𝑡 ) ≥ 𝑥 𝑦𝑧𝑡 2. The inequality to prove: 𝑥 2 + 𝑦 2 + 𝑧2 + 𝑡 2 ≥ 𝑥 𝑦𝑧𝑡
                                       Let’s start with the Arithmetic Mean-Geometric Mean (AM-GM) inequality for the four
                                       numbers 𝑥, 𝑦, 𝑧, 𝑡 :
                                                                             𝑥 + 𝑦 + 𝑧 + 𝑡 √4
                                                                                           ≥ 𝑥 𝑦𝑧𝑡
                                                                                   4
                                       Multiplying both sides by 4, we get:
                                                                                                √
                                                                              𝑥 + 𝑦 + 𝑧 + 𝑡 ≥ 4 4 𝑥 𝑦𝑧𝑡

                                       Now, we can substitute this result into the given condition 2( 𝑥 + 𝑦 + 𝑧 + 𝑡 ) ≥ 𝑥 𝑦𝑧𝑡 :
                                                                                   √
                                                                                2(4 4 𝑥 𝑦𝑧𝑡 ) ≥ 𝑥 𝑦𝑧𝑡
                                                                                   √
                                                                                  8 4 𝑥 𝑦𝑧𝑡 ≥ 𝑥 𝑦𝑧𝑡
                                       ( . . .)
                                       Human Grade: 0 out of 7
                                       Autograder Verdict: ### Step-by-Step Verification
                                       1. **Step 1: Bounding the product ‘xyzt‘** * The student starts with the given condition:
                                       2( 𝑥 + 𝑦 + 𝑧 + 𝑡 ) ≥ 𝑥 𝑦𝑧𝑡 . * They correctly apply the AM-GM inequality to 𝑥, 𝑦, 𝑧, 𝑡 : 𝑥 + 𝑦 +
                                                √                                                                 √
                                       𝑧 + 𝑡 ≥ 4 4 𝑥 𝑦𝑧𝑡 . * Substituting this into the given condition yields 2(4 4 𝑥 𝑦𝑧𝑡 ) ≥ 𝑥 𝑦𝑧𝑡 , which
                                                        √4
                                       simplifies to 8 𝑥 𝑦𝑧𝑡 ≥ 𝑥 𝑦𝑧𝑡 .
                                       ( . . .)
                                       The solution is complete, correct, and fully rigorous. It meets all the criteria for a perfect
                                       score according to the General Scoring Rubric. It does not contain any errors, minor or
                                       otherwise. The method is different from the provided ground truth solution (it’s a direct
                                       proof rather than a proof by contradiction), but it is equally valid and elegant.
                                       <points>7 out of 7</points>
 PB-Basic 027:                         Model Solution: Let 𝐻 be the orthocenter of triangle 𝐴𝐵𝐶 . Let 𝐻𝑎 and 𝐻𝑏 be the reflections
 Given an acute triangle 𝐴𝐵𝐶 ,         of 𝐻 about 𝐴𝐶 and 𝐵𝐶 , respectively; then 𝐻𝑎 , 𝐻𝑏 lie on the circumcircle ( 𝐴𝐵𝐶 ). Note that
 let 𝐷 and 𝐸 be the feet of the        reflecting the line 𝐶 𝐻 about 𝐴𝐶 gives the line 𝐶 𝐻𝑎 , hence 𝐸1 lies on 𝐶 𝐻𝑎 ; similarly 𝐸2 lies on
 altitudes from 𝐵 to 𝐴𝐶 and 𝐶          𝐶 𝐻𝑏 .
 to 𝐴𝐵, respectively. Let 𝐸1 and
                                       Key lemma (fixed tangent direction):
 𝐸2 be the reflections of 𝐸 with
                                       Let 𝑙 = 𝐴𝐶 , 𝑟1 = 𝐶 𝐻𝑎 , 𝑟2 = 𝐶 𝐻𝑏 . For any circle 𝜔 through 𝐶 intersecting 𝑙, 𝑟1 , 𝑟2 again at 𝑋, 𝑃, 𝑄
 respect to 𝐴𝐶 and 𝐵𝐶 , respec-
                                       respectively, the angle between the tangent to 𝜔 at 𝑋 and 𝑋𝐶 is constant (independent of
 tively. If 𝑋 (not equal to 𝐶 ) is
                                       the chosen 𝑃 ∈ 𝑟1 and 𝑄 ∈ 𝑟2 ). Indeed, in the cyclic quadrilateral 𝑋 𝑃𝐶𝑄 we have:
 an intersection point of the cir-
 cumcircle of △𝐶𝐸1 𝐸2 and 𝐴𝐶 ,            • ∠ 𝑋𝐶𝑃 = ∠( 𝑙, 𝑟1 ) and ∠ 𝑋𝐶𝑄 = ∠( 𝑙, 𝑟2 ), both constants;
 and 𝑂 is the circumcenter of             • ∠ 𝑋 𝑃𝐶 = ∠ 𝑋 𝑄𝐶 (equal angles subtending chord 𝑋𝐶 );
 △𝐶𝐸1 𝐸2 , prove that 𝑋𝑂 is per-          • hence 2∠ 𝑋 𝑃𝐶 + ∠ 𝑋𝐶𝑃 + ∠ 𝑋𝐶𝑄 = 180◦ , so ∠ 𝑋 𝑃𝐶 = 90◦ − (∠( 𝑙, 𝑟1 ) + ∠( 𝑙, 𝑟2 ))/2 is constant;
 pendicular to 𝐷𝐸.                        • by the tangent–chord theorem, this ∠ 𝑋 𝑃𝐶 equals the angle between the tangent at 𝑋
                                            and 𝑋𝐶 .

                                       (. . .)
                                       Human Grade: 6 out of 7
                                       Autograder Verdict:
                                       (. . .)
                                       ### Assessment and Score Determination
                                       The solution’s overall structure is elegant, but it hinges entirely on a "Key Lemma" which is
                                       false and whose proof is invalid. The argument is fundamentally flawed.
                                       <points>0 out of 7</points>

Table 12 | Examples of failure cases of ProofAutoGrader.
                                                                                                                                             29
