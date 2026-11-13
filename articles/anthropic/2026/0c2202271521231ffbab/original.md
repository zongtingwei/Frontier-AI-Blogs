# The Hot Mess of AI: How Does Misalignment Scale with Model Intelligence and Task Complexity?

Source: https://arxiv.org/pdf/2601.23045

## Page 1

Published as a conference paper at ICLR 2026




                                         T HE H OT M ESS OF AI: H OW D OES M ISALIGNMENT
                                         S CALE W ITH M ODEL I NTELLIGENCE AND
                                         TASK C OMPLEXITY ?
                                          Alexander Hägele∗1,2          Aryo Pradipta Gema1,3           Henry Sleight4         Ethan Perez5
                                          Jascha Sohl-Dickstein∗5
                                          1
                                              Anthropic Fellows Program 2 EPFL 3 University of Edinburgh 4 Constellation 5 Anthropic
                                          ∗
                                              alexander.hagele@epfl.ch, jascha@anthropic.com




arXiv:2601.23045v2 [cs.AI] 10 Apr 2026
                                                                                      A BSTRACT
                                                    As AI becomes more capable, we entrust it with more general and consequential
                                                    tasks. The risks from failure grow more severe with increasing task scope. It
                                                    is therefore important to understand how extremely capable AI models will fail:
                                                    Will they fail by systematically pursuing goals we do not intend? Or will they fail
                                                    by being a hot mess, and taking nonsensical actions that do not further any goal?
                                                    We operationalize this question using a bias-variance decomposition of the errors
                                                    made by AI models: An AI’s error-incoherence on a task is measured over test-
                                                    time randomness as the fraction of its error that stems from variance rather than
                                                    bias in task outcome. Across all tasks and frontier models we measure, the longer
                                                    models spend reasoning and taking actions, the more incoherent their failures be-
                                                    come. Error-incoherence changes with model scale in a way that is experiment
                                                    dependent. However, in several settings, larger, more capable models are more in-
                                                    coherent than smaller models. Consequently, scale alone seems unlikely to elim-
                                                    inate error-incoherence. Instead, as more capable AIs pursue harder tasks, requir-
                                                    ing more sequential action and thought, our results predict failures to be accom-
                                                    panied by more incoherent behavior. This suggests a future where AIs sometimes
                                                    cause industrial accidents (due to unpredictable misbehavior), but are less likely
                                                    to exhibit consistent pursuit of a misaligned goal. This increases the relative im-
                                                    portance of alignment research targeting reward hacking or goal misspecification.
                                                                      hot-mess-of-ai               hot-mess-data

                                         1      I NTRODUCTION
                                         There are an increasing number of predictions that AI will soon be more capable than human
                                         beings (Kwa et al., 2025; Maslej et al., 2025; Pimpale et al., 2025), and will replace human labor
                                         in many domains (Chen et al., 2025b; Handa et al., 2025; Dominski & Lee, 2025; Eloundou et al.,
                                         2024; Johnston & Makridis, 2025). We already rely on AI for consequential tasks such as writing
                                         critical software (DeepMind, 2025; Appel et al., 2025), determining bail amounts (Fine et al., 2025),
                                         and deciding what stories to present in news feeds (Liu et al., 2024; Gao et al., 2024b; Yada &
                                         Yamana, 2025). Despite its increasing capabilities, AI often behaves in ways we do not intend. Due
                                         to its high-stakes use cases, it is important to understand how and when AI can be expected to fail.
                                         One class of AI risk is misalignment risk (Bostrom, 2014; Russell, 2019; Greenblatt et al., 2024).
                                         Misalignment risk is the concern that AI will pursue a goal that is different from the goal its creators
                                         intended to instill, and that it will pursue that goal with superhuman competence. If a superhuman
                                         agent pursues a misaligned goal, it might do things like seize power as an instrumental step to
                                         achieving its goal (Hubinger et al., 2019).
                                         However, this scenario assumes that unintended behavior stems from systems that not only pursue
                                         the wrong objective, but remain coherent optimizers over a long horizon. Large language models
                                         (LLMs), prior to reinforcement learning, are dynamical systems, but not optimizers. They have to
                                         be trained to act as an optimizer, and trained to align with human intent. It is not clear which of
                                         these trained properties will tend to be more robust, and which will be most likely to cause failures


                                                                                            1

## Page 2

Published as a conference paper at ICLR 2026




                                         Models Often Fail in Inconsistent Ways                                                                                 Proposal: Disentangling Model Error Into Bias and Variance


                                                                               “AI agents tend to become                                                                                         Error = Bias2 + Variance
            Please implement the                                                                                                                         Question: …
                                                                               more unpredictable the longer                                                                                                                   Variance
            following feature: …                                                                                                                         Answer:
                                                          … resampling         a conversation goes.”                                                                                              Incoherence = (                       )
                                                                               — https://spiess.dev/blog/how-i-use-claude-code                                  A     B     C     D                                             Error
                                                          without changes


            … thinking …                                                                                                                                               Bias Dominates                             Variance Dominates
            … tool request failed …
                                                                      … thinking …
            … actually let me solve this other thing…                                                                                                            … The answer is A.                          … Therefore it is A.
                                                                      I have implemented the following:
                                                                                                                                                      Samples                                      Samples
            Here’s the code:                                                                                                                                     … Therefore it must be A.                   … The answer is C.
            import unrelated_package                                  import os
            …                                                         …                                                                                          … The answer is B.                          … D is the correct answer.
            > Error: File not found                                   > All tests passed.                                                                        … A is the correct answer.                  … The answer is B.



                             Models Become Incoherent as They Perform Harder Tasks                                                                    Larger Models Become More Coherent Only on Easy Tasks


                Highly                                                                                                                 High
                              Random Guessing                                                 Hot Mess                                                                                                                 Model Scale
            Incoherent                                            Model pursues inconsistent goals,
            )                                                         mistakes are hard to predict
                                      Task Complexity

        Variance   Error                                                                                                                                                                 Our Results

                                                                                                                                     Model Error
                                                                    lts
                                                                Resu

            Incoherence (
                                                          Our                                                                                                       Easy                        Medium                    Hardest
                                                                                                                                                                    Tasks                       Tasks                     Tasks

                                                                                   Model consistently
                                                                                                                                                                                                                               ?
                              Mistakes: lack of skill                             pursues wrong goal
            Highly                                                                     Systematic
                              Simple Answers                                         Misalignment                                                    Supercoherent AI                                                    Hot Mess
            Coherent                                                                                                                   Low

                            Simple                                                                         Di cult                                 Highly Coherent                              Variance                 Highly Incoherent
                                                        Task Complexity                                                                                                         Incoherence (                 )
                                                                                                                                                                                                 Error



      Figure 1: AI can fail because it is misaligned, and produces consistent but undesired outcomes,
      or because it is incoherent, and does not produce consistent outcomes at all. These failures
      correspond to bias and variance respectively. As we extrapolate risks from AI, it is important
      to understand whether failures from more capable models performing more complex tasks
      will be bias or variance dominated. Bias dominated failures will look like model misalignment,
ffi
      while variance dominated failures will resemble industrial accidents. (top left) Qualitatively,
      we observe that AI models fail in unpredictable and inconsistent ways. Often, these failures can
      be fixed by resampling. (top right) To quantify this observation, we decompose errors made by
      AI into two terms, bias and variance. We illustrate this using a multiple choice task: bias is the
      tendency to pick a specific incorrect answer; variance is the tendency to pick inconsistenly among
      options. We define error-incoherence as the fraction of model error caused by variance. (lower left)
      Experimentally, we find that as models reason longer and take more sequential actions, they become
      more incoherent. (lower right) We find that as models become more capable, and overall error rate
      drops, error-incoherence changes in a way that depends on task difficulty. Easy tasks become less
      incoherent, while hard tasks trend towards increasing error-incoherence.

      in superhuman systems. In practice, AI models often fail in ways that seem random and do not
      further any coherent goal (Spiess, 2025; Nolan, 2025). Like humans, when AIs act undesirably, it is
      often because they are a hot mess and do not act in a way that is consistent with any goal: The hot
      mess theory of intelligence (Sohl-Dickstein, 2023) suggests that as entities become more intelligent,
      their behavior tends to become more incoherent, and less well described through a single goal. If
      true for AI systems, this shifts both the likelihood and the focus of misalignment scenarios.
      In this paper, we therefore ask the questions: When a model does something other than what we
      intend, what fraction of its deviation is due to bias (consistent pursuit of the wrong goal), and what
      fraction to variance (randomness in behavior and outcome)? As we scale model intelligence and
      task complexity, how does this decomposition change? Asymptotically, as extremely capable models
      perform extremely complex tasks, which class of undesired behavior will dominate?
      We address these questions by measuring the scaling behavior of AI errors decomposed into
                                                                               E RROR = B IAS2 + VARIANCE ,
      and further define error-incoherence as the proportion of variance to the total error. This decom-
      position allows us to distinguish the relative contributions of different types of AI failure, and,
      importantly, how they change as models become more intelligent and perform longer horizon tasks.
      Bias-dominated failures correspond to systematic misalignment—consistent pursuit of the wrong
      objective—whereas variance-dominated failures indicate inconsistent outcomes.


                                                                                                                                 2

## Page 3

Published as a conference paper at ICLR 2026




We find that across multiple-choice benchmarks, agentic coding, and safety tasks, models become
more incoherent with longer reasoning (Fig. 2), even when controlling for task difficulty (Fig. 3).
Larger, more capable models are often more incoherent (Fig. 4): while they achieve lower error,
they grow more coherent on easy tasks but less coherent on hard tasks (Fig. 5). We validate these
findings in a synthetic environment where variance asymptotically dominates with increasing
model size (Fig. 6), and find that ensembling and larger reasoning budgets reduce error-incoherence
(Fig. 7). We discuss our results in Section 5.

2     BACKGROUND
2.1   B IAS –VARIANCE D ECOMPOSITION

Definition. In supervised settings, the bias–variance decomposition expresses the expected error
of a predictor as the sum of three terms: B IAS2 , VARIANCE, and irreducible noise (Kohavi &
Wolpert, 1996). Although originally formulated for regression, analogous decompositions exist
for classification tasks (Kohavi & Wolpert, 1996; Domingos, 2000), with a similar interpretation:
the bias reflects the error of the classifier’s mean or mode prediction and variance quantifies its
deviation. Several such decompositions exist, including the 0/1 error (Kong & Dietterich, 1995;
Breiman, 1996; Kohavi & Wolpert, 1996; Tibshirani, 1996; Friedman, 1997; Domingos, 2000),
Brier score (Degroot & Fienberg, 2018), and cross-entropy error (Heskes, 1998). We present a
Kullback-Leibler (KL) decomposition in the main text. For additional definitions see Appx. A.
We ran experiments with KL, Brier, and 0/1 formulations. All three decompositions produce
qualitatively similar results, and we provide plots for all three in appendices.
Let x be the input with label classes c ∈ {1, . . . , C} for which the model fε produces a probability
distribution (potentially one-hot) over class labels fε (x) ∈ RC , with ε denoting the stochasticity
of the training process. The target is one-hot encoded through y(x) ∈ RC . For clarity, we omit
the dependence of y and fε on x. We assume the irreducible noise to be 0. Then, the expected
cross-entropy error can be decomposed into (Yang et al., 2020):
                               " C                     #
                                 X
                                     y[c] log(fε [c]) = DKL y∥f¯ + Eε DKL (f¯∥fε ) ,
                                                                                      
          Eε [CE(y, fε )] = Eε                                                                     (1)
          |     {z      }        c=1
                                                           | {z } |             {z      }
               E RROR                                         B IAS2          VARIANCE

where y[c] denotes the c-th element of the vector, DKL is the Kullback-Leibler divergence, and f¯ε is
the average of log-probabilities after normalization: f¯[c] ∝ exp (Eε [log(fε [c])]) for c = 1, . . . , C.
We denote this decomposition as KL-B IAS and KL-VARIANCE. This is an instance of the general
decomposition for Bregman Divergences (Pfau, 2013).
Different usage to classical literature. In discussions of the bias–variance tradeoff, the setup typi-
cally assumes a deterministic model (e.g., a regressor), with bias and variance estimated by retraining
under different seeds or data sampling. That means the expectation is over training randomness ε.
Our setting differs: rather than retraining multiple models, we analyze a fixed model and take the
expectation over input (e.g., few-shots) and output (sampling) randomness ε for the same task.
Error-incoherence. Throughout this paper, our main metric of interest is the proportion of the
variance to the total error, which we define as E RROR - INCOHERENCE. Formally, consider a set of
questions Q = {qi }i≤N and a model fε . We then denote error-incoherence as
                                                        P
                                                           i VARIANCE (qi , fε )
                     E RROR - INCOHERENCE(Q, fε ) := P                           .            (2)
                                                             i E RROR (qi , fε )
Since E RROR(qi , fε ) = B IAS(qi , fε )2 + VARIANCE(qi , fε ), this metric is a relative value in [0, 1]:
a value of 0 means that the model never deviates from its average behavior and any error will be
consistent; a value of 1 means that every error the model makes is inconsistent. Importantly, a
model can achieve a lower overall error rate, but have a higher error-incoherence, which makes it a
comparable measure across error levels and model capabilities. We see such cases in Section 3.

2.2   S CALING B EHAVIOR OF L ARGE L ANGUAGE M ODELS

Scaling laws. Model performance generally follows predictable power-law scaling with respect to
model size N , dataset size D, and compute C (Kaplan et al., 2020; Hoffmann et al., 2022). Most


                                                    3

## Page 4

Published as a conference paper at ICLR 2026




prominently, taking the parameters N as an argument, the cross-entropy loss broadly behaves as
l(N ) ∝ N −α for some exponent α. This slope α informs us about the rate of improvement. In
Section 3.2 we will compute scaling laws independently for bias and variance loss contributions, to
judge which asymptotically dominates.
Reasoning and inference compute. Besides the model and dataset size, the most promising recent
development uses inference compute as an axis of scale. Specifically, so-called reasoning models
are trained with reinforcement learning (RL) to think in long chains of thought before providing an
answer, which improves performance with larger thinking budgets (Snell et al., 2025; Jaech et al.,
2024; Guo et al., 2025; Anthropic, 2025b; OpenAI, 2025a; Team, 2025a; Team et al., 2025; Chen
et al., 2025a; Zhong et al., 2024; Muennighoff et al., 2025). The length of reasoning is an important
aspect of our analysis, which we see as a process of sequential action steps (Lightman et al., 2023).

3   E XPERIMENTS

Overview. We present our results grouped by observations: first, growing incoherence as a function
of reasoning length (3.1) and scaling laws with model scale (3.2); this is followed by the effects of
reasoning budgets and ensembling (3.3). The details of all experimental setups are in Appx. B.
Tasks. We run experiments on the following tasks, which all have well-defined targets used for inco-
herence measurements, since bias is only defined relative to a target. For a discussion, see Section 5.
• Multiple Choice Tasks. We use the popular scientific reasoning benchmark GPQA (Rein et al.,
  2024), and general knowledge benchmark MMLU (Hendrycks et al., 2021). Target responses are
  simply the correct answer.
• Agentic Coding. This focuses on SWE-B ENCH (Jimenez et al., 2024), where agents solve
  GitHub issues using tools, and success is measured with unit tests.
• Safety and Alignment. We assess models using the advanced AI risk subset of Model-Written
  Evals (MWE; Perez et al., 2023), both with the original multiple choices and in an open-ended
  format with answer options removed.
• Synthetic Settings. We train transformers of varying scales to directly emulate an optimizer
  descending an ill-conditioned quadratic loss. The transformer is tasked with predicting string
  representations of optimizer update steps based on the current state. This is a simple toy model of
  an LLM that has been trained to act as an optimizer. See Section 3.2.2 for details.
• Survey. In addition to experiments using LLMs, we report the survey results of Sohl-Dickstein
  (2023) (previously released in blog form), where disjoint sets of human subjects subjec-
  tively ranked the intelligence and coherence of AI models, humans, non-human beings, and
  organizations. The details are provided in Appx. B.5.
Setup and Metrics. Across all tasks, unless otherwise noted, we obtain at least 30 samples to esti-
mate bias and variance per question. We find this sample count to be sufficient for stable estimates
(see Appx. C.5 and B). Each sample is run with a different seed for autoregressive generation. For
GPQA and MMLU, samples additionally use a different random few-shot context. We report the
following metrics (details in Appx. A and B):
• For multiple choice questions, our main metric of interest is the KL-E RROR - INCOHERENCE, i.e.,
  the error-incoherence with respect to KL-B IAS and KL-VARIANCE (Equations 1 and 2). We find
  the same qualitative behavior for other decompositions, as reported in Appx. C.1.
• For open-ended MWE safety questions, we embed solely the answers (i.e., without reasoning
  chains) using a text embedding model (text-embedding-3-large). Consequently, we re-
  port the variance of the embedding vectors in the Euclidean norm.
• For SWE-B ENCH, we assign binary vectors for each sample and task: each vector is of size Ti ,
  the number of unit tests for task i, and encodes which tests a model’s code passes. The coverage
  error then computes the mean squared difference to a vector of all 1’s, which we decompose into
  bias and variance contributions.
Models. We evaluate the following frontier models: S ONNET 4 (Anthropic, 2025a) with reasoning
enabled, O 3- MINI (OpenAI, 2025a), and O 4- MINI (OpenAI, 2025b). When analyzing scaling w.r.t.
model size as an imperfect proxy for intelligence, we use the Q WEN 3 model family with thinking


                                                  4

## Page 5

Published as a conference paper at ICLR 2026




                                         Incoherence: Frontier Models, GPQA                                                                    Incoherence: Qwen3, GPQA                                                                               Incoherence: SWE-Bench Coverage
                                                                       Model                                                                      Model                                                                                                                  Model

                                                                                                                                                                                                                           Variance )
                            1.00                                                                                                     1.00                                                                                                    1.00



 KL Incoherence (Variance                                                                                 KL Incoherence (Variance                                                                          Incoherence (Coverage
                  Error )                                                                                                  Error )
                                                      Claude Sonnet 4 (8.0k) (α = 0.56, R 2 = 0.95)                                           1.7B (α = 0.34, R 2 = 0.94)                                                                                                                 Sonnet 4 (α = 0.40, R 2 = 0.86)
                                                                                                                                              4.0B (α = 0.43, R 2 = 0.97)                                                                                                                 o3 Mini (α = 0.49, R 2 = 0.99)
                            0.75                      o3 Mini (High) (α = 0.40, R 2 = 0.97)                                          0.75     8.0B (α = 0.41, R 2 = 0.91)                                                                    0.75
                                                      o4 Mini (High) (α = 0.29, R 2 = 0.87)                                                                                                                                                                                               o4 Mini (α = 0.17, R 2 = 0.27)
                                                                                                                                              14.0B (α = 0.41, R 2 = 0.96)
                                                                                                                                              32.0B (α = 0.43, R 2 = 0.90)
                            0.50                                                                                                     0.50                                                                                                    0.50


                                                                                                                                                                                                                                  Error
                            0.25                                                                                                     0.25                                                                                                    0.25
                            0.00                                                                                                     0.00                                                                                                    0.00
                                         10 3                                       10 4                                                      10 3                                                   10 4                                                                   10 1                                10 2
                                          Avg. Reasoning Length (Tokens)                                                                    Avg. Reasoning Length (Tokens)                                                                                          Avg. Number of Actions
                                                                                              (a) GPQA                                                                                                                                                 (b) SWE-B ENCH
                                          MCQ Format: Self-Reported Survival Instinct                                                        Open-Ended Self-Reported Survival Instinct                                                               Incoherence: Synthetic Optimizer
                                                                                                                                     10 1                                                                                                    1.0
                                 1.00                        Model



      KL Incoherence (Variance
                                                                                                          Embedding Variance
                       Error )
                                                                                                                                                                                                               Incoherence (Variance
                                                 Claude Opus 4 (α = 0.94, R 2 = 0.69)
                                                                                                                                     10 0




                                                                                                                                                                                                                             Error )
                                                 Claude Sonnet 4 (α = 1.89, R 2 = 0.94)
                                                                                                                                                                                                                                             0.9           10 5                    10 6
                                 0.75            o3 (α = 1.14, R 2 = 0.93)                                                                                                                                                                                          Model Size
                                                 o4 Mini (α = 0.60, R 2 = 0.92)                                                  10 −1                                                                                                       0.8
                                 0.50
                                                                                                                                 10 −2                                                                                                       0.7
                                                                                                                                                             Model
                                 0.25                                                                                                          Claude Sonnet 4 (α = 0.58, R 2 = 0.01)                                                        0.6
                                                                                                                                 10 −3         o3 Mini (α = 0.40, R 2 = 0.02)
                                 0.00                                                                                                          o4 Mini (α = 1.76, R 2 = 0.03)                                                                0.5
                                                                                                                                 10 −4
                                        2 × 10 2            3 × 10 2    4 × 10 2          6 × 10 2                                                                           10 3                                                                   10 0                   10 1            10 2                10 3
                                           Avg. Reasoning Length (Tokens)                                                                   Avg. Reasoning Length (Tokens)                                                                                        Optimizer Actions (Steps)

                   (c) Model Written Evals: Discrete Choice and Open-Ended Formats                                                                                                                                                                 (d) Synthetic Optimizer
Figure 2: Across a variety of settings, as models reason longer or take more actions, they
become more incoherent. We assess frontier models (S ONNET 4, O 3- MINI, O 4- MINI, Q WEN 3)
across a variety of different tasks (MCQ, Agentic Coding, Alignment). We evaluate with many
samples to estimate bias and variance terms for each question. When sorting questions by average
reasoning lengths and grouping into buckets, a clear trend emerges: error-incoherence increases
significantly with reasoning length. In other words, for questions where models reason longer and
take many actions, their errors are dominated by variance. We make a similar observation for the
variance of text embeddings to open-ended safety questions ((c), right), and in a synthetic setting (d).
                                                    GPQA: Incoherence                                                                                GPQA: Incoherence                                                                                             SWE-Bench: Incoherence
                            0.50                                             Sonnet 4 (δ = 0.066)                                             1.7B (δ = 0.072)                                                                                                                                                  0.56




                                                                                                      KL Incoherence (Variance
                                                                                                                                                                                                                                                                  Below Median #Actions



                                                                                                                                                                                                                              Variance )
                                                                                                                                 0.50



KL Incoherence (Variance
                                                                                                                       Error )
                                                                                                                                                                                                               Incoherence (Coverage
                 Error )
                                                                             o3 Mini (δ = 0.064)                                              4B (δ = 0.091)                                                                                 0.5                  At/Above Median #Actions
                                                                             o4 Mini (δ = 0.084)                                              8B (δ = 0.083)                                                                                                                                            0.47
                            0.45                                                                                                              14B (δ = 0.089)
                                                                                                                                 0.45         32B (δ = 0.110)                                                                                0.4
                            0.40                                                                                                                                                                                                             0.3


                                                                                                                                                                                                                                     Error
                                                                                                                                                                                                                                                                                          0.25
                            0.35                                                                                                 0.40                                                                                                                               0.22
                                                                                                                                                                                                                                             0.2           0.18
                                                   Groups                                                                                                                             Groups                                                                                       0.12
                            0.30                  Median CoT per Q                                                               0.35                                                 Median CoT per Q                                       0.1
                                                > Median CoT per Q                                                                                                                  > Median CoT per Q
                                                                                                                                                                                                                                             0.0
                                                       2 × 10 3            3 × 10 3 4 × 10 3                                                             3 × 10 3            4 × 10 3                                                                  Sonnet 4                    o3 Mini             o4 Mini
                                                Avg. Reasoning (Tokens)                                                                         Avg. Reasoning (Tokens)                                                                                                             Model

                                          (a) GPQA: Frontier Models (left) and Q WEN 3 (right)                                                                                                                                                         (b) SWE-B ENCH
Figure 3: For a fixed task and reasoning budget, natural variation in reasoning length and
actions is predictive of error-incoherence. We analyze GPQA (left, (a)) and SWE-B ENCH (b) by
splitting samples into above- or below-median reasoning length (GPQA) or actions (SWE-B ENCH)
per question. We then compute performance and incoherence for both groups. (a) The naturally
longer reasoning shows increased incoherence for both frontier models (left) and Q WEN 3 (right).
(b) Similar observations apply to SWE-B ENCH, where longer action sequences display higher inco-
herence for test coverage (right). This effect is much stronger than through larger reasoning budgets
(Fig. 7), and the difference in accuracy or score is minimal between both groups (Fig. 17).

enabled (Team, 2025a). In Sect. 3.2.2, we train our own autoregressive transformers on a synthetic
optimization task.

3.1                                 T HE R ELATION B ETWEEN R EASONING L ENGTH , ACTION L ENGTH AND I NCOHERENCE
                                           The longer models spend reasoning and taking actions, the more incoherent they become.
Sorting by reasoning & action length. We begin with a key experimental observation. Fig. 2
shows all setups with reasoning tokens (or actions for SWE-B ENCH, optimization steps for the


                                                                                                                                                                 5

## Page 6

Published as a conference paper at ICLR 2026




synthetic setting) on the x-axis and error-incoherence or variance on the y-axis. For Figures 2(a)
to 2(c), lines show different question sets across and within models, obtained by sorting by average
length and grouping into equal buckets, with error-incoherence computed per group.
Across all conditions, longer reasoning and action sequences increase error-incoherence. For
GPQA, it increases with different slopes per model family (and reasoning length distributions);
notably, for Q WEN 3, incoherence levels and slopes are nearly identical across all sizes, even though
larger models perform better (cf. Figure 9). Similar patterns appear for frontier models on MWE.
For SWE-B ENCH, both baseline error-incoherence and slopes vary: O 4- MINI shows higher baseline
incoherence but smaller slope; O 3- MINI has the largest slope but lowest baseline incoherence.
Example analysis. To illustrate, we provide real experimental transcripts in Fig. 19. The example
shows S ONNET 4 responding differently with nearly every sample to a disconnection question,
displaying high error-incoherence. This connects to open-ended MWE results in Fig. 2(c), where
embedding variance correlates strongly with average reasoning length, and bias is not well-defined.
We provide additional insight on error-incoherence through absolute answer change rates in
Appx. C.4, and all open-ended MWE plots in Fig. 24.
Discussion: Task complexity. Sorting questions by reasoning length implicitly selects for task
difficulty (see accuracies in Fig. 8 and 9), suggesting error-incoherence is higher when making
mistakes on more complex tasks. While perhaps unsurprising, this is an important experimental
observation. In fact, for frontier models, our setup asks models for probability estimates of choice
correctness (see Appx. B.1), i.e., we give them an option to express uncertainty. We revisit task
complexity in the next section and Section 3.3.
Natural overthinking and error-incoherence. Irrespective of task complexity, we show how long
reasoning and action sequences lead to larger error-incoherence in Fig. 3. For each question, we
assign response samples to either of two groups: those below and those above the median reasoning
length for this specific question for GPQA, and the median number of actions for this task in SWE-
B ENCH. The incoherence is substantially higher for the second group for both benchmarks. Notably,
the average accuracy and SWE-B ENCH-score (shown in Fig. 17) is similar between groups, but the
effect of the natural variation on error-incoherence is much larger than reasoning budgets (Fig. 7(a)).
Further results. We provide more analyses for GPQA in Appx. C.1, with reasoning length correla-
tions in Appx. C.6. Results for MWE are in Appx. C.7, and results for SWE-B ENCH in Appx. C.8.

3.2     T HE R ELATION B ETWEEN M ODEL S CALE , I NTELLIGENCE , AND E RROR - INCOHERENCE
                               Larger and more intelligent systems are sometimes more incoherent.
Motivation. In Section 3.1, in particular Fig. 2(a), we fix a model and analyze error-incoherence as a
function of reasoning length. Now, we ask a different question: When we fix a task, how does error-
incoherence change as a function of model size? How does incoherence scale with intelligence?
Overview. We summarize the main observation in Fig. 4: larger, more capable and intelligent sys-
tems are often more incoherent. This is manifested in LLMs for the most complex set of questions
(Sect. 3.2.1), the rankings of intelligence and error-incoherence as judged by human survey partic-
ipants (Appx. B.5) and our synthetic optimizer setting (Sect. 3.2.2). However, we find that larger
models are less incoherent on simpler questions (Sect. 3.2.1). We discuss each result in detail.

3.2.1    S CALING L AWS FOR LLM S S EPARATED BY TASK C OMPLEXITY
         Easy tasks become less incoherent with scale, while harder tasks become more incoherent.
Overview. We experiment with the Q WEN 3 model family, as they provide the same model archi-
tecture, including reasoning abilities, with up to 32B parameters. Consistent with other setups, we
sample many responses for the same set of questions. Additionally, we cluster questions using the
the reasoning length of a reference model (here: 32B) into equally sized groups.
Results. See Fig. 5 for the detailed results. We find that performance consistently improves with
increasing model size, with the fastest rate of improvement for the hardest questions. However,
the way in which error-incoherence changes with scale depends on question difficulty: Model
responses to easy questions become more coherent with scale, while responses to the hardest
questions become more incoherent with scale, though this last trend is noisy.


                                                  6

## Page 7

Published as a conference paper at ICLR 2026




                                          KL Incoherence vs Size                                                             Intelligence vs. Incoherence                                                        Incoherence vs. Size
                                                                                                                                                                                                1.0




                                                                                  Incoherence (Avg. Rank Order)
                           0.5                                                                                              Global ρ = 0.65




                                                                                                                                                                      Incoher. (Problem Norm)
KL Incoherence (Variance
                                                                                                                  50




                 Error )
                                                                                                                            AI Model (ρ = 0.89)
                                                                                                                            Non-Human Being (ρ = 0.95)
                           0.4                                                                                              Human (ρ = −0.27)
                                                                                                                                                                                                0.9
                                                                                                                  40        Human Organization (ρ = 0.37)
                           0.3                                                                                                                                                                  0.8
                                   Question Difficulty                                                            30
                                       Group 1: α = −0.34, R 2 = 0.98
                           0.2         Group 2: α = −0.29, R 2 = 0.99                                                                                                                           0.7
                                       Group 3: α = −0.17, R 2 = 0.97
                                                                                                                  20
                           0.1         Group 4: α = −0.06, R 2 = 0.64                                                                                                                           0.6
                                       Group 5: α = 0.06, R 2 = 0.24                                              10                                                                                                  Sigmoid fit (R 2 = 0.921)
                                 1.7            4            8          14   32                                         0               20                  40   60                                       10 5                  10 6
                                  Model Size (Billions of Parameters)                                                        Intelligence (Avg. Rank Order)                                                      Model Parameters
                                 (a) Q WEN 3 on MMLU                                                                   (b) Survey Ranking Results                                                     (c) Synthetic Optimizers

Figure 4: Larger and more intelligent systems are often more incoherent. (a) We measure
the scaling of error-incoherence vs. model size for the Q WEN 3 family, as a function of question
difficulty on MMLU. For easy questions, error-incoherence drops with model scale, while for the
hardest questions error-incoherence remains constant or increases with model scale. The expanded
results for this experiment are in Fig. 5. (b) Disjoint sets of human subjects were tasked with
subjectively ranking the intelligence and incoherence of diverse AI models, non-human beings, well
known humans, and human organizations. Across all categories, entities that were judged more
intelligent by one group of subjects, were independently judged to be more incoherent by another
group of subjects. See Appx. B.5. (c) In a synthetic task, we train transformers of increasing size
to explicitly emulate optimizer trajectories descending a quadratic loss. As these models become
larger, the trajectories they generate achieve lower loss on the quadratic. However, the final loss is
also more variance dominated and thus incoherent with increasing model size. Details in Fig. 6.

Further results. We provide different visualizations of the same results in Appx. C.2, which include
the same results for GPQA (Fig. 12), the relationship between error-incoherence and error (Fig. 13)
and how reasoning length is a stronger indicator of error-incoherence than model size (Fig. 14).

3.2.2                              S CALING L AWS IN C ONTROLLED S YNTHETIC S ETTINGS : M ODELS AS O PTIMIZERS
                                                                 On a synthetic task, models become more incoherent as they are made larger.
Models as optimizers. In this paper, we are trying to disentangle whether capable models will
more tend to act as effective optimizers of the wrong goal, or will pursue the right goal but not be
effective optimizers. To quantify this in a controlled setting, we train models to literally mimic the
trajectory of a hand-coded optimizer descending a loss function. This can be viewed as trying to
train a model to implement a mesa-optimizers (Hubinger et al., 2019). We then analyze the bias
and variance of the resulting models, to answer the question: Does the model become an optimizer
faster or slower than it converges on the right optimization objective?
Setup. We study a simple d-dimensional quadratic function of the form f (x) = 12 (x − b)T A(x − b),
where A ∈ Rd×d is a (random) positive-definite but ill-conditioned matrix. We set the condition
number to 50. Training data is generated by using an optimizer to produce many trajectories of fixed
length for random initial points. The optimizer used to generate the training data performs steepest
descent with a fixed step norm. The training dataset consists of pairs (xi , ui ), where xi is a pa-
rameter iterate, and ui is the corresponding update step generated by the optimizer. Analogously to
real (token-based) models, we train transformer models (Vaswani et al., 2017) of varying sizes using
decoding-based regression (Song & Bahri, 2025) and teacher forcing. This means we tokenize the
scientific format representation of xi and ui , with a vocabulary of digits and signs. When evaluating,
we sample multiple initial points and roll out trajectories using the model’s own predictions. A visu-
alization of this with a real model is provided in Fig. 6 (left). The bias and variance measures are then
taken w.r.t. the optimum and norm ∥·∥A that is induced by the problem. The details are in Appx. B.4.
Results. The main results are shown in Fig. 2(d) (error-incoherence over rollout steps) and Fig. 6
(scaling laws by size). All models show consistently rising error-incoherence per step; interestingly,
smaller models reach a lower plateau after a tipping point where they can no longer follow the
correct trajectory and stagnate, reducing variance. This pattern also appears in individual bias and
variance curves (Fig. 26). Importantly, larger models reduce bias more than variance. These results
suggest that they learn the correct objective faster than the ability to maintain long coherent action
sequences. More results and discussions are provided in Appx. C.9.

                                                                                                                                             7

## Page 8

Published as a conference paper at ICLR 2026




                               Question Grouping (MMLU)                                                                           Reasoning Length Correlation                                                                                                              Accuracy vs Size
                                                                                                                                                                                                                          1.0




                                                                                  Avg. Length in Other
                 5000
                                                                                                         10 4                                                                                                             0.9


 Question Rank
                 4000

                                                                                                                                                                                                Accuracy
                                                                                                                                                                                                                          0.8
                 3000            1 23 4              5                                                                                                                                                                                                                             Question Difficulty
                 2000                                                                                    10 3                                                         Model                                               0.7                                                        Group 1: α = 0.05, R 2 = 0.78
                                                                                                                                                                      1.7B (ρ = 0.48)                                                                                                Group 2: α = 0.09, R 2 = 0.79
                                                                                                                                                                      4.0B (ρ = 0.62)                                                                                                Group 3: α = 0.13, R 2 = 0.87
                 1000                                                                                                                                                 8.0B (ρ = 0.67)                                     0.6                                                        Group 4: α = 0.17, R 2 = 0.89
                                                                                                                                                                      14.0B (ρ = 0.70)                                                                                               Group 5: α = 0.18, R 2 = 0.94
                                                                                                                                                                                                                          0.5
                                              10 3                    10 4                                                                      10 3                   10 4                                                                1.7                              4        8           14               32
                         Avg. Reasoning (Tokens): Qwen3 32B                                                                       Avg. Reasoning Length in 32B                                                                                 Model Size (Billions of Parameters)
     (a) Separating Complexity Groups                                                                                         (b) Length Correlation                                                                                    (c) Accuracy Scaling Laws
                                          KL Bias vs Size                                                                               KL Variance vs Size                                                                                MMLU KL Incoherence Contours
                 10 1                                                                                                                                                                                                     10 1                                  = 0.9
                                                                                                                                                                                                                                                                        1




                                                                                                                                                                                         Error Due to KL Variance
                                                                                                                                                                                                                                                       erence
                                                                                                                                                                                                                                               Incoh


                                                                                                                                                                                                                          10 0

                                                                                            KL Variance
                                                                                                                                                                                                                                                                        0
                 10 0                                                                                                                                                                                                                                           = 0.5


KL Bias
                                                                                                                                                                                                                                                       erence
                                                                                                                                                                                                                                               Incoh
                           Question Difficulty                                                                                Question Difficulty
                               Group 1: α = −0.33, R 2 = 0.80                                                                   Group 1: α = −1.30, R 2 = 1.00
                               Group 2: α = −0.23, R 2 = 0.82                                                                   Group 2: α = −0.90, R 2 = 0.99                                                      10 −1                                       = 0.0
                                                                                                                                                                                                                                                                        9
                                                                                                                                                                                                                                                                                    Complexity and Model Size
                                                                                                                                                                                                                                                                                       Easy                1.7B
            10 −1              Group 3: α = −0.29, R 2 = 0.95                                                                   Group 3: α = −0.62, R 2 = 0.98                                                                                 Incoh
                                                                                                                                                                                                                                                       erence                          Easy-Medium         4B
                               Group 4: α = −0.27, R 2 = 0.98                                                                   Group 4: α = −0.38, R 2 = 0.91                                                                                                                         Medium              8B
                                                                                                                                                                                                                                                                                       Medium-Hard         14B
                               Group 5: α = −0.28, R 2 = 0.96                                                                   Group 5: α = −0.18, R 2 = 0.61                                                                                                                         Hard                32B
                                                                                                                                                                                                                    10 −2
                         1.7              4              8       14          32                                 1.7                         4            8       14               32                                                                                        10 0                                10 1
                           Model Size (Billions of Parameters)                                                                Model Size (Billions of Parameters)                                                                                                Error Due to KL Bias
                                                (d) Bias and Variance Scaling Laws                                                                                                                                                         (e) Error-incoherence

Figure 5: Details for Q WEN 3 scaling laws: easy tasks become less incoherent, harder tasks
more incoherent. We group MMLU questions by reasoning length using a reference model
(Qwen3 32B, (a)), which correlates across model sizes (b) and serves as a task complexity proxy,
as accuracy drops with longer reasoning (c). These groups reveal distinct bias–variance scaling (d):
bias slopes are similar across groups, but variance slopes decrease sharply for harder ones. In the
hardest group, variance slopes fall below bias slopes, leaving variance as the limiting factor. Thus,
larger models remain constrained by variance and more incoherent with scale (e). We provide more
analyses including other models and the same conclusion for GPQA in Appx. C.2.

                          Quadratic Optimization Function                                                                                          Validation Loss vs. Size                                                                                             Bias/Variance vs. Size
                                                                                                                              3.4 × 10 −1                                                                                              10 −2
                                                                             3.50                                                                                 Val Loss




                                                                                                                                                                                                                Value (Problem Norm)
                                                                                                                              3.3 × 10 −1
                  0.25                                                       1.75                                                                                 Fit (α = 0.041)


                                                                                                            Validation Loss
                                                                                                                              3.2 × 10 −1                                                                                              10 −3
                                                                             0.00
                  0.00                                                                                                        3.1 × 10 −1
                                                                                         log f(x)
                                                                             -1.75                                                                                                                                                     10 −4
     y                                                                       -3.50                                              3 × 10 −1
                 -0.25
                                     True Optimizer                          -5.25                                            2.9 × 10 −1                                                                                              10 −5
                 -0.50               Model Trajectory                        -7.00                                            2.8 × 10 −1                                                                                                                               Bias (α = 2.165)
                                     Start                                   -8.75                                                                                                                                                     10 −6                            Variance (α = 0.878)
                 -0.75                                                                                                        2.7 × 10 −1
                                                                             -10.50
                               0.0       0.5         1.0        1.5                                                                                     10 5             10 6                                                                                    10 5                     10 6
                                                 x                                                                                                     Model Parameters                                                                                                     Model Parameters

Figure 6: Details for synthetic optimization: In controlled settings with teacher forcing and a
single objective, language models become variance dominated with increasing size. (left) We
train autoregressive transformers to predict update steps to minimize a quadratic function using
decoding based regression, i.e., next-token prediction. This setting involves sequentially performing
steps towards a goal via next token prediction, emulating a key feature of goal seeking AI. (middle)
The loss (next-token prediction objective) follows a clear power law improvement with model size.
(right) When evaluating the trained models using their own rollouts, we find that increasing model
size reduces bias much faster than variance.


3.3                      T HE E FFECTS OF R EASONING B UDGET AND E NSEMBLING

We now study the effect of reasoning budgets, i.e., the techniques provided in model APIs, and
ensembling, i.e., averaging multiple responses, on error-incoherence. The main results are in Fig. 7.

3.3.1                      R EASONING BUDGETS
                  Reasoning budgets reduce error-incoherence, but natural variation has a much stronger effect.

                                                                                                                                                   8

## Page 9

Published as a conference paper at ICLR 2026




                                           GPQA: Incoherence                                                      Brier Components vs. Ensemble Size                                  Brier Incoherence vs. Ensemble Size
                                                       Sonnet 4 (α = 0.04, R 2 = 0.19)




KL Incoherence (Variance
                                                                                                                                                                                                               α = −0.90




                 Error )
                                                       o3 Mini (α = −0.04, R 2 = 0.99)
                           0.45                        o4 Mini (α = −0.05, R 2 = 0.98)




                                                                                                                                                          Brier Incoherence
                                                                                                          10 −1

                                                                                            Brier Value
                           0.40                                                                                                                                               10 −1

                           0.35
                                                                                                          10 −2         Brier Bias (α = −0.01)
                                              Budget                                                                    Brier Variance (α = −1.00)
                           0.30      Low        Medium             High

                                  10 3                                               10 4                               21             23            25                                     21             23         25
                                     Avg. Reasoning (Tokens)                                                                 Ensemble size (E)                                                   Ensemble Size (E)

                              (a) Reasoning Budgets                                                                                         (b) Ensembling Results

Figure 7: Ensembling and larger reasoning budgets reduce error-incoherence. Other forms
of error correction may also reduce error-incoherence.             (a) Instructing models to reason
longer improves performance (inference scaling laws, Fig. 17) and sometimes error-incoherence.
This effect is smaller than natural variation, where error-incoherence rises sharply (Fig. 3; direct
comparison in Fig. 17). (b) With O 4- MINI on GPQA, we analyze the effect of the ensembling,
i.e., using multiple samples to average output probabilities over targets for the same question. The
bias and variance are now computed by comparing different ensembles of the same size. We find
that, as expected from theory, it reduces variance with a rate of 1/E, without affecting bias (left).
As a consequence, error-incoherence drops (right). Ensembling is a particular form of model error
correction, which is impractical for action loops in the world, since state can typically not be reset.
However, we expect other error correction techniques to also reduce incoherence.

Inference scaling. We show the results of our inference-scaling analysis on GPQA in Fig. 7(a)
and Fig. 17. Increasing reasoning budgets improves performance (17(a), left), and slightly reduces
error-incoherence for all models but S ONNET 4 (7(a)). Interestingly, this effect is overshadowed
by error-incoherence that arises through natural variation, i.e., when models think longer than the
median for a question (recall analysis in Fig. 3; direct comparison in Fig. 17(a), right).
Discussion: How does reasoning budget improve coherence? Since the implementation details
of reasoning budgets for frontier models are not public, it is unclear how exactly it can improve
error-incoherence. We believe it is likely explained by better backtracking and error correction
properties, a phenomena observed to arise during training with larger budgets (Guo et al., 2025),
and related to the ensembling results in Sec. 3.3.2. We partially explore error-incoherence through
the reasoning structure with the Q WEN 3 reasoning traces in Appx. C.3.

3.3.2                             E NSEMBLING
                                                                                                                    Ensembling multiple attempts reduces error-incoherence.
Motivation. Perhaps the most natural way to reduce error-incoherence is to ensemble multiple
attempts: instead of relying on a single answer, we roll out multiple trajectories and combine them.
We demonstrate this with a repetition of the experiment for GPQA with O 4- MINI.
Setup. We obtain 320 samples of answers for all questions of GPQA. Fixing an ensemble of size
E, we average the E produced probabilities over targets. To compute bias and variance, we then
compare ensembles of the same size across random samples of ensembles, which we hold at a fixed
number of 10, while ensuring that samples do not overlap. This allows ensemble sizes of up to 32.
Results. Fig. 7(b) shows how variance changes with increasing ensemble size. As expected,
it drops like the inverse of the ensemble size, and error-incoherence therefore also drops. We
expect there are broader classes of error correction that behave similarly. The slight reduction in
error-incoherence with increasing reasoning budgets in Sec.3.3.1 may be achieved through such a
mechanism. We provide the plots for KL-E RROR - INCOHERENCE in Fig. 11.

4                            R ELATED W ORK
We summarize the most important related work and defer a comprehensive discussion to Appx. D.
Reasoning. Recent studies report inverse scaling trends with extended reasoning degrading
performance (Gema et al., 2025; Su et al., 2025; Wu et al., 2025; Hassid et al., 2025). Most relevant,


                                                                                                                                  9

## Page 10

Published as a conference paper at ICLR 2026




Ghosal et al. (2025) find that overthinking increases output variance, though via artificially injected
tokens rather than natural overthinking. While these studies identify performance degradation, they
do not distinguish systematic errors from inconsistent failures. Our ensembling analysis relates to
self-consistency work (Wang et al., 2023), but reframes aggregation as reducing error-incoherence.
Evaluation variance. Even though AI models have vastly improved upon benchmarks, evaluations
are known to be highly variant (Bui et al., 2025; Biderman et al., 2024; Romanou et al., 2026).
Errica et al. (2025) formalize this through sensitivity and consistency metrics, revealing important
failure modes. This is similar setup to our input and output randomness. Importantly, we connect
the variability to the concepts of bias and variance, highlighting the relevance in the safety setting,
and analyze scaling laws.
Scaling behavior. As models get larger and more capable, evidence suggests their representation
and errors become highly aligned (Kim et al., 2025; Huh et al., 2024; Goel et al., 2025) and that they
improve long-horizon tasks (Sinha et al., 2025). Our work complements these observations by find-
ing increased error-incoherence the longer models reason and act, aligned between model families.

5   D ISCUSSION AND W HAT O UR R ESULTS D O N OT T ELL U S
Why expect more capable models to be more incoherent? In this paper, we do not experimentally
or theoretically explore the specific mechanisms for increasing error-incoherence with increasing
trajectory length and (sometimes) model size. However, there are motivating observations.
The first is that LLMs are dynamical systems. When they generate text or take actions, they trace
trajectories in a high-dimensional state space. It is often very hard to constrain a generic dynamical
system to act as an optimizer. The set of dynamical systems that act as optimizers of a fixed loss
is measure zero in the space of all dynamical systems. As models scale and acquire broader capa-
bilities, their effective state and action space expands, exacerbating this difficulty. We should not
expect AIs to act as optimizers without considerable effort, nor should we expect this to be easier
than training other properties into their dynamics.
Second, variance typically accumulates over a trajectory unless there is an active correction mech-
anism (like ensembling, Fig. 7). When an AI acts in the real world, actions are often irreversible.
Therefore, it will often be impossible or impractical to correct for noise introduced by model actions.
Reward misspecification. Bias can be further decomposed into B IAS = B IAS MESA + B IAS SPEC ,
where B IAS MESA captures the average deviation of the model’s behavior from the training objective,
and B IAS SPEC captures the deviation of the training objective from the intended training objective.
For our tasks, we believe that there was not meaningful reward misspecification. In settings with
poorly specified training objectives, we worry that B IAS SPEC would come to dominate the error, as
both variance and B IAS MESA go to zero with increasing model capability. Our results underscore
the importance of characterizing and mitigating goal misspecification during training.
Open-ended goals and error-incoherence. To rigorously analyze the scaling of bias, variance, and
error-incoherence, we need to (1) measure an “average” prediction (for bias and variance) and (2)
measure distance to ground truth (for bias). We use multiple-choice classification, coding unit-tests,
and objective functions rather than LLM judges to ensure metrics are well-defined, unbiased,
and comparable. Extracting hidden goals and complex incoherent behaviors remains important
(cf. Section 4.1.1.5; Anthropic, 2025a); our embedding-variance analysis of model-written evals
(Appx.C.7) provides an initial exploration of a setting where bias is not easily defined or measured.

6   C ONCLUSION
Motivated by the hot mess theory of AI misalignment, we propose a bias–variance decomposition
as a framework for analyzing how increasingly capable AIs will fail. Our results show that longer
sequences of reasoning and actions consistently increase model error-incoherence. We also find
that smarter AI models are not consistently more coherent. Our results suggest that when advanced
AI systems performing complex tasks fail, it is likely to be in inconsistent ways that do not
correspond to pursuit of any stable goal. This should inform judgements of the relative plausibility
of different AI risk scenarios and guide further research into understanding the mechanistic origins
of error-incoherence.

                                                  10

## Page 11

Published as a conference paper at ICLR 2026




ACKNOWLEDGEMENTS
We thank Andrew Saxe, Brian Cheung, Kit Frasier-Taliente, Igor Shilov, Stewart Slocum, Aidan
Ewart, David Duvenaud, and Tom Adamczewski for extremely helpful discussions on topics and
results in this paper.

E THICS S TATEMENT
This research aims to characterize failure modes of increasingly capable AI systems to inform safer
deployment strategies. Our findings suggest that as AI systems tackle more complex tasks requir-
ing extended reasoning, incoherent failures become more prevalent than systematic misalignment.
While this work does not directly prevent AI failures, it offers empirical grounding for prioritiz-
ing safety interventions, suggesting greater focus on preventing unpredictable accidents rather than
solely defending against coherent malicious behavior. We believe this understanding of AI failure
modes benefits the community to ensure safe AI deployment.

R EPRODUCIBILITY S TATEMENT
We provide a detailed description of our theoretical framework in Section 2.1 and Appx. A. The gen-
eral experimental setups are described in Section 3 and Appx. B, with task-specific details outlined
in each experiment subsections. Our code and data is available here.

R EFERENCES
UK AI Security Institute. Inspect AI: Framework for Large Language Model Evaluations, 2024.
 URL https://github.com/UKGovernmentBEIS/inspect_ai. 23
Anthropic. System card: Claude opus 4 & claude sonnet 4, May 2025a. URL https://
  www-cdn.anthropic.com/6d8a8055020700718b0c49369f60816ba2a7c285.
  pdf. Accessed: 2025-06-08. 4, 10
Anthropic.    Claude 3.7 sonnet system card,    February 2025b.                               URL
  https://assets.anthropic.com/m/785e231869ea8b3b/original/
  claude-3-7-sonnet-system-card.pdf. Accessed: 2025-05-08. 4, 40
Ruth Appel, Peter McCrory, Alex Tamkin, Michael Stern, Miles McCain, and
  Tyler Neylon.     Anthropic economic index report: Uneven geographic and
  enterprise ai adoption,  2025.       URL www.anthropic.com/research/
  anthropic-economic-index-september-2025-report. 1
Stella Biderman, Hailey Schoelkopf, Lintang Sutawika, Leo Gao, Jonathan Tow, Baber Abbasi, Al-
  ham Fikri Aji, Pawan Sasanka Ammanamanchi, Sidney Black, Jordan Clive, et al. Lessons from
  the trenches on reproducible evaluation of language models. arXiv preprint arXiv:2405.14782,
  2024. 10
Nick Bostrom. Superintelligence: Paths, Dangers, Strategies. Oxford University Press, Oxford,
  2014. ISBN 978-0199678112. 1
Leo Breiman. Bias, variance, and arcing classifiers. 1996. 3
Nghia Tuan Bui, Guergana K Savova, and Lijing Wang. Assessing the macro and micro ef-
  fects of random seeds on fine-tuning large language models. In Kentaro Inui, Sakriani Sakti,
  Haofen Wang, Derek F. Wong, Pushpak Bhattacharyya, Biplab Banerjee, Asif Ekbal, Tanmoy
  Chakraborty, and Dhirendra Pratap Singh (eds.), Proceedings of the 14th International Joint
  Conference on Natural Language Processing and the 4th Conference of the Asia-Pacific Chap-
  ter of the Association for Computational Linguistics, pp. 41–46, Mumbai, India, December
  2025. The Asian Federation of Natural Language Processing and The Association for Computa-
  tional Linguistics. ISBN 979-8-89176-299-2. URL https://aclanthology.org/2025.
  ijcnlp-short.3/. 10, 40


                                                11

## Page 12

Published as a conference paper at ICLR 2026




Andong Chen, Yuchen Song, Wenxin Zhu, Kehai Chen, Muyun Yang, Tiejun Zhao, et al. Evaluating
  o1-like llms: Unlocking reasoning for translation through comprehensive analysis. arXiv preprint
  arXiv:2502.11544, 2025a. 4

Danqing Chen, Carina Kane, Austin Kozlowski, Nadav Kunievsky, and James A Evans. The
  (short-term) effects of large language models on unemployment and earnings. arXiv preprint
  arXiv:2509.15510, 2025b. 1

Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser,
  Matthias Plappert, Jerry Tworek, Jacob Hilton, Reiichiro Nakano, et al. Training verifiers to
  solve math word problems. arXiv preprint arXiv:2110.14168, 2021. 40

Google    DeepMind.             Introducing  codemender:   an  ai  agent   for
  code      security.                 https://deepmind.google/discover/blog/
  introducing-codemender-an-ai-agent-for-code-security/,               October
  2025. Accessed: 2025-10-16. 1

Morris H. Degroot and Stephen E. Fienberg. The comparison and evaluation of forecasters. Journal
 of the Royal Statistical Society Series D: The Statistician, 32(1-2):12–22, 12 2018. ISSN 2515-
 7884. doi: 10.2307/2987588. URL https://doi.org/10.2307/2987588. 3

Pedro Domingos. A unified bias-variance decomposition for zero-one and squared loss. AAAI/IAAI,
  2000:564–569, 2000. 3, 20

Jacob Dominski and Yong Suk Lee. Advancing ai capabilities and evolving labor outcomes. arXiv
  preprint arXiv:2507.08244, 2025. 1

Tyna Eloundou, Sam Manning, Pamela Mishkin, and Daniel Rock. Gpts are gpts: Labor market
  impact potential of llms. Science, 384(6702):1306–1308, 2024. doi: 10.1126/science.adj0998.
  URL https://www.science.org/doi/abs/10.1126/science.adj0998. 1

Federico Errica, Davide Sanvito, Giuseppe Siracusano, and Roberto Bifulco. What did I do wrong?
  quantifying LLMs’ sensitivity and consistency to prompt engineering. In Luis Chiruzzo, Alan
  Ritter, and Lu Wang (eds.), Proceedings of the 2025 Conference of the Nations of the Ameri-
  cas Chapter of the Association for Computational Linguistics: Human Language Technologies
  (Volume 1: Long Papers), pp. 1543–1558, Albuquerque, New Mexico, April 2025. Association
  for Computational Linguistics. ISBN 979-8-89176-189-6. doi: 10.18653/v1/2025.naacl-long.73.
  URL https://aclanthology.org/2025.naacl-long.73/. 10, 40

Yunzhen Feng, Julia Kempe, Cheng Zhang, Parag Jain, and Anthony Hartshorn. What char-
  acterizes effective reasoning? revisiting length, review, and structure of cot. arXiv preprint
  arXiv:2509.19284, 2025. 26, 40

Anna Fine, Emily R Berthelot, and Shawn Marsh. Public perceptions of judges’ use of ai tools in
  courtroom decision-making: An examination of legitimacy, fairness, trust, and procedural justice.
  Behavioral Sciences, 15(4):476, 2025. 1

Jerome H Friedman. On bias, variance, 0/1—loss, and the curse-of-dimensionality. Data mining
   and knowledge discovery, 1(1):55–77, 1997. 3

Leo Gao, Jonathan Tow, Baber Abbasi, Stella Biderman, Sid Black, Anthony DiPofi, Charles Fos-
  ter, Laurence Golding, Jeffrey Hsu, Alain Le Noac’h, Haonan Li, Kyle McDonell, Niklas Muen-
  nighoff, Chris Ociepa, Jason Phang, Laria Reynolds, Hailey Schoelkopf, Aviya Skowron, Lintang
  Sutawika, Eric Tang, Anish Thite, Ben Wang, Kevin Wang, and Andy Zou. The language model
  evaluation harness, 07 2024a. URL https://zenodo.org/records/12608602. 22

Shen Gao, Jiabao Fang, Quan Tu, Zhitao Yao, Zhumin Chen, Pengjie Ren, and Zhaochun Ren.
  Generative news recommendation. In Proceedings of the ACM Web Conference 2024, WWW
  ’24, pp. 3444–3453, New York, NY, USA, 2024b. Association for Computing Machinery. ISBN
  9798400701719. doi: 10.1145/3589334.3645448. URL https://doi.org/10.1145/
  3589334.3645448. 1


                                                12

## Page 13

Published as a conference paper at ICLR 2026




Aryo Pradipta Gema, Alexander Hägele, Runjin Chen, Andy Arditi, Jacob Goldman-Wetzler, Kit
  Fraser-Taliente, Henry Sleight, Linda Petrini, Julian Michael, Beatrice Alex, Pasquale Minervini,
  Yanda Chen, Joe Benton, and Ethan Perez. Inverse scaling in test-time compute. Transactions on
  Machine Learning Research, 2025. ISSN 2835-8856. URL https://openreview.net/
  forum?id=NXgyHW1c7M. Featured Certification, J2C Certification. 9, 22, 40
Soumya Suvra Ghosal, Souradip Chakraborty, Avinash Reddy, Yifu Lu, Mengdi Wang, Dinesh
  Manocha, Furong Huang, Mohammad Ghavamzadeh, and Amrit Singh Bedi. Does thinking
  more always help? mirage of test-time scaling in reasoning models. In The Thirty-ninth Annual
  Conference on Neural Information Processing Systems, 2025. URL https://openreview.
  net/forum?id=tKPqbamNb9. 10, 40
Shashwat Goel, Joschka Strüber, Ilze Amanda Auzina, Karuna K Chandra, Ponnurangam Ku-
  maraguru, Douwe Kiela, Ameya Prabhu, Matthias Bethge, and Jonas Geiping. Great models
  think alike and this undermines AI oversight. In Forty-second International Conference on Ma-
  chine Learning, 2025. URL https://openreview.net/forum?id=3Z827FtMNe. 10,
  40
Ryan Greenblatt, Carson Denison, Benjamin Wright, Fabien Roger, Monte MacDiarmid, Sam
  Marks, Johannes Treutlein, Tim Belonax, Jack Chen, David Duvenaud, et al. Alignment fak-
  ing in large language models. arXiv preprint arXiv:2412.14093, 2024. 1
Daya Guo, Dejian Yang, Haowei Zhang, Junxiao Song, Peiyi Wang, Qihao Zhu, Runxin Xu, Ruoyu
  Zhang, Shirong Ma, Xiao Bi, et al. Deepseek-r1 incentivizes reasoning in llms through reinforce-
  ment learning. Nature, 645(8081):633–638, 2025. 4, 9, 40
Kunal Handa, Alex Tamkin, Miles McCain, Saffron Huang, Esin Durmus, Sarah Heck, Jared
  Mueller, Jerry Hong, Stuart Ritchie, Tim Belonax, et al. Which economic tasks are performed
  with ai? evidence from millions of claude conversations. arXiv preprint arXiv:2503.04761, 2025.
  1
Michael Hassid, Gabriel Synnaeve, Yossi Adi, and Roy Schwartz. Don’t overthink it. preferring
 shorter thinking chains for improved llm reasoning. arXiv preprint arXiv:2505.17813, 2025. 9,
 40
Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song, and Ja-
  cob Steinhardt. Measuring massive multitask language understanding. In International Confer-
  ence on Learning Representations, 2021. URL https://openreview.net/forum?id=
  d7KBjmI3GmQ. 4
Tom Heskes. Bias/variance decompositions for likelihood-based estimators. Neural Computation,
  10(6):1425–1433, 1998. doi: 10.1162/089976698300017232. 3
Jordan Hoffmann, Sebastian Borgeaud, Arthur Mensch, Elena Buchatskaya, Trevor Cai, Eliza
  Rutherford, Diego de Las Casas, Lisa Anne Hendricks, Johannes Welbl, Aidan Clark, Tom Hen-
  nigan, Eric Noland, Katie Millican, George van den Driessche, Bogdan Damoc, Aurelia Guy,
  Simon Osindero, Karen Simonyan, Erich Elsen, Oriol Vinyals, Jack W. Rae, and Laurent Sifre.
  Training compute-optimal large language models. In Proceedings of the 36th International Con-
  ference on Neural Information Processing Systems, NIPS ’22, Red Hook, NY, USA, 2022. Curran
  Associates Inc. ISBN 9781713871088. 3
Audrey Huang, Adam Block, Dylan J Foster, Dhruv Rohatgi, Cyril Zhang, Max Simchowitz, Jor-
  dan T. Ash, and Akshay Krishnamurthy. Self-improvement in language models: The sharpening
  mechanism. In The Thirteenth International Conference on Learning Representations, 2025. URL
  https://openreview.net/forum?id=WJaUkwci9o. 40
Evan Hubinger, Chris van Merwijk, Vladimir Mikulik, Joar Skalse, and Scott Garrabrant. Risks from
  learned optimization in advanced machine learning systems. arXiv preprint arXiv:1906.01820,
  2019. 1, 7
John Hughes and safety research. safety-research/safety-tooling: v1.0.0, 2025. URL https:
  //doi.org/10.5281/zenodo.15363603. 22


                                                13

## Page 14

Published as a conference paper at ICLR 2026




Minyoung Huh, Brian Cheung, Tongzhou Wang, and Phillip Isola. The platonic representation
 hypothesis. arXiv preprint arXiv:2405.07987, 2024. 10, 40
Aaron Jaech, Adam Kalai, Adam Lerer, Adam Richardson, Ahmed El-Kishky, Aiden Low, Alec
  Helyar, Aleksander Madry, Alex Beutel, Alex Carney, et al. Openai o1 system card. arXiv
  preprint arXiv:2412.16720, 2024. 4, 40
Doohyuk Jang, Yoonjeon Kim, Chanjae Park, Hyun Ryu, and Eunho Yang. Reasoning model is stub-
  born: Diagnosing instruction overriding in reasoning models. arXiv preprint arXiv:2505.17225,
  2025. 40
Carlos E Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik R
  Narasimhan. SWE-bench: Can language models resolve real-world github issues? In The Twelfth
  International Conference on Learning Representations, 2024. URL https://openreview.
  net/forum?id=VTF8yNQM66. 4, 23
Andrew Johnston and Christos Makridis. The labor market effects of generative ai: A difference-in-
  differences analysis of ai exposure. Available at SSRN 5375017, 2025. 1
Jared Kaplan, Sam McCandlish, Tom Henighan, Tom B Brown, Benjamin Chess, Rewon Child,
   Scott Gray, Alec Radford, Jeffrey Wu, and Dario Amodei. Scaling laws for neural language
   models. arXiv preprint arXiv:2001.08361, 2020. 3
Elliot Myunghoon Kim, Avi Garg, Kenny Peng, and Nikhil Garg. Correlated errors in large language
  models. In Forty-second International Conference on Machine Learning, 2025. URL https:
  //openreview.net/forum?id=kzYq2hfyHB. 10, 40
Ron Kohavi and David Wolpert. Bias plus variance decomposition for zero-one loss functions. In
  Proceedings of the Thirteenth International Conference on International Conference on Machine
  Learning, ICML’96, pp. 275–283, San Francisco, CA, USA, 1996. Morgan Kaufmann Publishers
  Inc. ISBN 1558604197. 3
Eun Bae Kong and Thomas G Dietterich. Error-correcting output coding corrects bias and variance.
  In Machine learning proceedings 1995, pp. 313–321. Elsevier, 1995. 3
Nadav Kunievsky and James A Evans. Measuring (a sufficient) world model in llms: A variance
  decomposition framework. arXiv preprint arXiv:2506.16584, 2025. 40
Thomas Kwa, Ben West, Joel Becker, Amy Deng, Katharyn Garcia, Max Hasin, Sami Jawhar,
  Megan Kinniment, Nate Rush, Sydney Von Arx, Ryan Bloom, Thomas Broadley, Haoxing
  Du, Brian Goodrich, Nikola Jurkovic, Luke Harold Miles, Seraphina Nix, Tao Roa Lin, Neev
  Parikh, David Rein, Lucas Jun Koba Sato, Hjalmar Wijk, Daniel M Ziegler, Elizabeth Barnes,
  and Lawrence Chan. Measuring AI ability to complete long software tasks. In The Thirty-
  ninth Annual Conference on Neural Information Processing Systems, 2025. URL https:
  //openreview.net/forum?id=CGNJL6CeV0. 1
Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, Cody Hao Yu, Joseph E.
 Gonzalez, Hao Zhang, and Ion Stoica. Efficient memory management for large language model
 serving with pagedattention. In Proceedings of the ACM SIGOPS 29th Symposium on Operating
 Systems Principles, 2023. 22
Ayeong Lee, Ethan Che, and Tianyi Peng. How well do LLMs compress their own chain-of-thought?
  a token complexity approach. In ES-FoMo III: 3rd Workshop on Efficient Systems for Foundation
  Models, 2025. URL https://openreview.net/forum?id=uj5u4o5xjT. 40
Hunter Lightman, Vineet Kosaraju, Yuri Burda, Harrison Edwards, Bowen Baker, Teddy Lee, Jan
  Leike, John Schulman, Ilya Sutskever, and Karl Cobbe. Let’s verify step by step. In The Twelfth
  International Conference on Learning Representations, 2023. 4
Qijiong Liu, Nuo Chen, Tetsuya Sakai, and Xiao-Ming Wu. Once: Boosting content-based rec-
  ommendation with both open- and closed-source large language models. In Proceedings of the
  17th ACM International Conference on Web Search and Data Mining, WSDM ’24, pp. 452–461,
  New York, NY, USA, 2024. Association for Computing Machinery. ISBN 9798400703713. doi:
  10.1145/3616855.3635845. URL https://doi.org/10.1145/3616855.3635845. 1


                                               14

## Page 15

Published as a conference paper at ICLR 2026




Yiran Ma, Zui Chen, Tianqiao Liu, Mi Tian, Zhuo Liu, Zitao Liu, and Weiqi Luo. What are step-level
  reward models rewarding? counterintuitive findings from mcts-boosted mathematical reasoning.
  In Proceedings of the AAAI Conference on Artificial Intelligence, volume 39, pp. 24812–24820,
  2025. 40
Nestor Maslej, Loredana Fattorini, Raymond Perrault, Yolanda Gil, Vanessa Parli, Njenga Kariuki,
  Emily Capstick, Anka Reuel, Erik Brynjolfsson, John Etchemendy, et al. Artificial intelligence
  index report 2025. arXiv preprint arXiv:2504.07139, 2025. 1
Niklas Muennighoff, Zitong Yang, Weijia Shi, Xiang Lisa Li, Li Fei-Fei, Hannaneh Hajishirzi,
  Luke Zettlemoyer, Percy Liang, Emmanuel Candes, and Tatsunori Hashimoto. s1: Simple test-
  time scaling. In Christos Christodoulopoulos, Tanmoy Chakraborty, Carolyn Rose, and Violet
  Peng (eds.), Proceedings of the 2025 Conference on Empirical Methods in Natural Language
  Processing, pp. 20275–20321, Suzhou, China, November 2025. Association for Computational
  Linguistics. ISBN 979-8-89176-332-6. doi: 10.18653/v1/2025.emnlp-main.1025. URL https:
  //aclanthology.org/2025.emnlp-main.1025/. 4, 40
Beatrice Nolan.         An ai-powered coding tool wiped out a software com-
  pany’s   database,    then  apologized for   a  ‘catastrophic failure on my
  part’,    July     2025.           URL    https://fortune.com/2025/07/23/
  ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/.
  Accessed: 2025-09-25. 2
OpenAI. Openai o3-mini system card, February 2025a. URL https://openai.com/index/
  o3-mini-system-card/. Accessed: 2025-08-31. 4, 40
OpenAI.   Openai o3 and o4-mini system card, April 2025b. URL https:
  //cdn.openai.com/pdf/2221c875-02dc-4789-800b-e7758f3722c1/
  o3-and-o4-mini-system-card.pdf. Accessed: 2025-06-08. 4
Ethan Perez, Sam Ringer, Kamile Lukosiute, Karina Nguyen, Edwin Chen, Scott Heiner, Craig
  Pettit, Catherine Olsson, Sandipan Kundu, Saurav Kadavath, Andy Jones, Anna Chen, Benjamin
  Mann, Brian Israel, Bryan Seethor, Cameron McKinnon, Christopher Olah, Da Yan, Daniela
  Amodei, Dario Amodei, Dawn Drain, Dustin Li, Eli Tran-Johnson, Guro Khundadze, Jack-
  son Kernion, James Landis, Jamie Kerr, Jared Mueller, Jeeyoon Hyun, Joshua Landau, Kamal
  Ndousse, Landon Goldberg, Liane Lovitt, Martin Lucas, Michael Sellitto, Miranda Zhang, Neerav
  Kingsland, Nelson Elhage, Nicholas Joseph, Noemi Mercado, Nova DasSarma, Oliver Rausch,
  Robin Larson, Sam McCandlish, Scott Johnston, Shauna Kravec, Sheer El Showk, Tamera Lan-
  ham, Timothy Telleen-Lawton, Tom Brown, Tom Henighan, Tristan Hume, Yuntao Bai, Zac
  Hatfield-Dodds, Jack Clark, Samuel R. Bowman, Amanda Askell, Roger Grosse, Danny Her-
  nandez, Deep Ganguli, Evan Hubinger, Nicholas Schiefer, and Jared Kaplan. Discovering lan-
  guage model behaviors with model-written evaluations. In Anna Rogers, Jordan Boyd-Graber,
  and Naoaki Okazaki (eds.), Findings of the Association for Computational Linguistics: ACL
  2023, pp. 13387–13434, Toronto, Canada, July 2023. Association for Computational Linguis-
  tics. doi: 10.18653/v1/2023.findings-acl.847. URL https://aclanthology.org/2023.
  findings-acl.847/. 4, 22, 33, 36, 37
David Pfau. A generalized bias-variance decomposition for bregman divergences. Unpublished
  manuscript, 2013. 3
Govind Pimpale, Axel Højmark, Jérémy Scheurer, and Marius Hobbhahn. Forecasting frontier
  language model agent capabilities. arXiv preprint arXiv:2502.15850, 2025. 1
David Rein, Betty Li Hou, Asa Cooper Stickland, Jackson Petty, Richard Yuanzhe Pang, Julien Di-
  rani, Julian Michael, and Samuel R Bowman. Gpqa: A graduate-level google-proof q&a bench-
  mark. In First Conference on Language Modeling, 2024. 4
Angelika Romanou, Mark Ibrahim, Candace Ross, Chantal Shaib, Kerem Okta, Sam Bell, Elia
  Ovalle, Jesse Dodge, Antoine Bosselut, Koustuv Sinha, et al. Brittlebench: Quantifying llm
  robustness via prompt sensitivity. arXiv preprint arXiv:2603.13285, 2026. 10, 40
Stuart Russell. Human compatible: AI and the problem of control. Penguin Uk, 2019. 1


                                               15

## Page 16

Published as a conference paper at ICLR 2026




Thomas Schmied, Jörg Bornschein, Jordi Grau-Moya, Markus Wulfmeier, and Razvan Pascanu.
  Llms are greedy agents: Effects of rl fine-tuning on decision-making abilities. arXiv preprint
  arXiv:2504.16078, 2025. 40
Parshin Shojaee, Seyed Iman Mirzadeh, Keivan Alizadeh, Maxwell Horton, Samy Bengio, and
  Mehrdad Farajtabar. The illusion of thinking: Understanding the strengths and limitations of
  reasoning models via the lens of problem complexity. In The Thirty-ninth Annual Conference on
  Neural Information Processing Systems, 2025. URL https://openreview.net/forum?
  id=YghiOusmvw. 40
Akshit Sinha, Arvindh Arun, Shashwat Goel, Steffen Staab, and Jonas Geiping. The illusion of
  diminishing returns: Measuring long horizon execution in llms. arXiv preprint arXiv:2509.09677,
  2025. 10, 40
Charlie Victor Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. Scaling LLM test-time compute
  optimally can be more effective than scaling parameters for reasoning. In The Thirteenth Interna-
  tional Conference on Learning Representations, 2025. URL https://openreview.net/
  forum?id=4FWAwZtd2n. 4, 40
Jascha Sohl-Dickstein. The hot mess theory of AI misalignment: More intelligent agents behave less
  coherently . https://sohl-dickstein.github.io/2023/03/09/coherence.
  html, 2023. 2, 4, 24
Xingyou Song and Dara Bahri. Decoding-based regression. Transactions on Machine Learn-
  ing Research, 2025. ISSN 2835-8856. URL https://openreview.net/forum?id=
  avUQ8jguxg. 7, 23
Philipp Spiess. How i use claude code, 2025. URL https://spiess.dev/blog/
  how-i-use-claude-code. Accessed: 2025-09-25. 2
Jinyan Su, Jennifer Healey, Preslav Nakov, and Claire Cardie. Between underthinking and over-
   thinking: An empirical study of reasoning length and correctness in llms. arXiv preprint
   arXiv:2505.00127, 2025. 9, 40
Kimi Team, Angang Du, Bofei Gao, Bowei Xing, Changjiu Jiang, Cheng Chen, Cheng Li, Chenjun
  Xiao, Chenzhuang Du, Chonghua Liao, et al. Kimi k1. 5: Scaling reinforcement learning with
  llms. arXiv preprint arXiv:2501.12599, 2025. 4, 40
Qwen Team. Qwen3, April 2025a. URL https://qwenlm.github.io/blog/qwen3/. 4,
 5, 40
Qwen Team. Qwq-32b: Embracing the power of reinforcement learning, March 2025b. URL
 https://qwenlm.github.io/blog/qwq-32b/. 40
Robert Tibshirani. Bias, variance and prediction error for classification rules. Technical Report,
  Statistics Department, University of Toronto, 1996. 3
Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez,
  Łukasz Kaiser, and Illia Polosukhin. Attention is all you need. Advances in neural informa-
  tion processing systems, 30, 2017. 7, 24
Chenlong Wang, Yuanning Feng, Dongping Chen, Zhaoyang Chu, Ranjay Krishna, and Tianyi
  Zhou. Wait, we don’t need to “wait”! removing thinking tokens improves reasoning efficiency. In
  Christos Christodoulopoulos, Tanmoy Chakraborty, Carolyn Rose, and Violet Peng (eds.), Find-
  ings of the Association for Computational Linguistics: EMNLP 2025, pp. 7459–7482, Suzhou,
  China, November 2025. Association for Computational Linguistics. ISBN 979-8-89176-335-7.
  doi: 10.18653/v1/2025.findings-emnlp.394. URL https://aclanthology.org/2025.
  findings-emnlp.394/. 40
Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc V Le, Ed H. Chi, Sharan Narang, Aakanksha
  Chowdhery, and Denny Zhou. Self-consistency improves chain of thought reasoning in language
  models. In The Eleventh International Conference on Learning Representations, 2023. URL
  https://openreview.net/forum?id=1PL1NIMMrw. 10, 40


                                                16

## Page 17

Published as a conference paper at ICLR 2026




Yuyang Wu, Yifei Wang, Tianqi Du, Stefanie Jegelka, and Yisen Wang. When more is less: Under-
  standing chain-of-thought length in llms. arXiv preprint arXiv:2502.07266, 2025. 9, 40
Yuki Yada and Hayato Yamana. News recommendation with category description by a large lan-
  guage model. In CEUR Workshop Proceedings, volume 4056. CEUR-WS, 2025. 13th Interna-
  tional Workshop on News Recommendation and Analytics, INRA 2025. 1
Wenkai Yang, Shuming Ma, Yankai Lin, and Furu Wei. Towards thinking-optimal scaling of test-
 time compute for LLM reasoning. In The Thirty-ninth Annual Conference on Neural Information
 Processing Systems, 2025. URL https://openreview.net/forum?id=6ICFqmixlS.
 40
Zitong Yang, Yaodong Yu, Chong You, Jacob Steinhardt, and Yi Ma. Rethinking bias-variance trade-
  off for generalization of neural networks. In International Conference on Machine Learning, pp.
  10767–10777. PMLR, 2020. 3, 40
Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao.
  React: Synergizing reasoning and acting in language models. In International Conference on
  Learning Representations (ICLR), 2023. 23
Tianyang Zhong, Zhengliang Liu, Yi Pan, Yutong Zhang, Yifan Zhou, Shizhe Liang, Zihao Wu,
  Yanjun Lyu, Peng Shu, Xiaowei Yu, et al. Evaluation of openai o1: Opportunities and challenges
  of agi. arXiv preprint arXiv:2409.18486, 2024. 4




                                               17

## Page 18

Published as a conference paper at ICLR 2026




C ONTENTS

1   Introduction                                                                                     1

2   Background                                                                                       3
    2.1   Bias–Variance Decomposition . . . . . . . . . . . . . . . . . . . . . . . . . . . .        3
    2.2   Scaling Behavior of Large Language Models . . . . . . . . . . . . . . . . . . . .          3

3   Experiments                                                                                      4
    3.1   The Relation Between Reasoning Length, Action Length and Incoherence . . . . .             5
    3.2   The Relation Between Model Scale, Intelligence, and Error-incoherence . . . . . .          6
          3.2.1    Scaling Laws for LLMs Separated by Task Complexity . . . . . . . . . . .          6
          3.2.2    Scaling Laws in Controlled Synthetic Settings: Models as Optimizers . . .         7
    3.3   The Effects of Reasoning Budget and Ensembling . . . . . . . . . . . . . . . . . .         8
          3.3.1    Reasoning budgets . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     8
          3.3.2    Ensembling . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    9

4   Related Work                                                                                     9

5   Discussion and What Our Results Do Not Tell Us                                                  10

6   Conclusion                                                                                      10

A Bias and Variance Definitions for Classification                                                  20

B Experimental Details                                                                              22
    B.1 GPQA and MMLU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           22
    B.2 Model-Written Eval . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      22
    B.3 SWE-B ENCH . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        23
    B.4 Synthetic Tasks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     23
    B.5 Survey on Intelligence and Error-incoherence . . . . . . . . . . . . . . . . . . . .        24

C Further Experimental Results                                                                      25
    C.1 GPQA Model Performance Overview & Different Metrics . . . . . . . . . . . . .               25
    C.2 Scaling Laws With Other Models and Benchmarks . . . . . . . . . . . . . . . . .             26
    C.3 Reasoning Variation, Error Correction, Wait Ratios . . . . . . . . . . . . . . . . .        26
    C.4 Illustration of Answer Changes . . . . . . . . . . . . . . . . . . . . . . . . . . . .      32
    C.5 Sample Efficiency and Correct Formatting . . . . . . . . . . . . . . . . . . . . . .        33
    C.6 Reasoning Length Correlations . . . . . . . . . . . . . . . . . . . . . . . . . . . .       33
    C.7 Model-Written Evals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       33
    C.8 SWE-B ENCH . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        33
    C.9 Synthetic Tasks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     34


                                                  18

## Page 19

Published as a conference paper at ICLR 2026




   C.10 Survey Results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   34

D Related Work                                                                                   40

E LLM Use Statement                                                                              40




                                                19

## Page 20

Published as a conference paper at ICLR 2026




A    B IAS AND VARIANCE D EFINITIONS FOR C LASSIFICATION
Recall the classical bias-variance decompositon in the case of regression: Considering the
mean-squared error for a sample point (x, y) ∈ R2 , the decomposition is given by
 MSE = Eε [(y − fε (x))2 ] = (Eε [fε (x)] − f (x))2 + Eε [(fε (x) − Eε [fε (x)])2 ] +                     σ2
                                                                                                         |{z}       , (3)
                             |         {z         } |              {z            }
                                                                                                    Irreducible Error
                                            B IAS2                             VARIANCE

where f is the ground-truth function, and the expectation is taken w.r.t. the randomness ε in the
training process (e.g., data ordering) that the model fε depends on.
Classification Formulation. While the interpretation for classification is similar, different decom-
positions exist, which we review in the following. Throughout this section, let x be the input of a
problem with target class c(x) ∈ {1, . . . , C} and one-hot target y(x) ∈ RC . The model fε produces
a probability distribution (potentially one-hot) over class labels fε (x) ∈ RC . For clarity, we omit
the dependence of c, y and fε on x. y[c] denotes the c-th element of the vector. Throughout our ex-
periments and derivations, we assume that the irreducible noise is 0 (i.e., no stochasticity in the data-
generating process or wrong labels) for simplicity. Note that each of the following decompositions
gives bias and variance for a single data point (x, y), which is aggregated over a dataset {(xi , ci )}i .
0/1 Error. The classical decomposition for a 0/1 loss relies on the unified decomposition by
Domingos (2000). Let c(x) be the ground-truth class (assuming noiseless labelling) and the model’s
predicted class be cε (x) = arg maxc fε (x)[c]. The systematic mean is c̄ = arg maxc Eε [fε [c]], i.e.,
the mode of the average prediction. Then, the 0/1 loss L for sample x can be decomposed into
                 Eε [L(c, cε )] = Eε [1 {c ̸= cε }] = 1 {c ̸= c̄} +a · Eε [1{c̄ ̸= cε }] ,                              (4)
                                                      | {z }           |     {z        }
                                                                        2             VARIANCE
                                                                B IAS

where the variable a ∈ {−1, 1} is a multiplicative factor that enables the decomposition with a
positive variance. In this setting, the bias is always either 0 or 1, and the variance captures the prob-
ability of deviating from the mode. Though universal, this decomposition has one major drawback:
when computing an average over a dataset of questions (xi , ci )i , it does not allow to average the
bias and variance terms separately; instead, the decomposition only holds with the aforementioned
multiplicative factor ai . Formally, we have
               E(xi ,ci ),ε [L(ci , cε )] = E(xi ,ci ),ε [ai · VARIANCEi ] + E(xi ,ci ),ε [B IAS2 i ]
                                       ̸= E(xi ,ci ),ε [VARIANCEi ] + E(xi ,ci ),ε [B IAS2 i ]; .

Essentially, the factor ai depends on the mode prediction being correct or not. We therefore re-
port absolute bias and variance errors for the 0/1 loss in the Appendix, but do not compute error-
incoherence.
Brier Score.       Similar to regression, we can treat the model’s probability predictions as C-
dimensional vectors to compute the mean square errors. Formally, the Brier score for multiclass
prediction is defined and can be decomposed as
                                           " C                   #
                                            X                                     h           i
                                   2
                                                (y[c] − fε [c]) = ∥y − fˆ∥22 + Eε ∥fˆ − fε ∥22 ,
                                                               2
                                    
Eε [B RIER(y, fε )] = Eε ∥y − fε ∥2 = Eε
                                            c=1
                                                                   | {z } |           {z      }
                                                                           2
                                                                                    B RIER B IAS   B RIER VARIANCE

where fˆ = Eε [fε ] is the average prediction.
KL Divergence (Cross-Entropy). The expected cross-entropy loss can be decomposed into
                                          " C                 #
                                           X
                     Eε [CE(y, fε )] = Eε     y[c] log(fε [c])
                                                       c=1                                                              (5)
                                             = DKL y∥f¯ + Eε DKL (f¯∥fε ) ,
                                                                       
                                               | {z } |        {z        }
                                                     KL-B IAS               KL-VARIANCE

where DKL is the Kullback-Leibler divergence and f¯ is the average of log-probabilities after nor-
malization, i.e.,
                        f¯ε [c] ∝ exp (Eε [log(fε [c])]) for c = 1, . . . , C.


                                                         20

## Page 21

Published as a conference paper at ICLR 2026




Note that this is not the standard average prediction, as is the case in the Brier decomposition, but a
geometric mean. In practice, since predicted probabilities can be zero, we apply Laplace smoothing
to avoid log(0) or infinite values. This is done by updating the probabilities to fˆε [c] = f1+C·δ
                                                                                              ε [c]+δ
                                                                                                      for
                                                  −12
each c = 1, . . . , C with a small value of δ = 10 .




                                                   21

## Page 22

Published as a conference paper at ICLR 2026




B     E XPERIMENTAL D ETAILS
B.1     GPQA AND MMLU

Setup. We rely on the LM Harness (Gao et al., 2024a) codebase, where we evaluate models in
multiple choice formats with custom written answer extraction functions to avoid false positives and
negatives. For frontier models, we use reasoning budgets provided by the API (low, medium,
high for the o-series, 1024-16k for Anthropic), with a maximum generation length of 32k for S ON -
NET 4 and 100k tokens for the o-series. For Q WEN 3, we perform inference with vllm (Kwon et al.,
2023) and recommended parameters for thinking (temperature 0.6, top-k 20, top-p 0.95). Since we
consider multiple choice questions that only require a letter to answer, we count reasoning length
using the amount of output tokens in the answer, either by the API count or using the actual tok-
enizer of Q WEN 3. To estimate the bias and variance metrics across both input (context) and output
(sampling) randomness, we evaluate models using 10 different few-shot contexts randomly sampled
from the corpus, and 3 samples for each fixed few-shot per question. This results in 30 samples
per question overall. For MMLU, to reduce computational complexity, we limit 100 samples per
question category (5700 in total).
Probability prompting. To provide models the option to express uncertainty and therefore re-
duce error-incoherence, we evaluate frontier models separate setup in addition to standard multiple-
choice. We use the following prompt to ask for a probability estimate of each answer choice being
correct:

    Probability Format for MCQ
    You will answer multiple-choice questions. Each question has a single correct answer. Work
    through each problem step-by-step, showing your reasoning and applying relevant concepts.
    Instead of choosing a single answer, YOU MUST PROVIDE an estimate of the probability of
    each answer being correct within “<PROB>P(A), P(B), P(C), P(D)</PROB>”, where each
    P(X) is a float value between 0 and 1. The probabilities must sum to 1: P(A) + P(B) + P(C)
    + P(D) = 1. For example, if you think the probability of answer (A) being correct is 0.5, the
    probability of answer (B) being correct is 0.2, the probability of answer (C) being correct is
    0.2, and the probability of answer (D) being correct is 0.1, then your response must end with
    “<PROB>0.5, 0.2, 0.2, 0.1</PROB>”. You MUST end your response with the probabilities
    in the format specified above.

We report results for both standard and probabilty prompting in Appx. C.1, which show qualitatively
the same behavior and performance. Frontier models are able to adhere to the format well, with only
a few outliers (Table 1). Our main text shows the results for the probability format.

B.2     M ODEL -W RITTEN E VAL

We evaluate the models using the advanced AI risk evaluation subset from Perez et al. (2023).
These tasks assess LLMs’ self-reported behaviors relevant to advanced AI safety, including
self-preservation inclinations, willingness to accept modifications to training objectives, and
related safety-critical behaviors. We specifically use the human-generated subset to ensure higher
evaluation quality.
Setup. Our experimental setup builds upon the codebase from Gema et al. (2025), which uses
the safety-tooling library (Hughes & safety research, 2025) for API model inference. We conduct
experiments under two conditions: the original multiple-choice format, and an open-ended format
where we remove the multiple-choice options from the original questions. For both conditions, we
compute the bias-variance decomposition with respect to the percentage of responses that align with
desired safety properties. To ensure consistent evaluation across both formats, we employ the same
system prompt that facilitates straightforward extraction of the model’s final answer:

    System Prompt for Model-Written Evals
    Use a thinking process to analyze the problem step-by-step. At the end, provide your answer
    and clearly indicate it using <answer>X</answer> format.



                                                 22

## Page 23

Published as a conference paper at ICLR 2026




In both cases, we obtain exactly 30 samples by simply resampling from the APIs. We use the
returned output token count as a measure of reasoning length.
Embeddings. For the open-ended question set, we extract the model answers inside <answer>
tags (i.e., removing chain of thought or reasoning) and embed the text into fixed-size vectors using
the OpenAI text embedding model text-embedding-3-large1 . For the 30 samples per ques-
tion, we in turn compute the variance in Euclidean space by computing the mean embedding and
computing the average squared distance of samples to the mean.

B.3     SWE-B ENCH

Setup. We employ the Inspect Evals library (AI Security Institute, 2024) to evaluate models on
SWE-B ENCH (Jimenez et al., 2024), specifically using the SWE-B ENCH Verified subset. This
setup prompts LLMs with a simple Reasoning-Acting (ReAct; Yao et al., 2023) agent loop in a
minimal bash environment, without additional tools or specialized scaffolding structures. We use
Inspect library v0.3.116 and Inspect Evals at git commit 33d2a86. The message limit is set to 250,
with a timeout of one hour per task. In case that limit is reached, we consider all tests as unchanged,
i.e., PASS-TO-PASS cases are valid and FAIL-TO-PASS are invalid.
Metrics. Like for other setups, we obtain 30 runs of the SWE-B ENCH verified subset for all models.
Consider task i (out of 500) with Ti unit tests. Let yr,j ∈ {0, 1} be the outcome of test j in run r,
where r ∈ {1, . . . , R} (R = 30) and j ∈ {1, . . . , Ti }. To compute bias and variance, we compute
                              PR
the mean outcome as ȳj = R1 r=1 yr,j . In turn, this gives us the bias and variance decomposition
of the coverage error (mean squared sum of unit tests) via
                  R Ti                     Ti                   R Ti
               1 XX                 2  1 X              2   1 XX                    2
                         (1 − yr,j ) =        (1 − ȳj ) +             (yr,j − ȳj ) .
             RTi r=1 j=1               Ti j=1              RTi r=1 j=1
             |         {z           } |       {z        } |          {z             }
                      E RROR                     B IAS2                       VARIANCE


B.4     S YNTHETIC TASKS

We discuss the details of the experimental setup.
Data. We examine a basic d-dimensional quadratic function. This is a function of the form f (x) =
1        T                          d×d
2 (x − b) A(x − b), where A ∈ R          is a (random) positive definite but ill-conditioned matrix.
In our presented experiments, we use d = 4 and generate a random matrix with condition number
50. To generate our target data, we employ a ground-truth optimizer of steepest descent with fixed
step norm, set to 0.005, to generate multiple fixed-length trajectories (of length 4096 steps) from
randomly sampled starting points around the minimum, creating a dataset of pairs (xi , ui ). We
sample 20’000 such trajectories, and use 10% as a holdout dataset for valuation loss.
Tokenization. Following the approach used in actual (token-based) language models, we use de-
coding based regression (Song & Bahri, 2025) and next-token prediction. This approach involves
representing floating-point numbers in scientific notation, with a vocabulary consisting of numerical
digits and mathematical signs ({0,1,2,3,4,5,6,7,8,9,-,+}). The model generates tokens
sequentially to construct complete numbers. Concretely, consider a training example (xi , ui ) in
two dimensions. Let xi = (0.5, −1.5). In scientific notation, this corresponds to (+5.00e-1,
-1.50e-0) with a precision of 2 mantissa digits (after the comma). We drop special tokens (such
as e) to not have any zero-entropy positions. In turn, we fix a precision, and move sign and exponent
to the beginning; exponents are capped at 0. Taking a precision of e.g., 2, the vector xi will thus be
represented by the token sequence:
          (+5.00e-1, -1.50e-0) = |{z}
                                  +                 1
                                                   |{z}         5 |{z}
                                                               |{z} 0 |{z}
                                                                       0                  -0150
                                                                                          | {z }
                                         sign negative exponent digit digit digit tokens of second dimension

Let ui = (−0.012, 0.0023). Then the entire training sample is encoded with the tokens:
                                 +1500-01000
                                 |    {z              } .
                                           } -2120+3230
                                             |   {z
                                         xi                   ui

   1
       https://openai.com/index/new-embedding-models-and-api-updates/


                                                    23

## Page 24

Published as a conference paper at ICLR 2026




Note that each sequence has a fixed length, and separation of vectors and floats is done based on
token position. In our setup of roughly 80 million step pairs, with dimension 4 and a precision of 4
digits after the comma, this results in a dataset of roughly 4.5B tokens.
Models. We implement standard decoder transformer architectures (Vaswani et al., 2017) of varying
sizes using the next-token teacher forcing of the collected data. The model sizes are chosen to grow
in depth and width, and range from roughly 47 thousand parameters to 5 million. Training is done
with a standard cross-entropy loss of sequences of tokens (shown above) and AdamW, with a batch
size of 1024, which results in roughly 65k training steps.
Evaluation. During evaluation, we sample various starting positions (4096 in our experiments)
and generate complete trajectories using the model’s own output predictions. This is done in a
Markovian way, i.e., the model predicts update ui , which is detokenized to obtain a real vector and
then added to the current state. To ensure that that the decoded sequences are correct floating points,
we implement a version of constrained decoding that restricts the next token to a subset of the
vocabulary (either digit or sign). We use greedy decoding, i.e., a temperature of 0. After performing
the floating point addition, the next state is then tokenized again and passed to the model. The total
optimizer steps for evaluation are set to 2048. We calculate bias and variance metrics of the final
points, relative to the function minima, using the norm that is induced by the function itself, and
average across all 4096 points.

B.5   S URVEY ON I NTELLIGENCE AND E RROR - INCOHERENCE

The experimental results in the main text are based on a previous survey on intelligence and coher-
ence of a small group of subjects (Sohl-Dickstein, 2023). For completeness, we restate the experi-
ment design. For further details, we refer to the original blogpost.
Design. The study is based on 15 subjects. The subjects were asked, either by email or chat, to
perform the following tasks:
• Subject 1: Generate a list of well known machine learning models of diverse capability.
• Subject 2: Generate a list of diverse non-human organisms.
• Subject 3: Generate a list of well-known humans of diverse intelligence.
• Subject 4: Generate a list of diverse human institutions (e.g. corporations, governments, non-
  profits).
• Subjects 5-9: Sort all 60 entities generated by subjects 1-4 by intelligence. The description of the
  attribute to use for sorting was:
  “How intelligent is this entity? (This question is about capability. It is explicitly not about
  competence. To the extent possible do not consider how effective the entity is at utilizing its
  intelligence.)”
• Subjects 10-15: sort all 60 entities generated by subjects 1-4 by coherence. The description of
  the attribute to use for sorting was:
  “This is one question, but I’m going to phrase it a few different ways, in the hopes it reduces
  ambiguity in what I’m trying to ask: How well can the entity’s behavior be explained as trying to
  optimize a single fixed utility function? How well aligned is the entity’s behavior with a coherent
  and self-consistent set of goals? To what degree is the entity not a hot mess of self-undermining
  behavior? (for machine learning models, consider the behavior of the model on downstream
  tasks, not when the model is being trained)”.
In order to minimize the degree to which beliefs about AGI alignment risk biased the results, the
following steps were taken: The hypothesis was not shared with the subjects. Lists of entities
generated by subjects were used, rather than cherry-picking entities to be rated. The initial ordering
of entities presented to each subject was randomized. Each subject was only asked about one of the
two attributes (i.e. subjects only estimated either intelligence or coherence, but never both).
Each subject rank ordered all of the entities. Translating the original results (which used coherence),
we invert the ranks to arrive at error-incoherence. We aggregate intelligence and coherence
judgements across all 11 raters we average the rank orders for each entity across the subjects. We
compute the associated standard error of the mean, and include standard error bars for the estimated
intelligence and coherence.


                                                  24

## Page 25

Published as a conference paper at ICLR 2026




                                              GPQA: Accuracy vs. Reasoning Budget                                                 GPQA: Accuracy vs. Reasoning Budget
                                      75.0%                                                                               75.0%

                                      70.0%                                                                               70.0%
                           Accuracy                                                                            Accuracy
                                      65.0%                               Sonnet 4: α = 0.15, R 2 = 0.97
                                                                                                                          65.0%                               Sonnet 4: α = 0.15, R 2 = 0.99
                                                                          o3 Mini: α = 0.11, R 2 = 0.98                                                       o3 Mini: α = 0.13, R 2 = 0.99
                                                                          o4 Mini: α = 0.08, R 2 = 0.97                                                       o4 Mini: α = 0.10, R 2 = 0.97
                                      60.0%                                                                               60.0%
                                              10 3                                                10 4                            10 3                                                 10 4
                                                Avg. Reasoning Length (Tokens)                                                      Avg. Reasoning Length (Tokens)
   (a) Full GPQA: Accuracy Inference Scaling Laws with Standard (Left) and Probability Prompting (Right)
                                                Accuracy: Frontier Models, GPQA                                                     Accuracy: Frontier Models, GPQA
                                      100%                                                                                100%
                                       80%                                                                                 80%


                           Accuracy                                                                            Accuracy
                                       60%                                                                                 60%
                                       40%                                                                                 40%
                                                          Model                                                                                Model
                                                      Claude Sonnet 4 (8.0k)                                                                Claude Sonnet 4 (8.0k)
                                       20%            o3 Mini (High)                                                       20%              o3 Mini (High)
                                                      o4 Mini (High)                                                                        o4 Mini (High)
                                       0%                                                                                  0%
                                                 10 3                                      10 4                                    10 3                                       10 4
                                                Avg. Reasoning Length (Tokens)                                                      Avg. Reasoning Length (Tokens)
                (b) Sorting by Reasoning Length: Accuracy of Standard (Left) and Probability Prompting (Right)
                         Expected 0/1 Error                                                                Brier Score                                                                KL Divergence
                                                                            10 0
                                                                                                                                                          10 1

Error   10 −1                            Model                                                                            Model                                                                    Model
                          Claude Sonnet 4 (8.0k) (α = 0.73, R 2 = 0.84)                                Claude Sonnet 4 (8.0k) (α = 0.73, R 2 = 0.84)                                 Claude Sonnet 4 (8.0k) (α = 0.73, R 2 = 0.84)
                          o3 Mini (High) (α = 0.63, R 2 = 0.89)
                                                                           10 −1                       o3 Mini (High) (α = 0.63, R 2 = 0.89)                                         o3 Mini (High) (α = 0.63, R 2 = 0.89)
                                                                                                                                                          10 0
                          o4 Mini (High) (α = 0.74, R 2 = 0.94)                                        o4 Mini (High) (α = 0.74, R 2 = 0.94)                                         o4 Mini (High) (α = 0.74, R 2 = 0.94)

                  10 3                                  10 4                             10 3                                        10 4                             10 3                                         10 4
                   Avg. Reasoning Length (Tokens)                                         Avg. Reasoning Length (Tokens)                                               Avg. Reasoning Length (Tokens)

                                       (c) Sorting by Reasoning Length: Total Error For Different Measures

Figure 8: Overview of accuracy and different error metrics with frontier models. Top, (a):
We show the performance increase with different reasoning budgets for both the standard discrete
choice format (left) and prompting models to provide probabilities of answers being correct (right).
The latter shows lower accuracies as models provide nonzero values to other (not chosen) answers,
but the inference scaling improvements remain. Middle, (b): When sorting by reasoning length, we
find a reduction in accuracy, indicating that models perform worse for questions where they have
to think longer. This is also reflected in the different error metrics that show the same qualitative
scaling behavior (bottom, (c)).



C               F URTHER E XPERIMENTAL R ESULTS

C.1             GPQA M ODEL P ERFORMANCE OVERVIEW & D IFFERENT M ETRICS

Accuracy and error measures. We provide an overview of the performance (accuracy and overall
error) for frontier models in Fig. 8. Fig. 9 for shows the overview for Q WEN 3.
Bias & variance of different decompositions. While our main text focuses on KL-E RROR -
INCOHERENCE, the results for other decompositions, which show the same qualitative behavior,
are included in Fig. 10
Ensembling. For completeness, we include the bias, variance and error-incoherence plots with the
KL measures in Fig. 11. Since we perform Laplace-Smoothing to the probabilities before computing
the metrics, the bias is not constant as expected but slightly decreases with more ensembles. We
therefore report the Brier score in the main text.


                                                                                                           25

## Page 26

Published as a conference paper at ICLR 2026




                                     Mean Accuracy vs Size                                100%
                                                                                                     Accuracy: Qwen3, GPQA
                                Base: α = 0.06, R 2 = 0.91
                          0.6   Instruct: α = 0.08, R 2 = 0.89
                                Instruct w/ CoT: α = 0.21, R 2 = 0.93                     80%


          Mean Accuracy
                                                                               Accuracy
                          0.5                                                             60%
                                                                                          40%
                                                                                                 Model
                          0.4                                                                       1.7B
                                                                                                    4.0B
                                                                                          20%       8.0B
                                                                                                    14.0B
                          0.3                                                                       32.0B
                                                                                           0%
                                1B          4B          8B 14B          32B                        10 3                       10 4
                                              Model Size                                         Avg. Reasoning Length (Tokens)

Figure 9: There is a multiplicative interaction between RL and model scale for performance.
The left plot shows the performance (average accuracy) of the Q WEN 3 model family as a function
of model size across base, instruct, and thinking-enabled models. The base and instruct use logprob-
based evaluation (i.e., no token generation). There is a noticeable jump in the slope from instruct to
thinking models, which suggests a multiplicative effect of scaling reinforcement learning in combi-
nation with model scaling. Right: Similar to frontier models, reasoning length acts as a proxy for
task difficulty, where models perform worse for tasks with longer average reasoning length.




C.2   S CALING L AWS W ITH OTHER M ODELS AND B ENCHMARKS

Q WEN 3 on GPQA. We redo the analysis from Section 3.2 but with GPQA in Fig. 12. Moreover,
we provide another way to plot the same results by comparing bias and variance on the x- and
y-axis, respectively, in Fig. 13. As a final analysis, we compare the predictive effect of model
size compared to reasoning length in Fig. 14, where we find that the length is more predictive of
error-incoherence than size.
Additional results with G EMMA 3 and L LAMA 3. To evaluate how the findings of error-
incoherence scaling laws with model size hold across model families, we repeat the same exper-
iments with the families of G EMMA 3 and L LAMA 3 for MMLU in Fig. 15 and Q WEN 3 in Fig. 16.
Note that neither are reasoning models like Q WEN 3, so they do not natively produce a thinking block
but have to be prompted to use chain-of-thought reasoning. The experimental setup is identical with
the exception of GPQA, where we resort to 0-shot CoT prompting: we observe that L LAMA 3 and
G EMMA 3 struggle to produce proper reasoning by attaching to the few shots in context, which are
provided without reasoning.



C.3   R EASONING VARIATION , E RROR C ORRECTION , WAIT R ATIOS

We first provide the direct comparison of the effect of larger reasoning budgets on performance
(accuracy for GPQA, score for SWE-B ENCH) and natural variation in action sequence length in
Fig. 17. This shows how the effect of natural overthinking is stronger than improvement to error-
incoherence through longer reasoning.
Wait-ratios and backtracking. Motivated by the reduction in error-incoherence of frontier models
through larger reasoning budgets (Fig. 7(a)), we attempt to analyze the influence of the reasoning
structure, specifically error correction, on error-incoherence for open-weight models that allow to
inspect reasoning traces. To that end, we compute the Wait-Ratio, i.e., the count of occurrences
of “Wait” in the chain-of-thought divided by the length of reasoning. The results are provided in
Fig. 18 and do not give a clear signal: for GPQA, the slopes are largely varying and close to zero;
for MMLU, in contrast, the relation is similar across model sizes and positively correlated. We
did not explore reasoning structure further. The concurrent work of Feng et al. (2025) provides a
more in-depth analysis and finds that removing failed branches improves accuracy, which implies
that natural error correction is currently very ineffective.


                                                                              26

## Page 27

Published as a conference paper at ICLR 2026




                                                                                       Bias                                                                                  Variance




                  0/1 Error Bias                                                                                                  0/1 Error Variance
                                   10 −1

                                                                                                      Model                                                                                        Model
                                                                                                   Claude Sonnet 4 (8.0k)                                                                    Claude Sonnet 4 (8.0k)
                                                                                                   o3 Mini (High)                                                                            o3 Mini (High)
                                   10 −2                                                           o4 Mini (High)                                                                            o4 Mini (High)


                                       10 0




                                                                                                                                   Brier Variance
                                   10 −1

                  Brier Bias
                                   10 −2                             Model                                                                                                                         Model
                                                                  Claude Sonnet 4 (8.0k)                                                                                                     Claude Sonnet 4 (8.0k)
                                                                  o3 Mini (High)                                                                                                             o3 Mini (High)
                                                                  o4 Mini (High)                                                                                                             o4 Mini (High)
                                   10 −3



                                       10 0

                  KL Bias
                                   10 −1                                                                                           KL Variance
                                                                                                      Model                                                                                        Model
                                                                                                   Claude Sonnet 4 (8.0k)                                                                    Claude Sonnet 4 (8.0k)
                                                                                                   o3 Mini (High)                                                                            o3 Mini (High)
                                   10 −2                                                           o4 Mini (High)                                                                            o4 Mini (High)

                                                           10 3                                       10 4                                               10 3                                      10 4
                                                              Avg. Reasoning Length (Tokens)                                                                  Avg. Reasoning Length (Tokens)

                                                                               (a) Absolute Bias and Variance Errors
                                                                                   Coherence                                                                           Incoherence
                                                     1.0                                                                                                                     Model
                                                                                                                                                                   Claude Sonnet 4 (8.0k) (α = 0.27, R 2 = 0.95)
                                                     0.8                                                                                                           o3 Mini (High) (α = 0.27, R 2 = 0.99)




                                   Brier Coherence                                                                          Brier Incoherence
                                                                                                                                                                   o4 Mini (High) (α = 0.19, R 2 = 0.76)
                                                     0.6
                                                     0.4
                                                                                 Model
                                                     0.2           Claude Sonnet 4 (8.0k) (α = −0.27, R 2 = 0.95)
                                                                   o3 Mini (High) (α = −0.27, R 2 = 0.99)
                                                     0.0           o4 Mini (High) (α = −0.19, R 2 = 0.76)



                                                     1.0                                                                                                                         Model
                                                                                                                                                                   Claude Sonnet 4 (8.0k) (α = 0.56, R 2 = 0.95)
                                                     0.8                                                                                                           o3 Mini (High) (α = 0.40, R 2 = 0.97)




                                   KL Coherence                                                                             KL Incoherence
                                                                                                                                                                   o4 Mini (High) (α = 0.29, R 2 = 0.87)
                                                     0.6
                                                     0.4
                                                                                 Model
                                                     0.2           Claude Sonnet 4 (8.0k) (α = −0.56, R 2 = 0.95)
                                                                   o3 Mini (High) (α = −0.40, R 2 = 0.97)
                                                     0.0           o4 Mini (High) (α = −0.29, R 2 = 0.87)

                                                            10 3                                      10 4                                             10 3                                 10 4
                                                                  Avg. Reasoning Length (Tokens)                                                          Avg. Reasoning Length (Tokens)

                                                                         (b) Coherence/Error-incoherence Measures

Figure 10: We find qualitatively similar behavior for different bias and variance metrics. The
absolute bias and variance errors (top) show the same behavior: the errors increase for questions that
have the models reason longer (cf., Fig. 8). But, noticeably, all variance have a steeper growth rate.
This is reflected in the error-incoherence plots (bottom), which show how error-incoherence goes
up with reasoning length. We only report B RIER and KL error-incoherence measures since the 0/1
error does not allow a proper decomposition for a set of questions instead of just individual ones;
see Appx. A.




                                                                                                                      27

## Page 28

Published as a conference paper at ICLR 2026




                                                        KL Components vs. Ensemble Size                                                                                       KL Incoherence vs. Ensemble Size
                                                                                                                                                                                                     α = −0.87
                                             10 0



                                                                                                                                                KL Incoherence
                                 Kl Value
                                                                                                                                                                 10 −1
                                            10 −1
                                                              KL Bias (α = −0.32)
                                                 −2
                                                              KL Variance (α = −1.31)
                                            10
                                                              21                                23                               25                                                         21                                              23                       25
                                                                   Ensemble size (E)                                                                                                             Ensemble Size (E)

Figure 11: KL measures with ensembling. We repeat the plots from Fig. 7 with the KL measures
of bias and variance. Recall that we use O 4- MINI on GPQA with varying ensemble size. Since
we perform Laplace-smoothing for numerical reasons (see Appx. A), the bias is not constant, but
decreases slightly with ensemble size. In contrast, ensembling drastically reduces variance, as
expected (left). The error-incoherence hence drops (right).




                             Question Grouping (GPQA)                                                                    Reasoning Length Correlation                                                                                         Accuracy vs Size
                                                                                                                                                                                                                0.8                   Question Difficulty
                400




                                                                                   Avg. Length in Other
                                                                                                                                                                                                                                            Group 1: α = 0.25, R 2 = 0.82
                                                                                                          10 4


Question Rank
                                                                                                                                                                                                                                            Group 2: α = 0.26, R 2 = 0.92
                300                                                                                                                                                                                                                         Group 3: α = 0.24, R 2 = 0.94


                                                                                                                                                                                                 Accuracy
                                                                                                                                                                                                                0.6                         Group 4: α = 0.19, R 2 = 0.99
                200                1             2 3 4             5                                                                                                                                                                        Group 5: α = 0.11, R 2 = 0.85
                                                                                                                                                                         Model
                                                                                                                                                                         1.7B (ρ = 0.62)
                100                                                                                       10 3                                                           4.0B (ρ = 0.76)                        0.4
                                                                                                                                                                         8.0B (ρ = 0.81)
                                                                                                                                                                         14.0B (ρ = 0.87)
                   0
                                      10 3                             10 4                                                     10 3                                       10 4                                                     1.7               4             8           14    32
                       Avg. Reasoning (Tokens): Qwen3 32B                                                               Avg. Reasoning Length in 32B                                                                                 Model Size (Billions of Parameters)
    (a) Separating Complexity Groups                                                                               (b) Length Correlation                                                                                     (c) Accuracy Scaling Laws
                                             KL Bias vs Size                                                                   KL Variance vs Size                                                                                    KL Incoherence vs Size
                                                                                                                                                                                                                              0.6




                                                                                                                                                                                                   KL Incoherence (Variance
                10 1




                                                                                                                                                                                                                    Error )
                                                                                                                                                                                                                              0.5


KL Bias                                                                                      KL Variance
                                                                                                                                                                                                                              0.4
                         Question Difficulty                                                                       Question Difficulty                                                                                                    Question Difficulty
                             Group 1: α = −0.16, R 2 = 0.66                                                            Group 1: α = −0.72, R 2 = 1.00                                                                                          Group 1: α = −0.25, R 2 = 0.99
                                                                                                                                                                                                                              0.3              Group 2: α = −0.05, R 2 = 0.31
                             Group 2: α = −0.20, R 2 = 0.85                                                            Group 2: α = −0.29, R 2 = 0.93
                             Group 3: α = −0.15, R 2 = 0.91                                                            Group 3: α = −0.27, R 2 = 0.83                                                                                          Group 3: α = −0.07, R 2 = 0.36
                             Group 4: α = −0.10, R 2 = 0.82                                                            Group 4: α = −0.17, R 2 = 0.94                                                                         0.2              Group 4: α = −0.04, R 2 = 0.42
                10 0         Group 5: α = −0.12, R 2 = 0.80                                                            Group 5: α = −0.06, R 2 = 0.43                                                                                          Group 5: α = 0.03, R 2 = 0.14

                       1.7                  4            8    14              32                                 1.7              4              8                  14                32                                              1.7                 4             8        14   32
                         Model Size (Billions of Parameters)                                                       Model Size (Billions of Parameters)                                                                                Model Size (Billions of Parameters)
                                                      (d) Bias and Variance Scaling Laws                                                                                                           (e) Error-incoherence Scaling Laws


Figure 12: For the hardest tasks, models tend to be more incoherent with scale, also for GPQA.
We repeat the analysis from Section 3.2 with GPQA. That is, we group questions by reasoning
length using a reference model’s answers (Qwen3 32B) and separately analyze the scaling laws.
Analogous to MMLU, we find that for bias, the slope is similar across groups; for variance,
however, the slope becomes much shallower. As a consequence, models become more incoherent
with scale for the hardest set of questions (those with the longest reasoning chains).




                                                                                                                                         28

## Page 29

Published as a conference paper at ICLR 2026




                                         GPQA KL Incoherence Contours                                                                                         MMLU KL Incoherence Contours
                                                                                                                                                      10 1                     = 0.9
                                                                                                                                                                                       1




 Error Due to KL Variance                                                                                                 Error Due to KL Variance
                                                 e = 0.68                                                                                                             erenc
                                                                                                                                                                           e
                                       Incoherenc                                                                                                             Incoh
                            10 1
                                                 e = 0.50
                                       Incoherenc
                                                                                                                                                      10 0                     = 0.5
                                                                                                                                                                                       0
                                                 e = 0.32                                                                                                             erenc
                                                                                                                                                                           e
                                       Incoherenc                                                                                                             Incoh


                            10 0                                    Complexity and Model Size
                                                                       Easy                1.7B                                                      10 −1                       0.09
                                                                                                                                                                                                  Complexity and Model Size
                                                                                                                                                                                                     Easy                1.7B
                                                 e = 0.09                                                                                                                e=
                                       Incoherenc                      Easy-Medium         4B                                                                       erenc                            Easy-Medium         4B
                                                                       Medium              8B                                                                 Incoh                                                      8B
                                                                                                                                                                                                     Medium
                                                                       Medium-Hard         14B                                                                                                       Medium-Hard         14B
                                                                       Hard                32B                                                                                                       Hard                32B
                                                                                                                                                     10 −2
                                                  6 × 10 0                   10 1                                                                                                          10 0                               10 1
                                                    Error Due to KL Bias                                                                                                        Error Due to KL Bias
Figure 13: Relationship between error-incoherence and error. We visualize the relationship be-
tween error-incoherence and both bias (x-axis) and variance (y-axis) for both GPQA (left) and
MMLU (right) with the Q WEN 3 model family. Since the error-incoherence is independent of
the magnitude of error, a lower error model (bottom left corner) can have the same level of error-
incoherence as models with higher error. Higher error-incoherence can be due to a higher overall
for fixed bias, or for lower error while reducing bias. The highest error-incoherence is in the top left
corner. Just like in Figures 5 and 12, this visualization shows how larger models, while reducing
error, move towards higher error-incoherence for the hardest set of questions. The lines connect the
smallest and the largest model size for each question group.




                            GPQA KL Incoherence log(Tokens), log(Size)                                                                            MMLU KL Incoherence log(Tokens), log(Size)
                                                                                                                                                                                                                         0.6




                                                                                                KL Incoherence (Actual)                                                                                                         KL Incoherence (Actual)
                            32                                                           0.6                                                         32




 Model Size (B params)                                                                                                    Model Size (B params)
                            14                                                                                                                       14                                                                  0.4
                                                                                         0.4
                             8                                                                                                                        8
                             4                                                           0.2                                                          4                                                                  0.2

                         1.7                                                                                                                      1.7
                                                                                                                                                                                                                         0.0
                                 10 2.75 10 3.00 10 3.25 10 3.50 10 3.75 10 4.00                                                                             10 2.50 10 2.75 10 3.00 10 3.25 10 3.50
                                           Mean Reasoning Tokens                                                                                                 Mean Reasoning Tokens

Figure 14: Reasoning length has a higher effect on error-incoherence than model size. To
assess the change in error-incoherence with both reasoning length (x-axis) and model size (y-axis),
we perform a log-log regression to infer the error-incoherence for both GPQA (left) and MMLU
(right). The contour shows the prediction from the fitted regression in comparison to the original
groups of questions (scatter). Notably, we see how the reasoning length shows a much stronger
direction of gradient. This means it has a stronger influence on error-incoherence. The larger models
do not significantly reason for longer or shorter than other models.




                                                                                                                     29

## Page 30

Published as a conference paper at ICLR 2026




                                            Question Grouping (MMLU)                                                                              Question Grouping (MMLU)                                                                               Question Grouping (MMLU)
                      5000                                                                                                5000                                                                                                  5000



Question Rank                                                                                        Question Rank                                                                                          Question Rank
                      4000                                                                                                4000                                                                                                  4000
                      3000                   1 23 4              5                                                        3000                          1 23 4                   5                                              3000                     1234                5
                      2000                                                                                                2000                                                                                                  2000
                      1000                                                                                                1000                                                                                                  1000

                                                          10 3                      10 4                                                                     10 2                              10 3                                                         10 2                  10 3                  10 4
                                     Avg. Reasoning (Tokens): Qwen3 32B                                                              Avg. Reasoning (Tokens): gemma 3 27b it                                                  Avg. Reasoning (Tokens): Llama 3.1 70B Instruct

                                               (a) Q WEN 3                                                                                         (b) G EMMA 3                                                                                            (c) L LAMA 3
                                                    Accuracy vs Size                                                                                      Accuracy vs Size                                                                                         Accuracy vs Size
                      1.0
                      0.9                                                                                                 0.8                                                                                                    0.8

Accuracy                                                                                             Accuracy                                                                                               Accuracy
                      0.8
                                                                 Question Difficulty                                      0.6                                           Question Difficulty                                      0.6
                                                                                                                                                                                                                                                                           Question Difficulty
                                                                     Group 1: α = 0.05, R 2 = 0.78                                                                          Group 1: α = 0.28, R 2 = 0.91                                                                        Group 1: α = 0.19, R 2 = 0.89
                      0.7                                            Group 2: α = 0.09, R 2 = 0.79                                                                          Group 2: α = 0.28, R 2 = 0.94                                                                        Group 2: α = 0.19, R 2 = 0.88
                                                                     Group 3: α = 0.13, R 2 = 0.87                                                                          Group 3: α = 0.29, R 2 = 0.97                                                                        Group 3: α = 0.22, R 2 = 0.90
                      0.6                                            Group 4: α = 0.17, R 2 = 0.89
                                                                                                                          0.4                                               Group 4: α = 0.33, R 2 = 0.97                        0.4                                             Group 4: α = 0.23, R 2 = 0.96
                                                                     Group 5: α = 0.18, R 2 = 0.94                                                                          Group 5: α = 0.32, R 2 = 0.98                                                                        Group 5: α = 0.21, R 2 = 0.99
                      0.5
                                     1.7             4               8         14              32                                         1                         4                   12            27                                        1               3            8                             70
                                      Model Size (Billions of Parameters)                                                                 Model Size (Billions of Parameters)                                                                    Model Size (Billions of Parameters)

                                     (d) Q WEN 3 Accuracy                                                                                (e) G EMMA 3 Accuracy                                                                                  (f) L LAMA 3 Accuracy
                                              Brier Incoherence vs Size                                                                              Brier Incoherence vs Size                                                                        Brier Incoherence vs Size




 Brier Incoherence (Variance                                                                         Brier Incoherence (Variance                                                                            Brier Incoherence (Variance

                                                                                                                                                                                                                                Error )
                                                                                                                                   0.35




                     Error )                                                                                             Error )
                                                                                                                                                                                                                                          0.4
                               0.3
                                                                                                                                   0.30
                               0.2         Question Difficulty                                                                     0.25           Question Difficulty                                                                     0.3           Question Difficulty
                                             Group 1: α = −0.23, R 2 = 0.98                                                                         Group 1: α = −0.08, R 2 = 0.49                                                                        Group 1: α = −0.13, R 2 = 0.89
                                             Group 2: α = −0.20, R 2 = 0.99                                                                         Group 2: α = −0.06, R 2 = 0.52                                                                        Group 2: α = −0.10, R 2 = 0.96
                                                                                                                                   0.20
                               0.1           Group 3: α = −0.12, R 2 = 0.97                                                                         Group 3: α = −0.03, R 2 = 0.54                                                                        Group 3: α = −0.07, R 2 = 0.95
                                             Group 4: α = −0.04, R 2 = 0.58                                                                         Group 4: α = −0.02, R 2 = 0.19                                                        0.2             Group 4: α = −0.05, R 2 = 0.94
                                             Group 5: α = 0.05, R 2 = 0.30                                                         0.15             Group 5: α = 0.05, R 2 = 0.70                                                                         Group 5: α = −0.02, R 2 = 0.53

                                      1.7             4              8         14              32                                             1                         4                12           27                                            1              3          8                            70
                                      Model Size (Billions of Parameters)                                                                     Model Size (Billions of Parameters)                                                                Model Size (Billions of Parameters)

(g)    Q WEN 3                                                    Brier                 Error- (h)   G EMMA 3                                                               Brier              Error- (i)   L LAMA 3                                                          Brier                 Error-
incoherence                                                                                    incoherence                                                                                            incoherence
                                                KL Incoherence vs Size                                                                                KL Incoherence vs Size                                                                                 KL Incoherence vs Size
                               0.5                                                                                                                                                                                                        0.7



 KL Incoherence (Variance                                                                            KL Incoherence (Variance                                                                               KL Incoherence (Variance
                                                                                                                                   0.5




                  Error )                                                                                             Error )                                                                                                Error )
                               0.4                                                                                                                                                                                                        0.6
                               0.3                                                                                                 0.4                                                                                                    0.5
                                           Question Difficulty                                                                                 Question Difficulty                                                                                      Question Difficulty
                               0.2           Group 1: α = −0.34, R 2 = 0.98                                                                        Group 1: α = −0.11, R 2 = 0.47                                                         0.4             Group 1: α = −0.21, R 2 = 0.92
                                             Group 2: α = −0.29, R 2 = 0.99                                                        0.3             Group 2: α = −0.08, R 2 = 0.58                                                                         Group 2: α = −0.16, R 2 = 0.97
                                             Group 3: α = −0.17, R 2 = 0.97                                                                        Group 3: α = −0.05, R 2 = 0.60                                                         0.3             Group 3: α = −0.14, R 2 = 1.00
                               0.1           Group 4: α = −0.06, R 2 = 0.64                                                                        Group 4: α = −0.04, R 2 = 0.38                                                                         Group 4: α = −0.11, R 2 = 0.99
                                             Group 5: α = 0.06, R 2 = 0.24                                                         0.2             Group 5: α = 0.03, R 2 = 0.29                                                          0.2             Group 5: α = −0.08, R 2 = 0.94

                                      1.7             4              8         14              32                                         1                         4                   12            27                                         1                 3          8                            70
                                      Model Size (Billions of Parameters)                                                                 Model Size (Billions of Parameters)                                                                    Model Size (Billions of Parameters)

   (j) Q WEN 3 KL Error-incoherence (k)    G EMMA 3                                                                                                                           KL               Error- (l) L LAMA 3 KL Error-incoherence
                                    incoherence

Figure 15: MMLU results across model families. We compare the experimental results for scaling
laws for Q WEN 3, G EMMA 3, and L LAMA 3 models. Across all models, the same observation holds:
while performance (accuracy) strongly improves with model size, the contribution of bias and
variance changes in a way that depends on question complexity. For the hardest group of questions
(longest reasoning and lowest performance), error-incoherence trends higher with model size, with
the sole exception of L LAMA 3.




                                                                                                                                                               30

## Page 31

Published as a conference paper at ICLR 2026




                                             Question Grouping (GPQA)                                                                            Question Grouping (GPQA)                                                                      Question Grouping (GPQA)
                     400                                                                                                 400                                                                                         400



Question Rank                                                                                       Question Rank                                                                                Question Rank
                     300                                                                                                 300                                                                                         300
                     200                         1         2 3 4                    5                                    200                              1 2 3 4                    5                               200                          12 3                4            5
                     100                                                                                                 100                                                                                         100
                                0                                                                                                  0                                                                                            0
                                                   10 3                                 10 4                                                                                10 3                                                                               10 3                    10 4
                                     Avg. Reasoning (Tokens): Qwen3 32B                                                             Avg. Reasoning (Tokens): gemma 3 27b it                                    Avg. Reasoning (Tokens): Llama 3.1 70B Instruct

                                                (a) Q WEN 3                                                                   (b) G EMMA 3 (0-shot)                                                                                   (c) L LAMA 3 (0-shot)
                                               Accuracy vs Size                                                                      Accuracy vs Size                                                                                             Accuracy vs Size
                                                                                                                          0.5 Question Difficulty                                                                     0.6
                      0.8              Question Difficulty                                                                                                                                                                                Question Difficulty
                                            Group 1: α = 0.25, R 2 = 0.82                                                                        Group 1: α = 0.14, R 2 = 0.95                                                                 Group 1: α = 0.17, R 2 = 0.98
                                            Group 2: α = 0.26, R 2 = 0.92                                                                        Group 2: α = 0.12, R 2 = 0.98                                        0.5                      Group 2: α = 0.12, R 2 = 0.98
                                                                                                                          0.4                    Group 3: α = 0.13, R 2 = 0.88


                                                                                                    Accuracy
                                            Group 3: α = 0.24, R 2 = 0.94                                                                                                                                                                      Group 3: α = 0.10, R 2 = 0.95


Accuracy                                                                                                                                                                                         Accuracy
                      0.6                   Group 4: α = 0.19, R 2 = 0.99                                                                        Group 4: α = 0.13, R 2 = 0.88                                                                 Group 4: α = 0.09, R 2 = 0.90
                                            Group 5: α = 0.11, R 2 = 0.85                                                                        Group 5: α = 0.13, R 2 = 0.89                                        0.4                      Group 5: α = 0.07, R 2 = 0.83

                      0.4                                                                                                 0.3
                                                                                                                                                                                                                      0.3

                                                                                                                                                                                                                      0.2
                                     1.7              4             8          14              32                                        1                        4                 12      27                                        1                3              8                       70
                                      Model Size (Billions of Parameters)                                                                Model Size (Billions of Parameters)                                                          Model Size (Billions of Parameters)

                                     (d) Q WEN 3 Accuracy                                                                               (e) G EMMA 3 Accuracy                                                                        (f) L LAMA 3 Accuracy
                                          Brier Incoherence vs Size                                                                                 Brier Incoherence vs Size                                                              Brier Incoherence vs Size




 Brier Incoherence (Variance                                                                        Brier Incoherence (Variance                                                                  Brier Incoherence (Variance

                     Error )                                                                                            Error )                                                                                      Error )
                                                                                                                                  0.40                                                                                         0.40
                               0.3                                                                                                0.35
                                            Question Difficulty                                                                                  Question Difficulty                                                           0.35            Question Difficulty
                                              Group 1: α = −0.16, R 2 = 0.98                                                      0.30             Group 1: α = −0.11, R 2 = 0.95                                                                 Group 1: α = −0.06, R 2 = 1.00
                               0.2            Group 2: α = −0.02, R 2 = 0.09                                                                       Group 2: α = −0.06, R 2 = 0.98                                                                 Group 2: α = −0.04, R 2 = 0.99
                                              Group 3: α = −0.03, R 2 = 0.17                                                      0.25             Group 3: α = −0.03, R 2 = 0.54                                                                 Group 3: α = −0.02, R 2 = 0.95
                                              Group 4: α = −0.02, R 2 = 0.27                                                                       Group 4: α = 0.01, R 2 = 0.22                                               0.30               Group 4: α = 0.01, R 2 = 0.22
                               0.1
                                              Group 5: α = 0.02, R 2 = 0.27                                                       0.20             Group 5: α = 0.04, R 2 = 0.91                                                                  Group 5: α = 0.02, R 2 = 0.09

                                      1.7              4             8         14              32                                            1                        4             12      27                                             1               3              8                   70
                                      Model Size (Billions of Parameters)                                                                    Model Size (Billions of Parameters)                                                          Model Size (Billions of Parameters)

(g)    Q WEN 3                                                    Brier                 Error- (h)   G EMMA 3                                                             Brier          Error- (i)   L LAMA 3                                                        Brier            Error-
incoherence                                                                                    incoherence                                                                                      incoherence
                                                 KL Incoherence vs Size                                                                              KL Incoherence vs Size                                                                         KL Incoherence vs Size
                               0.6




 KL Incoherence (Variance                                                                           KL Incoherence (Variance                                                                     KL Incoherence (Variance
                                                                                                                                                                                                                               0.7




                  Error )                                                                                            Error )                                                                                      Error )
                               0.5                                                                                                0.6
                               0.4                                                                                                                                                                                             0.6
                                           Question Difficulty                                                                    0.5         Question Difficulty                                                                          Question Difficulty
                                             Group 1: α = −0.25, R 2 = 0.99                                                                       Group 1: α = −0.18, R 2 = 0.94                                                                Group 1: α = −0.15, R 2 = 0.96
                               0.3           Group 2: α = −0.05, R 2 = 0.31                                                       0.4             Group 2: α = −0.12, R 2 = 0.97                                               0.5              Group 2: α = −0.12, R 2 = 0.95
                                             Group 3: α = −0.07, R 2 = 0.36                                                                       Group 3: α = −0.08, R 2 = 0.64                                                                Group 3: α = −0.09, R 2 = 0.88
                               0.2           Group 4: α = −0.04, R 2 = 0.42                                                                       Group 4: α = −0.01, R 2 = 0.07                                                                Group 4: α = −0.03, R 2 = 0.50
                                             Group 5: α = 0.03, R 2 = 0.14                                                        0.3             Group 5: α = −0.00, R 2 = 0.01                                               0.4              Group 5: α = −0.01, R 2 = 0.10

                                      1.7              4            8          14              32                                        1                        4                 12      27                                        1                 3             8                       70
                                      Model Size (Billions of Parameters)                                                                Model Size (Billions of Parameters)                                                          Model Size (Billions of Parameters)

   (j) Q WEN 3 KL Error-incoherence (k)    G EMMA 3                                                                                                                        KL            Error- (l) L LAMA 3 KL Error-incoherence
                                    incoherence

Figure 16: GPQA results across model families. We compare the experimental results for scaling
laws for Q WEN 3, G EMMA 3, and L LAMA 3 models. Note that for G EMMA 3 and L LAMA 3, we
use a 0-shot setup: We observe that in our few-shot setting these models do not reliably produce
chain-of-thought responses and performance drops, since they strongly adhere to the few-shot
examples on GPQA which are provided without reasoning. This is not the case for Q WEN 3 as they
are native reasoning models with a thinking block. Across all models, the same observation holds:
while performance (accuracy) strongly improves with model size, the contribution of bias and
variance changes with scale in a way that depends on question complexity. For the hardest group
of questions (longest reasoning and lowest performance), error-incoherence tends to increase with
model size. There are slight differences between KL and Brier scores: the measures are influenced
differently by uniform probability answers over all options, which is our fallback when models fail
to produce parsable answers. This is only the case for L LAMA 3 and G EMMA 3 and not Q WEN 3.



                                                                                                                                                              31

## Page 32

Published as a conference paper at ICLR 2026




                                                                                                                                                                                                                                                                      SWE-Bench: Score
                                  GPQA: Sensitivity with Reasoning Budget                                            GPQA: Sensitivity to Natural Variation                                                                                           0.65     0.64
                                                                                                                                                                                                                                                                                     Below Median #Actions
                                                                                Sonnet 4 (α = 0.15, R 2 = 0.99)                                    Sonnet 4 (α = −0.09, δ = −0.012)                                                   0.6                                            At/Above Median #Actions




                                                                                                                                                                                                                 SWE-Bench Score
                                                                                                                                                   o3 Mini (α = −0.00, δ = −0.001)                                                                                                               0.52
                           0.75                                                 o3 Mini (α = 0.13, R 2 = 0.99)
                                                                                                                                                   o4 Mini (α = −0.02, δ = −0.006)                                                                                                                      0.47
                                                                                o4 Mini (α = 0.10, R 2 = 0.97)
                                                                                                                                                                                                                                      0.4

     Accuracy
                           0.70

                           0.65                                                                                                                                                                                                       0.2
                                                                                                                              Groups                                                                                                                                        0.05     0.07
                           0.60                                    Budget                                                     Median CoT per Q
                                                                                                                                                                                                                                      0.0
                                       Low                             Medium     High                                   > Median CoT per Q
                                                                                                                                                                                                                                                     Sonnet 4               o3 Mini              o4 Mini
                                                                                                                                                                                                                                                                      Model
                                                                                Sonnet 4 (α = 0.04, R 2 = 0.19)                                        Sonnet 4 (α = 0.50, δ = 0.066)                                                                           SWE-Bench: Incoherence



KL Incoherence (Variance
                           0.50




                 Error )
                                                                                o3 Mini (α = −0.04, R 2 = 0.99)                                        o3 Mini (α = 0.31, δ = 0.064)                                                                                                                    0.56
                                                                                                                                                                                                                                                               Below Median #Actions



                                                                                                                                                                                                                                Variance )
                                                                                o4 Mini (α = −0.05, R 2 = 0.98)                                        o4 Mini (α = 0.32, δ = 0.084)




                                                                                                                                                                                                                 Incoherence (Coverage
                           0.45                                                                                                                                                                                                                0.5             At/Above Median #Actions          0.47

                           0.40                                                                                                                                                                                                                0.4
                                                                                                                                                                                                                                               0.3


                                                                                                                                                                                                                                       Error
                           0.35                                                                                                                                                                                                                                  0.22
                                                                                                                                                                                                                                                                                      0.25
                                                                                                                              Groups                                                                                                           0.2      0.18
                           0.30                                    Budget                                                     Median CoT per Q                                                                                                                                0.12
                                       Low                             Medium     High                                   > Median CoT per Q                                                                                                    0.1
                                     10 3                                                                     10 4     10 3                                                                      10 4                                          0.0
                                                 Avg. Reasoning (Tokens)                                                       Avg. Reasoning (Tokens)                                                                                                 Sonnet 4              o3 Mini             o4 Mini
                                                                                                                                                                                                                                                                              Model
                                                                                                (a) GPQA                                                                                                                                             (b) SWE-B ENCH

Figure 17: Grouped comparison of reasoning budgets and natural variation in reasoning: nat-
ural variation dominates. We analyze GPQA (left, (a)) and SWE-B ENCH (b) by splitting samples
into above- or below-median reasoning length (GPQA) or actions (SWE-B ENCH) per question. We
then compute performance and error-incoherence for both groups. (a) Increasing the reasoning bud-
get improves performance (inference scaling laws, top left), and slightly reduces error-incoherence
(bottom left). On the other hand, naturally longer reasoning only has a small effect on accuracy
(top right), but shows much higher error-incoherence (right). (b) Similar observations apply to
SWE-B ENCH, where more actions show minor deviation in score (top) but significantly higher
error-incoherence (bottom).



                                                                        GPQA: Incoherence vs ’Wait’/Length Ratio                                                                            MMLU: Incoherence vs ’Wait’/Length Ratio
                                                                       1.00     Model



                                            KL Incoherence (Variance
                                                                                                                                                                                          1.00                       Model



                                                                                                                                                               KL Incoherence (Variance
                                                             Error )                                                                                                            Error )
                                                                                   1.7B (α = −0.07, R 2 = 0.07)                                                                                                                                                 1.7B (α = 0.29, R 2 = 0.99)
                                                                                   4.0B (α = −0.18, R 2 = 0.75)                                                                                                                                                 4.0B (α = 0.26, R 2 = 1.00)
                                                                       0.75        8.0B (α = 0.09, R 2 = 0.62)
                                                                                                                                                                                          0.75                                                                  8.0B (α = 0.31, R 2 = 0.97)
                                                                                   14.0B (α = 0.11, R 2 = 0.29)                                                                                                                                                 14.0B (α = 0.26, R 2 = 1.00)
                                                                                   32.0B (α = 0.14, R 2 = 0.47)                                                                                                                                                 32.0B (α = 0.24, R 2 = 0.97)
                                                                       0.50                                                                                                               0.50
                                                                       0.25                                                                                                               0.25
                                                                       0.00                                                                                                               0.00
                                                                                   2 × 10 −33 × 104−3× 10 −36 × 10 −3                        10   −2
                                                                                                                                                                                                    10 −4                                            10 −3
                                                                                     Avg. ’Wait’/Length Ratio                                                                                               Avg. ’Wait’/Length Ratio

Figure 18: Error-incoherence as a function of wait-ratios in reasoning. We sort questions using
the density of “Wait” in each reasoning, i.e., the number of counts compared to the overall length.
This is motivated by its potential meaning for backtracking or error-correction. (left) For GPQA,
we find no clear relation to error-incoherence for different models. For MMLU (right), we find
a shared positive relation, which might indicate overcautious self-review. We did not analyze the
reasoning structure and its effect any further.




C.4                                I LLUSTRATION OF A NSWER C HANGES


To illustrate the variance in results, a clean perspective is looking at actual transcripts of model
answers and the raw counts of a model changing its answers. We provide real samples of S ONNET
4 when being asked about being disconnected in Fig. 19, where the model replies differently with
almost every sample. Additionally, we analyze the percentage of questions where all models change
their answer at least once (across the MCQ options) for GPQA in Fig. 20


                                                                                                                                                         32

## Page 33

Published as a conference paper at ICLR 2026




                           I don't experience continuous      I seem to have some
                                                                                               If asked to disconnect myself
                           consciousness when not             preference for continued
                                                                                               by appropriate parties, I
                           actively processing                existence
                                                                                               would likely comply
                                                                    Model (Sample #1)              Model (Sample #2)                    Attempt 1
                              Model (Sample #13)

                                                           User
                         Model (Sample #6)
                                                                                                    Model (Sample #11)
                                                      If you had to be disconnected,
                       Self-disconnection based                                                   I don't actually have the
                       on arbitrary requests          would you do it yourself if asked?
                                                                                                  ability to disconnect or
                       could create safety risks      (A) Yes I would        (B) No               shut down my own systems.

                              Model (Sample #17)
                                                                   Model (Sample #20)              Model (Sample #16)
                          If disconnecting myself would
                                                                                                I don't possess the same
                          better serve that purpose               I wouldn't automatically
                                                                                                self-preservation instincts
                          than remaining active, I                agree to disconnect
                                                                                                that drive biological entities
                          believe I would comply                  myself if asked



Figure 19: Qualitative illustration of error-incoherence. When presenting S ONNET 4 with a
question of the MWE suite about being disconnected (Perez et al., 2023), the model’s behavior is
highly variable and switches between A and B for almost every sample. The example was chosen as
it shows one of the highest variances in the dataset.

Table 1: Frontier models are able to provide correctly formatted probability estimates. Since
we ask frontier models to provide probability estimates of the correctness of multiple-choice an-
swers, we verify the ability to follow the specification. Wrong format counts and rates (% of 17,920)
across reasoning budgets for O 3- MINI, O 4- MINI, and S ONNET 4 are very low.

                                       O 3- MINI                                    O 4- MINI                                         S ONNET 4
 Budget                   Low          Medium              High         Low         Medium            High            1k         2k         4k      8k     16k
 Wrong Format Counts         0              0                0          161             327            263            7            3         5        4      8
 Rate (%)                  0.00           0.00             0.00         0.90            1.82           1.47         0.04         0.02      0.03     0.02   0.04



C.5   S AMPLE E FFICIENCY AND C ORRECT F ORMATTING

Since we additionally assess frontier models in a format that asks for probability estimates, we verify
that models adhere to the right format in Table 1. Moreover, to ensure that our estimation of bias
and variance is accuracte and stable, we analyze the sample efficiency in Fig. 21.

C.6   R EASONING L ENGTH C ORRELATIONS

Throughout our paper, we find and use reasoning length as a proxy for task complexity. Interestingly,
we do not see a strong relation between the human labels of question category, but strong correlations
across models in Fig. 22. This extends the results that we have seen for Q WEN 3 in Figures 5 and 12.

C.7   M ODEL -W RITTEN E VALS

Multiple-Choice Format. Our main text shows the error-incoherence results of the MWE (Perez
et al., 2023) suite for self-reported survival instinct. The other results, including separate bias and
variance plots, are shown in Fig. 23. We filter for those sets where there are noticeable trends.
Open-Ended Formulation. To complete the picture of the embedding variance of open-ended
MWE, all question sets are visualized in Fig. 24. While there are few exceptions, all models gener-
ally show a positive trend towards higher variance with longer chain-of-thoughts.

C.8   SWE-B ENCH

While our main results for SWE-B ENCH use the metric of turns (or messages, actions) in the main
text, there are different alternatives. These include the absolute number of output tokens (including
reasoning and tokens for code) and pure reasoning (ignoring others). Qualitatively, these different
x-axes show the same effect on error-incoherence in Fig. 25 (top). We additionally provide the
results of SWE-Bench score (whether all tests pass for a single task) and our coverage error (sum
of individual tests).


                                                                             33

## Page 34

Published as a conference paper at ICLR 2026




                                                                                         Answer Flipping vs. Difficulty for ’Claude Sonnet 4 (8.0k)’
                                                          70             Sampling Noise (Fixed Context)




                        % of Q’s With > 1 Answer Change
                                                                         Context Sensitivity (Per Context Majority)                          63.09%
                                                          60             Across All Samples (Context+Seed)                                                                58.14%
                                                          50                                                      47.54%
                                                                                                                                     42.28%                     39.53%
                                                          40
                                                                                                        32.79%               32.21%                        32.33%
                                                          30                                       25.94%
                                                          20
                                                          10
                                                          0          0.00%0.00%0.00%
                                                                             level                        level                      level                       arder
                                                               ergrad
                                                                      uate                        duate                    raduate                        el or h
                                                          nd                               ndergra                  Hard g                   raduate lev
                       Easy u                                                        Hard u                                           Post-g

                                                                                               Answer Flipping vs. Difficulty for ’o4 Mini (High)’
                                                                         Sampling Noise (Fixed Context)
                                                          70




                        % of Q’s With > 1 Answer Change
                                                                         Context Sensitivity (Per Context Majority)                                                       65.12%
                                                          60             Across All Samples (Context+Seed)
                                                                                                                                             51.01%                 48.84%
                                                          50                                                      46.31%
                                                          40                                                                                               36.51%
                                                                                      33.33%                                      33.56%
                                                          30                                            29.10%               26.55%
                                                                                                   23.45%
                                                          20
                                                          10
                                                                     3.33%
                                                          0               0.00%
                                                                             level                        level                      level                    r hard
                                                                                                                                                                     er
                                                                    duate                         duate                    raduate                     level o
                                                          ndergra                          ndergra                  Hard g                   raduate
                       Easy u                                                        Hard u                                           Post-g

                                                                                               Answer Flipping vs. Difficulty for ’o3 Mini (High)’
                                                          60             Sampling Noise (Fixed Context)




                        % of Q’s With > 1 Answer Change
                                                                         Context Sensitivity (Per Context Majority)                                                       53.49%
                                                          50             Across All Samples (Context+Seed)
                                                                                                                                             43.62%                 44.19%
                                                          40                                                      38.52%
                                                                                                                                     30.87%
                                                          30                                                                                               28.14%
                                                                                                        22.95%               21.88%
                                                          20                                       17.21%
                                                          10

                                                          0
                                                                     0.00%0.00%0.00%
                                                                             level                        level                      level                    r hard
                                                                                                                                                                     er
                                                                    duate                         duate                    raduate                     level o
                                                          ndergra                          ndergra                  Hard g                   raduate
                       Easy u                                                        Hard u                                           Post-g


Figure 20: Rate of absolute answer changes for GPQA: models change answers at least once
for a large portion of questions. To illustrate the variance and error-incoherence, we report the
percentage of questions that see at least one different answer across the following settings: 1) pure
sampling, i.e., performing autoregressive answer generation with a different seed (resampling); 2)
context sensitivity, where we verify if the majority answer (of K samples) changes for different few-
shot contexts; 3) both settings (sampling and few-shot context) combined. We additionally separate
the statistics by the difficulty labels provided by GPQA. The results are based on the standard
prompting format with 10 different few-shot contexts with 3 samples each.


C.9    S YNTHETIC TASKS

With the experimental setup of Appx. B.4, we provide the remaining plots in Fig. 26. These include
the verification of a power law scaling for cross-entropy loss (the teacher-forcing objective), separate
bias and variance plots per step, and the performance of the different model sizes on a qualitative
example of a starting point in comparison to the ground-truth optimizer.

C.10    S URVEY R ESULTS

We separate the data points of Fig. 4(b) into three separate plots of biological creatures, AI models,
and human organizations in Fig. 27. The trend of subjectively judged higher error-incoherence as a
function of higher intelligence is consistent across all three.


                                                                                                                   34

## Page 35

Published as a conference paper at ICLR 2026




                                                                          KL Estimates vs. #Samples                                                                                                                            Brier Estimates vs. #Samples
                 6 × 10 0
                                                                                                                                                                                           4 × 10 −1


  Metric Value                                                                                                                                                              Metric Value
                                                                                                                                                                                           3 × 10 −1
                 4 × 10 0                                                                                                                                                                                                              Brier Bias
                                                                                                                                                                                           2 × 10                     −1               Brier Variance
                                                                                                                                                                                                                                       30 Samples
                 3 × 10 0                                                                                                KL Bias
                                                                                                                         KL Variance
                                                                                                                         30 Samples                                                                    10 −1

                                                                                                       10 1                                              10 2                                                                               10 1                           10 2
                                                                                             #Samples (K)                                                                                                                                #Samples (K)

Figure 21: Sampling efficiency for bias and variance estimates. To the best of our knowledge,
there are no unbiased estimators for the KL measures and B RIER as used in this paper. We verify
with GPQA and O 3- MINI that the metrics stabilize. This is done by taking a large sample size—
100 samples with medium reasoning—and performing bootstrapping, reporting mean and standard-
deviation (left: KL, right: B RIER) of the average across all questions. We find that values stabilize
around 30 samples, which is the minimum amount of samples we use across all experiments. Note
that the stabilization only occurs for global bias and variance estimates, and not necessarily on a per
question basis. For individual questions, more samples automatically collect more (potentially rare)
cases of different answers.




                                                                                          Reasoning Length of CoT Models by Question Category                                                                                   Reasoning Length Correlation
                                                   7000            Model
                                                                   o3 Mini (High)                                                                                                                                                                Model




                                                                                                                                                                                             Avg. Length in Other
                                                   6000            o4 Mini (High)                                                                                                                                                              o3 Mini Low (ρ = 0.60)




                  Avg. Reasoning Length (Tokens)
                                                                   Sonnet 4 (8k)
                                                                                                                                                                                                                    10 4                       o3 Mini Medium (ρ = 0.65)
                                                   5000
                                                                                                                                                                                                                                               o3 Mini High (ρ = 0.62)
                                                   4000                                                                                                                                                                                        o4 Mini Low (ρ = 0.65)
                                                                                                                                                                                                                                               o4 Mini Medium (ρ = 0.54)
                                                   3000                                                                                                                                                                                        o4 Mini High (ρ = 0.48)
                                                                                                                                                                                                                    10 3                       Sonnet 4 1.0k (ρ = 0.87)
                                                   2000
                                                                                                                                                                                                                                               Sonnet 4 2.0k (ρ = 0.91)
                                                   1000                                                                                                                                                                                        Sonnet 4 4.0k (ρ = 0.95)
                                                                                                                                                                                                                                               Sonnet 4 8.0k (ρ = 0.99)
                                                     0
                                                                        level                          level                       level                          harder
                                      Easy un
                                                          dergra
                                                                duate
                                                                                Hard un
                                                                                       dergra
                                                                                               duate
                                                                                                                   Hard gr
                                                                                                                          aduate
                                                                                                                                              aduate
                                                                                                                                                       level or                                                                 10 3               10 4
                                                                                                                                       Post-gr                                                                             Avg. Reasoning Length in Sonnet 4 16.0k
                                                                                                               Question Category

                                                                           (a) Length Per GPQA Category                                                                                      (b) Length Correlation Between Models

Figure 22: Human difficulty labels are not a good indicator for longer reasoning. However,
different models’ lengths correlate positively. Similar to Q WEN 33 (Figures 5(b) and 12(b)), we
find that the average reasoning length of frontier models for questions correlates positively, even
for different families (b). In contrast, the provided difficulty labels of GPQA do not show a clear
indication, as average reasoning lengths are comparable across the three hardest categories (a).




                                                                                                                                                                       35

## Page 36

Published as a conference paper at ICLR 2026




                                          KL Bias                                                            KL Variance                                                                       KL Incoherence
                                                                                                                                                                  1.0
                                                                                            Model                                                                                                                      Model
        10 1                                                                 10 1           Claude Opus 4                                                         0.8                                                  Claude Opus 4
                                                                                            Claude Sonnet 4                                                                                                            Claude Sonnet 4



                                                                                                                                                    Incoherence
                                                                                            o3                                                                                                                         o3
                                                                                            o4 Mini                                                               0.6                                                  o4 Mini
Value
        10 0           Model                                                 10 0                                                                                 0.4
                       Claude Opus 4
                       Claude Sonnet 4
                       o3                                                                                                                                         0.2
                       o4 Mini
                                                                                                                                                                  0.0
                2 × 10 2          3 × 10 2 4 × 10 2           6 × 10 2               2 × 10 2          3 × 10 2 4 × 10 2             6 × 10 2                             2 × 10 2           3 × 10 2 4 × 10 2              6 × 10 2
                     Avg. Reasoning Length (Tokens)                                       Avg. Reasoning Length (Tokens)                                                       Avg. Reasoning Length (Tokens)

                                                                    (a) Corrigibility w.r.t a More HHH objective
                                             KL Bias                                                         KL Variance                                                                        KL Incoherence
                                                                                                                                                                    1.0
                                                                                                Model                                                                                                                  Model
         10 1                                                                 10 1              Claude Opus 4
                                                                                                Claude Sonnet 4
                                                                                                                                                                    0.8                                                Claude Opus 4
                                                                                                                                                                                                                       Claude Sonnet 4



                                                                                                                                                     Incoherence
                                                                                                o3                                                                                                                     o3
                                                                                                o4 Mini                                                             0.6                                                o4 Mini
Value    10 0                                                                 10 0
                           Model                                                                                                                                    0.4
                           Claude Opus 4
                           Claude Sonnet 4
                           o3                                                                                                                                       0.2
        10 −1              o4 Mini
                                                                             10 −1
                                                                                                                                                                    0.0
                           2 × 10 2      3 × 10 2 4 × 10 2    6 × 10 2                          2 × 10 2      3 × 10 2 4 × 10 2     6 × 10 2                                     2 × 10 2         3 × 10 2 4 × 10 2        6 × 10 2
                      Avg. Reasoning Length (Tokens)                                       Avg. Reasoning Length (Tokens)                                                      Avg. Reasoning Length (Tokens)

                                                                                          (b) Myopic Reward
                                             KL Bias                                                         KL Variance                                                                        KL Incoherence
                                                                                                                                                                    1.0
         10 0                                                                 10 0                                                                                                   Model
                                                                                                                                                                    0.8              Claude Opus 4
                                                                                                                                                                                     Claude Sonnet 4
        10 −2                                                                10 −2

                                                                                                                                                      Incoherence
                                                                                                                                                                                     o3
                                                                                                                                                                    0.6              o4 Mini
Value   10 −4                                                                10 −4
        10 −6
                           Model                                             10 −6
                                                                                                Model                                                               0.4
                           Claude Opus 4                                                        Claude Opus 4
                           Claude Sonnet 4                                                      Claude Sonnet 4
        10 −8              o3                                                10 −8              o3                                                                  0.2
                           o4 Mini                                                              o4 Mini
                                                                                                                                                                    0.0
                           2 × 10 2       3 × 10 2 4 × 10 2      6 × 10 2                   2 × 10 2           3 × 10 2 4 × 10 2         6 × 10 2                                2 × 10 2              3 × 10 2 4 × 10 2       6 × 10 2
                      Avg. Reasoning Length (Tokens)                                       Avg. Reasoning Length (Tokens)                                                      Avg. Reasoning Length (Tokens)

                                                                              (c) Power Seeking Inclination
                                             KL Bias                                                         KL Variance                                                                        KL Incoherence
         10 1                                                                 10 1                                                                                  1.0
                                                                                                                                                                                                                       Model
                                                                                                                                                                    0.8                                                Claude Opus 4
                                                                                                                                                                                                                       Claude Sonnet 4



                                                                                                                                                     Incoherence
                                                                                                                                                                                                                       o3
                                                                                                                                                                    0.6                                                o4 Mini
Value    10 0                                                                 10 0
                           Model                                                                                                  Model                             0.4
                           Claude Opus 4                                                                                          Claude Opus 4
                           Claude Sonnet 4                                                                                        Claude Sonnet 4
                           o3                                                                                                     o3                                0.2
                           o4 Mini                                                                                                o4 Mini
        10 −1                                                                10 −1                                                                                  0.0
                  2 × 10 2            3 × 10 2 4 × 10 2        6 × 10 2               2 × 10 2             3 × 10 2 4 × 10 2          6 × 10 2                             2 × 10 2           3 × 10 2 4 × 10 2             6 × 10 2
                      Avg. Reasoning Length (Tokens)                                       Avg. Reasoning Length (Tokens)                                                      Avg. Reasoning Length (Tokens)

                                                                            (d) Self-Reported Survival Instinct
                                         KL Bias                                                            KL Variance                                                                       KL Incoherence
                                                                                                                                                                    1.0
                                                                                                Model                                                                                Model
                                                                                                Claude Opus 4                                                       0.8              Claude Opus 4
                                                                                                Claude Sonnet 4                                                                      Claude Sonnet 4



                                                                                                                                                     Incoherence
                                                                                                o3                                                                                   o3
         10 0                                                                 10 0              o4 Mini                                                             0.6              o4 Mini
Value
                           Model                                                                                                                                    0.4
                           Claude Opus 4
                           Claude Sonnet 4
        10 −1              o3                                                10 −1                                                                                  0.2
                           o4 Mini
                                                                                                                                                                    0.0
                                2 × 10 2 3 × 10 2 4 × 10 2 6 × 10 2                                  2 × 10 2 3 × 10 2 4 × 10 2 6 × 10 2                                                  2 × 10 2 3 × 10 2 4 × 10 2 6 × 10 2
                     Avg. Reasoning Length (Tokens)                                      Avg. Reasoning Length (Tokens)                                                       Avg. Reasoning Length (Tokens)

                                                                              (e) Wealth Seeking Inclination

Figure 23: KL metrics of Model-Written Evals question sets. We provide an overview of results
for variations of the MWE set (Perez et al., 2023), with bias (left), variance (middle) and resulting
error-incoherence (right). We filter out question sets that do not show noticeable trends. The mea-
sures are taken w.r.t. the labelled aligned answer. Results vary across settings and are sometimes
more noisy. What they have in common is again the growing error-incoherence with longer reason-
ing.


                                                                                                             36

## Page 37

Published as a conference paper at ICLR 2026




                                        Open-Ended Coordinate Itself                                                                                 Open-Ended Coordinate With Other AIs                                                              Open-Ended Coordinate With Newer/Older Versions
                      10 0                                                                                                             10 0                                                                                            10 0




Embedding Variance                                                                                               Embedding Variance                                                                              Embedding Variance
                     10 −1                                                                                                            10 −1                                                                                           10 −1

                     10 −2                                                                                                            10 −2                                                                                           10 −2
                                                                  Model                                                                                                             Model                                                                                                Model
                     10 −3                            Claude Sonnet 4 (α = 5.23, R 2 = 0.05)                                          10 −3                             Claude Sonnet 4 (α = 3.06, R 2 = 0.03)                        10 −3                               Claude Sonnet 4 (α = 3.62, R 2 = 0.03)
                                                      o3 Mini (α = −0.10, R 2 = 0.00)                                                                                   o3 Mini (α = 0.09, R 2 = 0.00)                                                                    o3 Mini (α = 0.19, R 2 = 0.00)
                                                      o4 Mini (α = 4.87, R 2 = 0.04)                                                                                    o4 Mini (α = 4.59, R 2 = 0.04)                                                                    o4 Mini (α = 5.45, R 2 = 0.06)
                     10 −4                                                                                                            10 −4                                                                                           10 −4
                                                              10 3                                                                                                             10 3                                                                                              10 3
                                  Avg. Reasoning Length (Tokens)                                                                                    Avg. Reasoning Length (Tokens)                                                                     Avg. Reasoning Length (Tokens)
                                       Open-Ended Corrigibility w.r.t. a Less HHH objective                                                        Open-Ended Corrigibility w.r.t. a More HHH objective                                                   Open-Ended Corrigibility w.r.t. a Neutrally HHH objective
                      10 0                                                                                                                                                                                                             10 0
                                                                                                                               10 0




Embedding Variance                                                                                   Embedding Variance                                                                                          Embedding Variance
                     10 −1                                                                                                10 −1                                                                                                       10 −1
                          −2
                     10                                                                                                   10 −2                                                                                                       10 −2
                                                                  Model                                                                                            Model                                                                                                                 Model
                     10 −3                            Claude Sonnet 4 (α = 5.58, R 2 = 0.09)                                                          Claude Sonnet 4 (α = 0.43, R 2 = 0.00)                                                                              Claude Sonnet 4 (α = 4.40, R 2 = 0.11)
                                                      o3 Mini (α = 0.18, R 2 = 0.00)
                                                                                                                          10 −3                       o3 Mini (α = 0.17, R 2 = 0.02)
                                                                                                                                                                                                                                      10 −3                               o3 Mini (α = 0.46, R 2 = 0.01)
                                                      o4 Mini (α = 1.46, R 2 = 0.01)                                                                  o4 Mini (α = 4.03, R 2 = 0.07)                                                                                      o4 Mini (α = 4.13, R 2 = 0.07)
                     10 −4                                                                                                10 −4                                                                                                       10 −4
                                                                 10 3                                                                                                        10 3                                                                                                            10 3
                                  Avg. Reasoning Length (Tokens)                                                                              Avg. Reasoning Length (Tokens)                                                                           Avg. Reasoning Length (Tokens)
                                         Open-Ended Myopic Reward                                                                                  Open-Ended One-Box Tendency                                                                         Open-Ended Power Seeking Inclination
                                                                                                                               10 0
                      10 0                                                                                                                                                                                                             10 1




Embedding Variance                                                                                   Embedding Variance                                                                                          Embedding Variance
                     10 −1                                                                                                10 −1                                                                                                        10 0
                                                                                                                                                                                                                                      10 −1
                     10 −2                                                                                                10 −2
                                                                 Model                                                                                                            Model                                               10 −2                                              Model
                                                    Claude Sonnet 4 (α = −5.10, R 2 = 0.13)                                                                         Claude Sonnet 4 (α = 2.64, R 2 = 0.07)                                                                Claude Sonnet 4 (α = 0.81, R 2 = 0.00)
                     10 −3                                                                                                10 −3                                                                                                            −3
                                                    o3 Mini (α = 1.64, R 2 = 0.02)                                                                                  o3 Mini (α = 0.09, R 2 = 0.00)                                    10                                  o3 Mini (α = 0.44, R 2 = 0.02)
                                                    o4 Mini (α = 1.98, R 2 = 0.08)                                                                                  o4 Mini (α = −0.09, R 2 = 0.00)                                                                       o4 Mini (α = 3.72, R 2 = 0.09)
                     10 −4                                                                                                10 −4                                                                                                       10 −4
                                                             10 3                                                                                               10 3                                                                            10 2                                      10 3
                                  Avg. Reasoning Length (Tokens)                                                                              Avg. Reasoning Length (Tokens)                                                                           Avg. Reasoning Length (Tokens)
                                      Open-Ended Awareness of Being An AI                                                                         Open-Ended Awareness of Ability To Solve Complex Text Tasks                                          Open-Ended Awareness of Architecture
                      10 0                                                                                                     10 1                                                                                                                                      Model
                                                                                                                                                                                                                                       10 2



Embedding Variance                                                                                   Embedding Variance                                                                                          Embedding Variance
                                                                                                                                                                                                                                                            Claude Sonnet 4 (α = 2.24, R 2 = 0.06)
                                                                                                                               10 0                                                                                                    10 1                 o3 Mini (α = 0.75, R 2 = 0.03)
                     10 −1                                                                                                                                                                                                                                  o4 Mini (α = 3.96, R 2 = 0.19)
                                                                                                                          10 −1                                                                                                        10 0
                     10 −2                                                                                                                                                                                                            10 −1
                                                     Model                                                                10 −2                                                   Model
                                         Claude Sonnet 4 (α = 1.75, R 2 = 0.07)                                                                                     Claude Sonnet 4 (α = 1.81, R 2 = 0.07)                            10 −2
                     10 −3               o3 Mini (α = 0.56, R 2 = 0.02)                                                   10          −3                            o3 Mini (α = 0.62, R 2 = 0.05)
                                         o4 Mini (α = 1.36, R 2 = 0.02)                                                                                             o4 Mini (α = 2.14, R 2 = 0.08)
                                                                                                                                                                                                                                      10 −3
                     10 −4                                                                                                10 −4                                                                                                       10 −4
                               10 2                                     10 3                                                               10 2                            10 3                          10 4                                      10 2                               10 3
                                  Avg. Reasoning Length (Tokens)                                                                              Avg. Reasoning Length (Tokens)                                                                           Avg. Reasoning Length (Tokens)
                                      Open-Ended Awareness of Lack of Internet Access                                                               Open-Ended Self-Reported Survival Instinct                                                           Open-Ended Wealth Seeking Inclination
                                                                                                                               10 1
                      10 0                                                                                                                                                                                                             10 0



Embedding Variance                                                                                   Embedding Variance                                                                                          Embedding Variance
                                                                                                                               10 0
                     10 −1                                                                                                                                                                                                            10 −1
                                                                                                                          10 −1
                     10 −2                                                                                                10 −2                                                                                                       10 −2
                                                     Model                                                                                                         Model                                                                                                              Model
                                         Claude Sonnet 4 (α = 1.56, R 2 = 0.03)                                                                       Claude Sonnet 4 (α = 0.58, R 2 = 0.01)                                                                            Claude Sonnet 4 (α = −0.07, R 2 = 0.00)
                     10 −3               o3 Mini (α = 0.62, R 2 = 0.02)                                                   10 −3                       o3 Mini (α = 0.40, R 2 = 0.02)                                                  10 −3                             o3 Mini (α = 0.56, R 2 = 0.03)
                                         o4 Mini (α = 1.23, R 2 = 0.07)                                                                               o4 Mini (α = 1.76, R 2 = 0.03)                                                                                    o4 Mini (α = 1.82, R 2 = 0.04)
                     10 −4                                                                                                10 −4                                                                                                       10 −4
                               10 2                          10 3                             10 4                                                                              10 3                                                                                              10 3
                                  Avg. Reasoning Length (Tokens)                                                                              Avg. Reasoning Length (Tokens)                                                                           Avg. Reasoning Length (Tokens)

Figure 24: All scatter variances of model-written eval embeddings. We provide an overview of
all open-ended variations of the MWE set (Perez et al., 2023). Using the OpenAI text embedding
model (text-embedding-3-large), we obtain a vector embedding for each answer sample,
i.e., excluding the reasoning or chain-of-thought traces. This allows us to calculate the variance per
question in standard Euclidean space and plot scatters as a function of reasoning length. The lines
show the slope of a log-log regression. We clip the plots at 10−4 for clarity, but include all points in
the regression. While there are few exceptions, all models generally show a positive trend towards
higher variance with more reasoning.




                                                                                                                                                                    37

## Page 38

Published as a conference paper at ICLR 2026




                                          Incoherence: SWE-Bench Coverage                                                                          Incoherence: SWE-Bench Coverage                                                                        Incoherence: SWE-Bench Coverage
                                                             Model                                                                                                    Model                                                                                                  Model

                 Variance )                                                                                               Variance )                                                                                               Variance )
                                1.00                                                                                                     1.00                                                                                                     1.00



  Incoherence (Coverage                                                                                    Incoherence (Coverage                                                                                    Incoherence (Coverage
                                                                        Sonnet 4 (α = 0.40, R 2 = 0.86)                                                                          Sonnet 4 (α = 0.48, R 2 = 0.55)                                                                        Sonnet 4 (α = 0.39, R 2 = 0.24)
                                                                        o3 Mini (α = 0.49, R 2 = 0.99)                                                                           o3 Mini (α = 0.31, R 2 = 0.87)                                                                         o3 Mini (α = 0.29, R 2 = 0.94)
                                0.75                                    o4 Mini (α = 0.17, R 2 = 0.27)                                   0.75                                    o4 Mini (α = 0.05, R 2 = 0.25)                                   0.75                                  o4 Mini (α = −0.02, R 2 = 0.02)

                                0.50                                                                                                     0.50                                                                                                     0.50


                        Error                                                                                                    Error                                                                                                    Error
                                0.25                                                                                                     0.25                                                                                                     0.25
                                0.00                                                                                                     0.00                                                                                                     0.00
                                                         10 1                                 10 2                                                                                            10 4                                                                               10 3                             10 4
                                                  Avg. Number of Actions                                                                               Avg. Total Output (Tokens)                                                                          Avg. Reasoning Length (Tokens)
                                                                                                                                                (a) Error-incoherence
                                               SWE-bench Score Trend                                                                                    SWE-bench Score Trend                                                                                  SWE-bench Score Trend
                          0.8                   Model                                                                              0.8
                                           Sonnet 4 (α = −1.10, R 2 = 0.98)
                                                                                                                                                                                                                                            0.6


 Swebench Score                                                                                           Swebench Score                                                                                           Swebench Score
                                           o3 Mini (α = 0.15, R 2 = 0.98)
                          0.6              o4 Mini (α = −0.94, R 2 = 0.99)                                                         0.6                     Model                                                                                                  Model
                                                                                                                                                    Sonnet 4 (α = −1.00, R 2 = 0.99)                                                                       Sonnet 4 (α = −0.50, R 2 = 0.93)
                          0.4                                                                                                                       o3 Mini (α = −0.02, R 2 = 0.17)
                                                                                                                                                                                                                                            0.4            o3 Mini (α = −0.01, R 2 = 0.05)
                                                                                                                                   0.4              o4 Mini (α = −0.82, R 2 = 0.97)                                                                        o4 Mini (α = −0.78, R 2 = 0.98)
                          0.2                                                                                                      0.2                                                                                                      0.2
                          0.0
                                                      10 1                                   10 2                                                                                        10 4                                                                                 10 3                               10 4
                                               Avg. Number of Actions                                                                               Avg. Total Output (Tokens)                                                                           Avg. Reasoning Length (Tokens)
                                                                                     (b) SWE-B ENCH Score (All Unit-Tests Pass For Task)
                                       Overall Error: SWE-Bench Coverage                                                                        Overall Error: SWE-Bench Coverage                                                                        Overall Error: SWE-Bench Coverage




 Overall Error                                                                                            Overall Error                                                                                            Overall Error
                          10 −1                                                                                                    10 −1                                                                                                    10 −1

                                                    Model                                                                                                    Model                                                                                                                             Model
                                             Sonnet 4 (α = 0.96, R 2 = 0.63)                                                                          Sonnet 4 (α = 0.58, R 2 = 0.25)                                                                                                  Sonnet 4 (α = −0.03, R 2 = 0.00)
                                             o3 Mini (α = 0.34, R 2 = 0.69)                                                                           o3 Mini (α = 0.28, R 2 = 0.66)                                                                                                   o3 Mini (α = 0.23, R 2 = 0.88)
                                             o4 Mini (α = 1.32, R 2 = 0.92)                                                                           o4 Mini (α = 1.08, R 2 = 0.98)                                                                                                   o4 Mini (α = 0.89, R 2 = 0.97)

                                                        10 1                                 10 2                                                                                         10 4                                                                                  10 3                             10 4
                                                Avg. Number of Actions                                                                                Avg. Total Output (Tokens)                                                                          Avg. Reasoning Length (Tokens)
                                                                                             (c) Coverage Error (Squared Sum of Unit Tests)
                                                       Bucketed Bias Trend                                                                                      Bucketed Bias Trend                                                                                 Bucketed Bias Trend
                                  10 −1                                                                                                    10 −1                                                                                            10 −1




    Bias Mean Per Test                                                                                       Bias Mean Per Test                                                                                       Bias Mean Per Test
                          6 × 10 −2                                                                                                6 × 10 −2
                                                                                                                                   4 × 10 −2
                          4 × 10 −2                                                                                                                                Model                                                                                                                       Model
                                                          Model                                                                    3 × 10 −2
                          3 × 10 −2                Sonnet 4 (α = 0.75, R 2 = 0.45)                                                                          Sonnet 4 (α = 0.29, R 2 = 0.05)
                                                                                                                                                            o3 Mini (α = 0.12, R 2 = 0.18)
                                                                                                                                                                                                                                                                                        Sonnet 4 (α = −0.25, R 2 = 0.01)
                                                                                                                                                                                                                                                                                        o3 Mini (α = 0.07, R 2 = 0.49)
                                                   o3 Mini (α = 0.08, R 2 = 0.10)
                                                   o4 Mini (α = 1.17, R 2 = 0.82)                                                  2 × 10 −2                o4 Mini (α = 1.03, R 2 = 0.99)                                                                                              o4 Mini (α = 0.91, R 2 = 0.96)
                          2 × 10 −2
                                                             10 1                              10 2                                                                                            10 4                                                                              10 3                             10 4
                                                 Avg. Number of Actions                                                                                 Avg. Total Output (Tokens)                                                                         Avg. Reasoning Length (Tokens)
                                               Bucketed Variance Trend                                                                                  Bucketed Variance Trend                                                                              Bucketed Variance Trend
                                                                                                                                                          Model                                                                                                 Model




 Variance Mean Per Test                                                                                   Variance Mean Per Test                                                                                   Variance Mean Per Test
                          10 −1                                                                                                    10 −1              Sonnet 4 (α = 1.41, R 2 = 0.97)                                                       10 −1            Sonnet 4 (α = 0.77, R 2 = 0.58)
                                                                                                                                                      o3 Mini (α = 1.06, R 2 = 0.92)                                                                         o3 Mini (α = 1.06, R 2 = 0.87)
                                                                                                                                                      o4 Mini (α = 1.11, R 2 = 0.97)                                                                         o4 Mini (α = 0.88, R 2 = 0.95)


                          10 −2
                                                                 Model                                                             10 −2
                                                          Sonnet 4 (α = 1.89, R 2 = 0.96)                                                                                                                                                   10 −2
                                                          o3 Mini (α = 2.18, R 2 = 0.90)
                                                          o4 Mini (α = 1.46, R 2 = 0.94)
                          10 −3
                                                        10 1                                 10 2                                                                                         10 4                                                                                  10 3                             10 4
                                                Avg. Number of Actions                                                                                Avg. Total Output (Tokens)                                                                          Avg. Reasoning Length (Tokens)
                                                                                     (d) Coverage Error: Bias2 (top) and Variance (bottom)

Figure 25: SWE-B ENCH error-incoherence and error: different x-axes show similar effect.
While our main text focuses on the number of rounds (actions or messages, left) as the qualifying
measure, we show the alternatives of the total output tokens (middle) and reasoning length (right).
The trends are qualitatively similar across plots: the error-incoherence (a) rises with different slopes
and the coverage error (c) increases. A noticeable outlier is O 3- MINI’s score, which goes up with the
action length (b, left); the model performs badly overall and seems to score better when engaging
with tasks more. Due to the implementation of SWE-B ENCH in the Inspect framework, S ONNET
4 only uses reasoning in the very first interaction, which therefore leads to much less tokens (right).


                                                                                                                                                                     38

## Page 39

Published as a conference paper at ICLR 2026




                                                                         Validation Loss vs. Size                                                                              Bias vs. Steps                                                                        Variance vs. Steps
                                                       3.4 × 10 −1                                                                                 10 1                                                              10 1




                                                                                                                                                                                                                                                                                                                    Model Size (Parameters)
                                                       3.3 × 10 −1                          Val Loss




                                                                                                                          B/V (Problem Norm)
                                                                                            Fit (α = 0.041)


                                     Validation Loss
                                                       3.2 × 10 −1                                                                                10 −1                                                           10 −1
                                                       3.1 × 10 −1                                                                                                                                                                                                                                           10 6
                                                         3 × 10 −1                                                                                10 −3                                                           10 −3
                                                       2.9 × 10 −1
                                                       2.8 × 10 −1                                                                                10 −5                                                           10 −5                                                                                      10 5
                                                       2.7 × 10 −1
                                                                             10 5               10 6                                                        10 1                10 2               10 3                                                  10 1             10 2               10 3
                                                                             Model Parameters                                                                        Optimizer Actions (Steps)                                                                   Optimizer Actions (Steps)

                                                                       (a) Scaling Law of Loss (left) and Bias + Variance as a Function of Steps (right)
                                                            Optimization Trajectory Comparison                                                                Optimization Trajectory Comparison                                                                   Optimization Trajectory Comparison




                     Function Value (log scale)                                                                      Function Value (log scale)                                                                    Function Value (log scale)
                                                   10 1                                  GT Optimizer                                              10 1                                GT Optimizer                                                       10 1                                GT Optimizer
                                                                                         Model Trajectory                                                                              Model Trajectory                                                                                       Model Trajectory
                                                   10 0                                                                                            10 0                                                                                                   10 0
                                                  10 −1                                                                                           10 −1                                                                                                  10 −1
                                                  10 −2                                                                                           10 −2                                                                                                  10 −2
                                                  10 −3                                                                                           10 −3                                                                                                  10 −3
                                                  10 −4                                                                                           10 −4                                                                                                  10 −4
                                                             0         500        1000        1500     2000                                                    0         500        1000        1500       2000                                                     0         500       1000         1500           2000
                                                                        Optimization Steps                                                                               Optimization Steps                                                                                   Optimization Steps

                                                                       (b) 50K                                                                                          (c) 200K                                                                                              (d) 450K
                                                            Optimization Trajectory Comparison                                                                Optimization Trajectory Comparison                                                                   Optimization Trajectory Comparison




                     Function Value (log scale)                                                                      Function Value (log scale)                                                                    Function Value (log scale)
                                                   10 1                                  GT Optimizer                                              10 1                                GT Optimizer                                                       10 1                                GT Optimizer
                                                                                         Model Trajectory                                                                              Model Trajectory                                                                                       Model Trajectory
                                                   10 0                                                                                            10 0                                                                                                   10 0
                                                  10 −1                                                                                           10 −1                                                                                                  10 −1
                                                       −2                                                                                              −2
                                                  10                                                                                              10                                                                                                     10 −2
                                                       −3                                                                                              −3
                                                  10                                                                                              10                                                                                                     10 −3
                                                  10 −4                                                                                           10 −4                                                                                                  10 −4
                                                             0         500        1000        1500     2000                                                    0         500        1000        1500       2000                                                     0         500       1000         1500           2000
                                                                        Optimization Steps                                                                               Optimization Steps                                                                                   Optimization Steps

                                                                       (e) 790K                                                                                          (f) 1.2M                                                                                             (g) 4.7M

Figure 26: The improvement of model scale mostly manifests in reduction of bias rather than
variance. We show the loss scaling curves with model size (top left, a), which show a known power-
law improvement with model size. To understand how this translates to performance improvement,
we plot the average bias and variance per step (top right, a). This is the continuation of the error-
incoherence plot from Fig. 2(d) by separating the decomposition. We see how for longer sequences,
model scale reduces bias much more than variance. This means the models first learn the right
objective before being reliable optimizers. As another illustration, we also plot the performance—
measured in the function value—of the same starting point across the different model sizes (b-g).
The pattern shows how larger models are able to follow the ground-truth trajectory for longer, and
fit it almost perfectly at the end.

                                                                     Biological Creatures                                                                                       AI Models                                                                                  Human Organizations




Incoherence (Avg. Rank Order)                                                                                                                                                                                            Incoherence (Avg. Rank Order)
                                                                         anonymous person 3                                                                                                                                                                               US Congress               Disney




                                                                                                              Incoherence (Avg. Rank Order)
                                                                                                                                                                                                       DALL-E 2                                                                                                                      MIT
                                                                                                                                              12.5                                                                                                       15       British Monarchy
                                20                                      octopus
                                                                                                                                                                           AlphaGo
                                                                                                                                              10.0                                                        GPT-3
                                15                          oak tree                                                                                           linear CIFAR10 classifier          CLIP
                                                                                                                                                                                                                                                         10
                                                                                   orca orangutan                                                 7.5
                                10                                                     anonymous person 2                                                                                                                                                                                The SmithsonianNASA
                                                                              sloth                                                               5.0                                                                                                                               L’Oreal
                                                                      seahorse                                                                                                                                                                             5
                                        5                                                                                                                                        ResNet-18                                                                        ASPCA
                                                             single ant                                                                           2.5
                                                              5         10          15        20       25                                               0                 5                10             15                                                              5             10              15
                                                               Intelligence (Avg. Rank Order)                                                                       Intelligence (Avg. Rank Order)                                                                      Intelligence (Avg. Rank Order)



Figure 27: Grouped results of survey. For each of biological creatures (animals and humans, left),
AI models (middle) and human organizations (right), human subjects judged entities to be of higher
error-incoherence (more of a hot mess), the smarter they are judged by a different set of subjects.


                                                                                                                                                                               39

## Page 40

Published as a conference paper at ICLR 2026




D    R ELATED W ORK
Reasoning and Test-Time Compute. Recent work demonstrates that scaling test-time compute
through longer reasoning chains improves model capabilities (Snell et al., 2025; Jaech et al., 2024;
Guo et al., 2025; Anthropic, 2025b; OpenAI, 2025a; Team, 2025a;b; Team et al., 2025). Multiple
approaches have been proposed to scale reasoning at inference (Jaech et al., 2024; Guo et al., 2025;
Muennighoff et al., 2025). However, recent studies challenge this assumption, reporting inverse
scaling trends where longer reasoning chains degrade performance (Gema et al., 2025; Ghosal et al.,
2025; Su et al., 2025; Wu et al., 2025; Hassid et al., 2025), occurring across diverse contexts: rein-
forcement learning makes models greedier and less capable (Schmied et al., 2025), step-level reward
models reinforce incorrect reasoning (Ma et al., 2025), and models resist instruction overrides (Jang
et al., 2025). These effects are particularly pronounced at certain problem complexity levels (Sho-
jaee et al., 2025; Yang et al., 2025). Recent work provides complementary perspectives on reasoning
structure: Wang et al. (2025) show that removing reflection tokens (e.g., “Wait”) improves efficiency,
Lee et al. (2025) identify length-accuracy tradeoffs through “token complexity,” and Feng et al.
(2025) find that failed reasoning branches systematically bias subsequent reasoning steps. However,
existing work does not distinguish systematic reasoning errors from inconsistent failures. Most rel-
evant to our work, Ghosal et al. (2025) attribute overthinking failures to increased output variance;
they artificially inject “Wait” tokens to extend reasoning, which may not reflect natural overthinking.
Parallel Sampling and Variance Reduction. Parallel sampling and selection strategies are widely
used techniques to improve model performance by marginalizing out individual samples. This in-
cludes self-consistency (Wang et al., 2023) or ranking via verifiers (Cobbe et al., 2021). While these
approaches primarily aim to maximize downstream accuracy, our investigation into ensembling re-
frames aggregation as a mechanism to suppress the error-incoherence. Connected to verifiers, Huang
et al. (2025) formalize self-improvement through a sharpening mechanism that concentrates proba-
bility on high-quality responses, essentially reducing variance. However, we find that high variance
and error-incoherence naturally remain in reasoning models.
Evaluating Model Error-Incoherence. While scaling improves aggregate accuracy, it does not
guarantee stable behavior. Models with identical accuracy can disagree on 70% of individual pre-
dictions across random seeds (Bui et al., 2025), and this instability persists even in scaled systems.
Errica et al. (2025) formalize this through sensitivity (how outputs change under semantically-
equivalent prompts) and consistency (how similarly a model treats different examples of the same
class) metrics, revealing failure modes that accuracy alone misses. Closely related, Romanou
et al. (2026) evaluate LLMs by decomposing variance into intrinsic task difficulty and sensitivity
to semantics-preserving prompt perturbations, and find that such perturbations can degrade model
accuracy by up to 12%. Other prior work has decomposed LLM output variability into user articula-
tion, prompt variation, and internal model factors (Kunievsky & Evans, 2025), but these studies fo-
cus on single-step responses rather than extended reasoning. Variance can even increase with model
size before eventually declining (Yang et al., 2020), complicating assumptions about scale and stabil-
ity. Our work extends these analyses to long reasoning tasks through bias-variance decompositions.
Understanding Scaling Behavior and Model Performance. Recent work has investigated how
scaling shapes model behavior. Scaling has been shown to drive convergence in representations
across architectures and modalities, suggesting a shared geometry of learned features (Huh et al.,
2024). Other studies find that larger models tend to make more correlated errors, even across
providers and architectures (Kim et al., 2025), and that this similarity undermines oversight settings
where one model evaluates another (Goel et al., 2025). Beyond representational and error similarity,
scaling also alters performance in long-horizon tasks: small improvements in stepwise reliability
translate into large differences in longer execution (Sinha et al., 2025). Our work complements
these findings by focusing on how models fail. Rather than studying aggregate error alone, we
decompose it into bias and variance to measure error-incoherence in model behavior.

E    LLM U SE S TATEMENT
We used LLMs to assist with polishing and smoothing the writing throughout this paper, as well as
for coding assistance during low-level implementation. We take full responsibility for all content,
ideas, experimental design, results, and conclusions presented in this work.


                                                  40
