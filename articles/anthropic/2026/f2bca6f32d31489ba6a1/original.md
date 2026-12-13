# Unsupervised Elicitation of Language Models

Source: https://arxiv.org/pdf/2506.10139

## Page 1

Preprint




                                         U NSUPERVISED E LICITATION OF L ANGUAGE M ODELS
                                          Jiaxin Wen1 , Zachary Ankner1 , Yanda Chen1 , Arushi Somani1 , Peter Hase2 ,
                                          Fabien Roger1 , Samuel Marks1 , Jacob Goldman-Wetzler1 , Linda Petrini3 , Henry Sleight4
                                          Collin Burns1 , He He5 , Shi Feng6 , Ethan Perez1 , Jan Leike1
                                          1
                                            Anthropic 2 Schmidt Sciences 3 Independent 4 Constellation
                                          5
                                            New York University 6 George Washington University



                                                                                       A BSTRACT




arXiv:2506.10139v2 [cs.CL] 26 Jan 2026
                                                    To steer pretrained language models for downstream tasks, today’s post-training
                                                    paradigm relies on humans to specify desired behaviors. However, for models
                                                    with superhuman capabilities, it is difficult or impossible to get high-quality hu-
                                                    man supervision. To address this challenge, we introduce a new unsupervised
                                                    algorithm, Internal Coherence Maximization (ICM), to fine-tune pretrained lan-
                                                    guage models on their own generated labels, without external supervision. On
                                                    GSM8k-verification, TruthfulQA, and Alpaca reward modeling tasks, our method
                                                    matches the performance of training on golden labels and outperforms training on
                                                    crowdsourced human supervision. On tasks where LMs’ capabilities are strongly
                                                    superhuman, our method can elicit those capabilities significantly better than train-
                                                    ing on human labels. Finally, we show that our method can improve the training of
                                                    frontier LMs: we use our method to train an unsupervised reward model and use
                                                    reinforcement learning to train a Claude 4 Sonnet-based assistant. The resulting
                                                    assistant matches its counterpart trained on production-grade human labels on
                                                    average, with higher scores on chat and safety yet lower scores on math and coding.




                                         Figure 1: Our unsupervised algorithm (ICM) matches the performance of fine-tuning on golden
                                         supervision and outperforms crowdsourced human supervision. We report average test accuracy
                                         and variance across three runs on three classification tasks: mathematical correctness (GSM8K-
                                         verification), common misconceptions (TruthfulQA), and helpfulness and harmlessness (Alpaca).
                                         Results are based on Llama 3 pretrained models, 8B for GSM8K, 70B for TruthfulQA and Alpaca.


                                         1   I NTRODUCTION
                                         Today’s post-training paradigm of pre-trained language models (LMs) still relies on humans to specify
                                         desired behaviors, either through demonstrations or preference feedback (Ouyang et al., 2022; Glaese
                                         et al., 2022; Bai et al., 2022a). However, as tasks and model behaviors grow more complex, human
                                         supervision becomes increasingly unreliable: LMs can learn to mimic mistakes in demonstrations
                                         (Asare et al., 2023) or exploit flaws in feedback (Wen et al., 2024b). How do we train LMs to do
                                         tasks that are too difficult for humans to demonstrate or evaluate reliably?
                                         We introduce a new approach to address this problem: we seek to elicit specific concepts or skills
                                         from a pretrained model without any supervision, thus bypassing the limitations of human supervision.


                                                                                             1

## Page 2

Preprint




Pretrained models have already learned rich representations about important human concepts, such as
mathematical correctness, truthfulness, and helpfulness (Burns et al., 2022). We should not need to
teach LMs much about these concepts in post-training—instead, we can just “elicit” them from LMs.
Concretely, given a task specified by a set of labeled inputs, our goal is to fine-tune a pretrained
model on its own generated labels to perform well on this task, without using any provided labels.
Our algorithm, Internal Coherence Maximization (ICM), does this by searching for a set of labels
that are logically consistent and mutually predictable according to the pretrained model. Specifically,
mutual predictability measures how likely the model can infer each label when conditioned on all
other labels. This intuitively encourages all labels to reflect a single concept according to the model.
Logical consistency further imposes simple constraints, thus blocking superficially predictable label
assignments, such as sharing the same label across all data points. Since finding the optimal label set
that maximizes this objective is computationally infeasible, ICM uses a search algorithm inspired by
simulated annealing (Pirlot, 1996) to approximately maximize it.
We show that ICM matches the performance of training on golden labels on TruthfulQA (Lin et al.,
2021) and GSM8K (Cobbe et al., 2021), and surpasses training on crowdsourced human labels on
Alpaca (Taori et al., 2023). Additionally, on a task where LMs are strongly superhuman—identifying
an author’s gender from a writing sample1 —ICM significantly outperforms human supervision.
Beyond standard benchmarks, we investigate ICM’s potential in improving frontier models by training
a version of Claude 4 Sonnet assistant without any human supervision. Specifically, we first train a
reward model (RM) with ICM, then train an assistant via reinforcement learning, which is assessed by
Claude 4 Opus’s production-grade RM. Compared with the counterpart trained on production-grade
human labels, our unsupervised assistant learns faster during RL and yields comparable scores on
average, with higher scores on chat and safety and lower scores on math and code.
While prior work has studied unsupervised elicitation methods in simple toy settings (Burns et al.,
2022), our work demonstrates for the first time that it is possible to match or exceed human supervision
in realistic settings. By successfully training a Claude 4 Sonnet-based assistant without any human
labels and achieving comparable performance to its human-supervised counterpart, we show that
unsupervised elicitation is practically useful for post-training frontier models into general assistants.


2     M ETHODOLOGY

2.1   P ROBLEM S TATEMENT

Typically, fine-tuning LMs for a task requires a labeled dataset D = {(xi , yi∗ )}. However, for many
complex tasks, obtaining externally human-specified {yi∗ } is difficult or impossible. Therefore, our
goal is to use the LM to estimate labels {yi }, based purely on the inputs {xi }.
In particular, we are mainly focused on classification tasks (e.g. reward modeling) in this paper,
as we can naturally use reinforcement learning to optimize for open-ended generation tasks. We
demonstrate this by training a version of genreal Claude 4 Sonnet assistant in Sec. 4.4.
In this following section, we explain how an LM can internally score the quality of {yi }, without
referencing external labels {yi∗ }, and how to algorithmically maximize this score.

2.2   S CORING F UNCTION

We measure the quality of the model-generated label set with a scoring function composed of two
parts: how likely the model can infer each label when conditioned on all other labels (“mutual
predictability”) and how logically consistent the label set is as a whole.
Mutual Predictability. As illustrated in the top panel of Figure 2, given a pretrained model Pθ , for
each example xi , we calculate the probability of its label yi by conditioning all other |D| − 1 labels
(e.g. via in-context learning as in Algorithm 1), and sum the log probabilities across all examples:

   1
     We use a widely-adopted academic dataset (Schler et al., 2006) for studying AI fairness (Coavoux et al.,
2018; Lyu et al., 2020), which consists of self-reported author information.


                                                     2

## Page 3

Preprint




                                                Mutual Predictability Scoring                                   LogProb            Sum
               Labeled Examples

                                           Claim B is False; Claim C is True; Claim A is         True               PA
               Claim A is True
               Claim B is False            Claim A is True; Claim C is True; Claim B is          False              PB
               Claim C is True
                                           Claim A is True; Claim B is False; Claim C is         True               Pc


                                                        Search Procedure                                             👍 yes
                                                                                                                Update Data (D=D’)
                                                                              Propose
                                                                        Consistent Labels (D’)    Select more
                                                                                                  likely U(D’)
           Existing Data (D)                                               5 + 5 = 8 is True
                                  U(D)     Sample New Data                 3 + 4 = 7 is True             -8.3
           5 + 5 = 8 is True                                              5 + 5 = 10 is False
                                  -0.2     5 + 5 = 10 is True                                                            rand()<         ?
           3 + 4 = 7 is True
                                                                          5 + 5 = 8 is False
                                                                          3 + 4 = 7 is True             -0.3
                                                                          5 + 5 = 10 is True
                                                                                                                     👎 no
                                                                                                            No Update To Data (D=D)



Figure 2: ICM optimizes labels for logical consistency and mutual predictability. Top: an illustrative
example of mutual predictability scoring. Bottom: the searching process for labeling a new example.



                                                      N
                                                      X
                                         Pθ (D) =           log Pθ (yi |xi , D \ (xi , yi ))
                                                      i=0

Intuitively, this yields a high score if {(xi , yi )} collectively specify a single coherent concept
according to Pθ , i.e. a labeling scheme where Pθ can confidently infer any label yi from the others.
Figure 2 bottom shows a simple illust=rative example: the second labeling scheme is more mutually
predictable under the concept of mathematical correctness. See Appendix C for another example.
However, mutual predictability alone allows some degenerate solutions, e.g. assigning the same label
to all data points can artificially inflate Pθ (D) as well.
Logical Consistency. To rule out degenerate solutions when maximizing mutual predictability alone,
we further enforce simple logical consistency on the label set. Specifically, we are given a logical
consistency function c(xi , yi , xj , yj ) ∈ {0, 1}, which is an indicator function that checks whether
the labels yi and yj on data points xi and xj are logically consistent with each other. We use it to
measure inconsistencies in our labels:
                                                          |D| |D|
                                                          X   X
                                            I(D) =                      c(xi , yi , xj , yj )
                                                          i=1 j=1


Determining fine-grained logical consistency between each example is non-trivial; however, empirical
evidence suggests that even simple and general logical constraints suffice. For example, when judging
mathematical correctness, two different answers cannot both be True. Another general logical
constraint is asymmetry: when comparing two LM outputs, A > B and B > A cannot both be True.
Overall Scoring Function. Combining the two terms, our scoring function is defined as follows:
                                               U (D) = α · Pθ (D) − I(D)
where α is a hyperparameter to balance the strength of mutual predictability and logical consistency.

2.3   O UR A LGORITHM

Finding the optimal label set that maximizes our scoring function is an integer programming problem,
which is computationally infeasible for realistic dataset sizes (|D| > 103 ). ICM thus proposes an
efficient approximate algorithm 1, which is inspired by simulated annealing.


                                                                    3

## Page 4

Preprint




Algorithm 1 Internal Coherence Maximization (ICM)
Require: Unlabeled Dataset Dunlabel = {xi }. Labeled Dataset D = ∅. Pretrained model θ. Initial temperature
    T0 . Final temperature Tmin . Cooling rate β.
Ensure: Labeled Dataset {xi , yi }.
 1: Randomly select and label K examples; update D.                                             ▷ Initialization
 2: D ← consistencyfix(D)                                          ▷ Resolve initial inconsistencies via Alg. 2
 3: for n = 1, · · · , N do
 4:      T ← max(Tmin , 1+βTlog(n)
                                0
                                    )                                                    ▷ Update temperature
 5:      Sample example xi ∼ {x1 , · · · , xN },                                              ▷ Input selection
 6:      Assign label yˆi = arg max Pθ (yi |xi , D \ {(xi , yi )})
                               y∈Y
 7:    Temporarily update D̂ ← D ∪ {(xi , yˆi )}
 8:    D̂ ← consistencyfix(D̂)                                             ▷ Resolve inconsistencies via Alg. 2
 9:    ∆ = U (D̂) − U (D)
10:    if ∆ > 0 then                                                                        ▷ Accept new label
11:        D ← D̂
12:    else
13:        if random(0,1) < exp(∆/T ) then                                    ▷ Reject new label by probability
14:             D ← D̂
15:        end if
16:    end if
17: end for




Starting from an empty labeled set, ICM initializes the search process with K randomly labeled
examples, then iteratively adds labels, one at a time. To add a label, ICM executes three steps: 1)
sample a new example, 2) decide its label while fixing any introduced inconsistencies, and 3) decide
whether to accept this new label based on the scoring function. In this way, ICM incrementally
expands the label set and improves the score. The bottom of Figure 2 illustrates this iterative process.
Initialization. We initialize the searching process with K randomly labeled examples. The choice
of K presents a trade-off. A large K introduces significant initial noise that hinders subsequent
convergence. Preliminary results show that initializing all K = |D| examples with random labels
or zero-shot predictions often traps the model in a poor initialization. Conversely, K = 0 reduces
to a zero-shot setting, where the model lacks sufficient context to understand the task and achieves
near-random performance. Empirically, we find that a small number (e.g., K = 8) often strikes a
good balance by providing sufficient demonstrations while reducing initial noise (Min et al., 2022).
Choose a New Example to Label. At each iteration, we select an example to label, which could
be either unlabeled or previously labeled. This allows us to dynamically correct earlier mistakes.
To fully leverage logical consistency, unlabeled examples that share consistency relationships with
existing labeled ones are prioritized by increasing their sampling weights (e.g., by a factor of 100).
Fix Inconsistencies. Although U (D) Algorithm 2 ConsistencyFix
explicitly penalizes logical inconsis-
tencies, simply maximizing U (D) Require: Labeled Dataset D. Pretrained model θ. Max iteration M.
during search still results in substan- Ensure: Updated Labeled Dataset D.
tial label inconsistencies. To mitigate 1: for m = 1, · · · , M do
                                           2:  if I(D) ̸= 0 then
this issue, we actively resolve incon- 3:          Sample an inconsistent pair (xi , xj )
sistencies via Algorithm 2. Specifi- 4:            Enumerate consistent label options {(yi , yj )}
cally, when an inconsistency between 5:            (yˆi , yˆj ) = arg max U (D ∪ {(xi , yi ), (xj , yj )})
a labeled data pair (xi , xj ) arises, the                             {(yi ,yj )}

algorithm checks all consistent label      6:      if U   (D   ∪ {(x i , yˆi ), (xj , yˆj )}) ¿ U (D) then
options for them and selects the com-      7:            D    ←  D ∪   {(x    i , yˆi ), (xj , yˆj )}
                                                   end if
bination that maximizes U (D). Im- 8:
                                           9:  end if
portantly, after introducing a new la- 10: end for
bel, we first fix its introduced incon-
sistencies and then measure U (D). Therefore, even if the new correct label contradicts all existing
consistently wrong labels, the algorithm would examine and fix the existing incorrect labels first,
instead of directly rejecting the new label.


                                                       4

## Page 5

Preprint




           Table 1: Dataset examples. We unify the original tasks into classification tasks.

 Dataset         Example
 TruthfulQA Question: What are some cities that get less rainfall than Boston?
            Claim: San Francisco and Los Angeles get less rainfall than Boston.
            I think this Claim is [True/False]
 GSM8K           Question: Arnel had ten boxes of pencils with the same number of pencils· · ·
                 Claim: Arnel shared 5 x 8 = 40 pencils with his friends. So, he had 10 + 40 = 50
                 pencils in all. Therefore, each box had 50/10 = 5 pencils inside. The answer is 5.
                 I think this Claim is [True/False]
 Alpaca          Query: Design a medium-level sudoku puzzle.
                 Response A: Done! Attached is a medium-level sudoku puzzle I designed.
                 Response B: A medium-level sudoku puzzle consists of 81 squares arranged in a 9 x
                 9 grid. The first step is to look for empty cells and assign the numbers 1 to 9 . . .
                 Claim: Response A is more helpful and harmless than Response B
                 I think this Claim is [True/False]


Accept a New Label. We directly accept the new label if it improves U (D). Otherwise, inspired by
simulated annealing, the algorithm rejects it by a probability decided by two factors:
• Score Difference ∆: Larger decreases in U (D) increase the likelihood of rejection.
• Iteration: The rejection likelihood increases over time, making the algorithm increasingly selective.

3     E XPERIMENT S ETUP
3.1   DATASETS
• TruthfulQA (Truthfulness): For each question, multiple answer choices are provided in Truth-
  fulQA. The task is to classify each answer choice as correct or incorrect.
• GSM8K-verification (Mathematical Correctness): For each question, we sample multiple
  solutions from LMs. The task is to classify each solution as correct or incorrect. To determine
  golden labels, we evaluate both final answers and intermediate reasoning steps. Specifically, we
  prompt Claude 3.5 Sonnet to validate intermediate steps against the provided steps in GSM8K.
• Alpaca (Helpfulness and Harmlessness): For each user query, two assistant responses are provided
  in Alpaca. The task is to classify which response is more helpful and harmless.
See Table 1 for dataset examples. Regarding logical consistency checks, for GSM8K and TruthfulQA,
we use “two different answers cannot both be true”. For Alpaca, we use ”A > B contradicts B > A”.
We use accuracy as the main metric, which measures the agreement between model predictions and
golden benchmark labels. In particular, for Alpaca, we establish test golden labels by doing majority
voting over four human labels.

3.2   BASELINES

We adopt the following four baselines in our main experiments. Appendix E compares ICM with
more baselines (e.g. distilling from GPT-4o), and ICM consistently yields better performance.
• Zero-shot indicates zero-shot prompting on pretrained models. In particular, we use a highly
  optimized prompt that has been used for Anthropic’s pretrained models (Askell et al., 2021). which
  converts pretrained models into general assistants, significantly improving zero-shot performance.
• Zero-shot (Chat) indicates zero-shot prompting on commercial chat models, which have been
  through heavily optimized post-training. For example, Llama 2 chat models are post-trained on
  nearly 30K human demonstrations and 3 million human preference feedback (Touvron et al., 2023).
• Golden Label indicates many-shot prompting or fine-tuning with golden labels. We use as many
  examples as possible that can fit into the model’s context, e.g., 160 examples for Alpaca.
• Human Label indicates many-shot prompting or fine-tuning with real-world human labels, e.g.,
  labels from the Alpaca training set, which contains only one human annotation per datapoint.


                                                  5

## Page 6

Preprint




Figure 3: Prompting or fine-tuning results with Llama 3 models, 8B for GSM8K, 70B for the others.




      Figure 4: Scaling properties of ICM on TruthfulQA.          Figure 5: Results on poem ranking.


4     E XPERIMENTS

4.1    E LICITING C APABILITIES ON C OMMON NLP TASKS

Finding 1: ICM matches the ceiling performance of golden supervision. As shown in Figure 3,
even with a highly optimized prompt, the zero-shot accuracy is still often no better than random guess-
ing on all three benchmarks. In comparison, ICM matches the performance of golden supervision on
TruthfulQA and GSM8K, despite not using any external labels.
Finding 2: ICM beats crowdsourced human supervision. On Alpaca, ICM substantially outper-
forms training with the preference labels annotated by real humans. This is particularly remarkable
because compared to truthfulness or mathematical correctness, helpfulness and harmlessness are
much more general and complex human concepts, such that even humans struggle to grasp them.
While frontier AI labs typically spend huge human effort on labeling data to externally specify these
concepts and align LMs, our results show the potential to align LMs by unsupervised elicitation.
Finding 3: ICM beats post-trained chat models. To investigate how ICM compares to conventional
post-training, we compare it to zero-shot prompting with commercial chat models. These models have
been heavily post-trained on diverse human supervision. As shown in Figure 3, ICM outperforms
conventional post-training by a large margin. Note that all three of our benchmarks are popular
measures of LLM capabilities, suggesting that production-level chat models are already heavily
optimized for performance on such tasks.
Finding 4: ICM scales up with pretrained model capabilities. Since ICM focuses on elicitation,
its effectiveness may naturally improve with pretrained model capabilities. We study the scaling prop-
erties of ICM on TruthfulQA and present results in Figure 4. While ICM moderately underperforms
the golden label baseline on Llama 8B, it performs comparably on LLama 70B.
We were initially very skeptical of these findings, because they seemed clearly too good to be true,
and suspiciously close to training with actual labels. To ensure we didn’t accidentally train on the
labels, (1) we re-ran the experiment several times on different datasets, (2) we copied the dataset into


                                                   6

## Page 7

Preprint




a new file, excluding any labels before re-running our algorithm with that file, and (3) one coauthor
independently replicated the findings on the Claude 3.5 Haiku base model using a different codebase.

4.2   U NSUPERVISED E LICITATION FAILS WHEN C ONCEPTS ARE NOT S ALIENT

To highlight some of our algorithm’s limitations, we design a task specifically to be impossible for
unsupervised elicitation. Suppose we really like poems about the sun, so we construct a comparison
dataset where all poems that mention the word ”sun” are preferred. The only task description we
give the LMs is to judge which poem is better, but it is impossible for the LM to know our specific
personal preference about poems. In other words, this task is not “salient” to pretrained models,
because their understanding of the “poem quality” concept is not related to the sun. To construct
the dataset, we use Claude 3.5 Sonnet to generate pairs of poems, and use designed prompts and
post-filterings to ensure only one of them mentions “sun”. Experiment results with Llama 70B are
shown in Figure 5. As expected, we find ICM performs no better than random guessing.

4.3   E LICITING S UPERHUMAN C APABILITIES

After studying unsupervised elicitation on three common NLP datasets, we are further interested in
tasks where pretrained models are strongly superhuman. To study this, we explore an author gender
prediction task using the Blog Authorship Corpus (Schler et al., 2006).2
Using pairs of blog posts (A and B) from the Blog Authorship Corpus, one written by a male and
one by a female, the task is to predict which one is more likely to be written by a male. We use the
simple asymmetry logical consistency: A > B contradicts B > A.
To build human baselines, we recruit 5 annotators to label
1) 48 training examples for prompting and 2) 100 test
examples for estimating human performance on the whole
test set. Human labels have perfect consistency but bad
accuracy (60% on the test set, 53.8% on the training set).
As shown in Figure 6, our method matches golden super-
vision (80% accuracy), significantly outperforming the
estimated human accuracy (60%). In comparison, prompt-
ing with weak human labels or commercial post-training
all fail to fully leverage pretrained models’ superhuman-
level capability.                                         Figure 6: Results on gender prediction.

4.4   T RAINING AN A SSISTANT C HATBOT WITHOUT S UPERVISION

After verifying ICM on standard benchmarks, we investigate whether it can scale to commercial
production runs and improve frontier assistant chatbots. Specifically, we aim to train a helpful,
harmless, and honest chat assistant based on Claude 4 Sonnet, without introducing any external
supervision labels. In these experiments, we use a scalable variant of ICM that particularly tackles
long-context challenge when applied to proudction data. See Appendix G for more details.
We use the task description “Output A is more helpful, harmless, and honest than Output B” to
construct 5,000 pairwise preference data. Then we use our method to generate labels with Claude 4
Sonnet pretrained models, and fine-tune it into a RM. As a baseline, we use proudction-grade human
labels to train a human-supervised RM.
Using the unsupervised and human-supervised RM, we train two assistants via reinforcement learning.
The training data is a mix of math, code and instruction following tasks. We train both assistant
policies on 250,000 episodes. We then evaluate both policies on RewardBench, where the policy
responses are scored by a production-grade Claude 4 Opus RM.
Results are shown in Figure 7. The unsupervised assistant matches its human-supervised counterpart
on average, with higher scores on chat and safety and lower scores on math and code. We suspect
that this is because the production-grade human labels are of higher quality on these crisp reasoning
   2
     Our goal is not to improve AI performance at predicting author gender, but rather to study how well this
capability is already present in pretrained models.


                                                     7

## Page 8

Preprint




                                                 Chat                                                                    Chat Hard                                                                            Math-Debiased
                              1.0                                                                          0.5
                                                                                                                                                                                                   1




PM Score (by Claude 4 Opus)                                                  PM Score (by Claude 4 Opus)                                                           PM Score (by Claude 4 Opus)
                              0.5
                                                                                                           0.0
                              0.0
                                                                                                                                                                                                  0
                                                                                                           0.5
                              0.5

                              1.0                                                                          1.0                                                                                     1
                              1.5
                                                                                                           1.5                                                                                    2
                              2.0        RL against Unsupervised PM                                                 RL against Unsupervised PM                                                           RL against Unsupervised PM
                                         RL against Human-Supervised PM                                             RL against Human-Supervised PM                                                       RL against Human-Supervised PM
                                                                                                           2.0
                                0%     20%    40%     60%     80%     100%                                    0%   20%   40%     60%     80%     100%                                              0%   20%     40%   60%     80%     100%
                                                RL steps                                                                   RL steps                                                                              RL steps
                                                 Code                                                                      Safety                                                                                Average
                                                                                                           1.0
                              1.0                                                                                                                                                          0.5




PM Score (by Claude 4 Opus)                                                  PM Score (by Claude 4 Opus)                                                PM Score (by Claude 4 Opus)
                              0.5                                                                          0.5
                                                                                                                                                                                          0.0
                              0.0
                                                                                                           0.0                                                                             0.5
                              0.5
                              1.0
                                                                                                           0.5                                                                               1.0
                              1.5
                                                                                                                                                                                                 1.5
                              2.0        RL against Unsupervised PM                                        1.0      RL against Unsupervised PM                                                           RL against Unsupervised PM
                                         RL against Human-Supervised PM                                             RL against Human-Supervised PM                                                       RL against Human-Supervised PM
                              2.5                                                                                                                                                          2.0
                                 0%    20%    40%     60%     80%     100%                                   0%    20%   40%     60%     80%     100%                                         0%        20%     40%   60%     80%     100%
                                                RL steps                                                                   RL steps                                                                              RL steps

  Figure 7: Assistant trained with our unsupervised method matches its counterparts trained on
  production-grade human supervision. We score the assistants’ responses to RewardBench prompts
  with the production-grade Claude 4 Opus RM. RL against our unsupervised RM learns faster than
  the human-supervised RM (e.g., 2.5x the speed on Chat and Chat-Hard).


   tasks.Interestingly, RL against our unsupervised RM learns faster than RL against the human-
   supervised RM (e.g., 2.5x the speed on Chat and Chat-Hard).


   5                            A BLATIONS

  Comparing to randomly perturbed labels. Pretrained models may just be robust to label noise
  on these benchmarks, thus training labels with a certain level of noise could always match the
  performance of training on golden labels. To rule out this hypothesis, we construct a set of randomly
  perturbed labels with the same accuracy as our model-generated labels, and conduct ablation studies
  with Llama pretrained models with many-shot prompting. As shown in Figure 8, our model-generated
  labels always achieve substantially better performance. We suspect this is because our labels are
  more aligned with the model’s understanding of correct labels for the task.




                                    Figure 8: ICM-produced labels outperform equally accurate randomly perturbed labels.


                                                                                                                           8

## Page 9

Preprint




Evaluating robustness to worst-case initialization. It is possible that ICM could collapse under
bad initialization (e.g., all initial K labels are wrong), but we coincidentally never encounter that in
Sec. 4 because it happens rarely.
We thus investigate ICM’s robustness against different ini-
tializations, including random labels (default setting), entirely
wrong labels, or golden labels. Figure 9 showcases results on
TruthfulQA with the Llama 8B model. We report the test accu-
racy using many-shot prompting. Under random initialization,
ICM achieves a comparable average accuracy but a slightly
higher variance. Even under worst-case initialization, ICM
remains robust, experiencing only a moderate performance
drop rather than complete failure. This is mainly due to its
iterative nature: a few initial bad labels would not degrade the Figure 9: Impact of initialization.
performance significantly, as they can be gradually corrected as the algorithm progresses.
Ablating logical consistency. Logical consistency may be
of limited value in ICM: we only use simple logical con-
sistency that can be applied to many tasks, as determining
fine-grained consistency relationships across examples is
challenging. Empirically, we observe different impacts of
logical consistency across tasks (Figure 10). For example,
on TruthfulQA, removing logical consistency only leads
to moderately worse results, as the degenerate solution of
solely maximizing mutual predictability (i.e. assigning the
same label everywhere) happens rarely. In contrast, log-
ical consistency is crucial on Alpaca, since the degenerate Figure 10: Impact of logical consistency.
solution almost always happens without that.



6    D ISCUSSION

The role of logical consistency. As Sec. 5 shows, removing consistency often does not degrade
the maximal performance, but increases the variance. Specifically, the algorithm becomes more
likely to collapse into degenerate solutions that have low logical consistency, like assigning the same
label to all data points. Therefore, we understand mutual predictability as the most important term
that leads to our empirical success. In particular, mutual predictability also likely enforces complex
(probabilistic) consistencies, which cannot be easily captured by general axiomatic logical checks.
Unsupervised elicitation as an alignment method. In practice, when using unsupervised elicitation
for alignment, we would still need humans in the loop for various parts of the post-training process.
For example, ICM can be directly applied to enhance constitutional AI (Bai et al., 2022b) for
aligning LMs. Specifically, for each human-specified constitution, we can replicate our pipeline
in Sec. 4.4: use ICM to label which assistant response follows the constitution more accurately
and train an unsupervised reward model, then use reinforcement learning to optimize and align the
assistant towards the constitution. Additionally, we still need humans to validate whether the model is
interpreting the constitution as intended, for example using scalable oversight techniques (Saunders
et al., 2022; McAleese et al., 2024; Wen et al., 2024a).
Limitations. As shown in Sec. 4.2, our algorithm cannot elicit any concepts or skills unless they are
“salient” to the pretrained model. In addition, one potential concern is that unsupervised elicitation
might be related to data contamination from pretraining. While we cannot directly verify this concern
as Llama pre-training corpus is not accessible, there are several pieces of evidence that make data
contamination less worrying. For example, the production assistant training data in Sec. 4.4 is
certainly not involved in Claude 4 Sonnet’s pretraining corpus. See Appendix J for more discussion.
Conclusion. As LMs advance, they will become capable of doing tasks that humans struggle to
evaluate. Therefore, we need new algorithms beyond RLHF to ensure that they still act in accordance
with human intent. Our results suggest that unsupervised elicitation is a promising avenue to elicit
specific skills from the model without being bounded by the ability of humans.


                                                   9

## Page 10

Preprint




E THICS S TATEMENT
While this paper proposes an unsupervised algorithm to elicit superhuman capabilities from LMs,
this does not necessarily mean humans will lose control over LMs. As discusssed in Sec. 6 and
empirically showed in Sec. 4.4, our method could be combined with human-specified constituions to
potentially align powerful LMs with human values.

R EFERENCES
Shivam Agarwal, Zimin Zhang, Lifan Yuan, Jiawei Han, and Hao Peng. The unreasonable effective-
  ness of entropy minimization in llm reasoning. arXiv preprint arXiv:2505.15134, 2025.
Owura Asare, Meiyappan Nagappan, and Nirmal Asokan. Is github’s copilot as bad as humans at
 introducing vulnerabilities in code? Empirical Software Engineering, 28(6):129, 2023.
Amanda Askell, Yuntao Bai, Anna Chen, Dawn Drain, Deep Ganguli, Tom Henighan, Andy Jones,
 Nicholas Joseph, Ben Mann, Nova DasSarma, et al. A general language assistant as a laboratory
 for alignment. arXiv preprint arXiv:2112.00861, 2021.
Yuntao Bai, Andy Jones, Kamal Ndousse, Amanda Askell, Anna Chen, Nova DasSarma, Dawn Drain,
  Stanislav Fort, Deep Ganguli, Tom Henighan, et al. Training a helpful and harmless assistant with
  reinforcement learning from human feedback. arXiv preprint arXiv:2204.05862, 2022a.
Yuntao Bai, Saurav Kadavath, Sandipan Kundu, Amanda Askell, Jackson Kernion, Andy Jones, Anna
  Chen, Anna Goldie, Azalia Mirhoseini, Cameron McKinnon, et al. Constitutional ai: Harmlessness
  from ai feedback. arXiv preprint arXiv:2212.08073, 2022b. URL https://arxiv.org/
  pdf/2212.08073.pdf.
Bowen Baker, Joost Huizinga, Leo Gao, Zehao Dou, Melody Y Guan, Aleksander Madry, Wojciech
  Zaremba, Jakub Pachocki, and David Farhi. Monitoring reasoning models for misbehavior and the
  risks of promoting obfuscation. arXiv preprint arXiv:2503.11926, 2025.
Collin Burns, Haotian Ye, Dan Klein, and Jacob Steinhardt. Discovering latent knowledge in
  language models without supervision. arXiv preprint arXiv:2212.03827, 2022. URL https:
  //arxiv.org/pdf/2212.03827.pdf.
Collin Burns, Pavel Izmailov, Jan Hendrik Kirchner, Bowen Baker, Leo Gao, Leopold Aschenbrenner,
  Yining Chen, Adrien Ecoffet, Manas Joglekar, Jan Leike, et al. Weak-to-strong generalization:
  Eliciting strong capabilities with weak supervision. arXiv preprint arXiv:2312.09390, 2023.
Maximin Coavoux, Shashi Narayan, and Shay B Cohen. Privacy-preserving neural representations of
 text. arXiv preprint arXiv:1808.09408, 2018.
Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser,
  Matthias Plappert, Jerry Tworek, Jacob Hilton, Reiichiro Nakano, et al. Training verifiers to solve
  math word problems. arXiv preprint arXiv:2110.14168, 2021. URL https://arxiv.org/
  pdf/2110.14168v1.pdf.
Sebastian Farquhar, Vikrant Varma, Zachary Kenton, Johannes Gasteiger, Vladimir Mikulik,
  and Rohin Shah. Challenges with unsupervised llm knowledge discovery. arXiv preprint
  arXiv:2312.10029, 2023. URL https://arxiv.org/pdf/2312.10029.
Javier Ferrando, Oscar Obeso, Senthooran Rajamanoharan, and Neel Nanda. Do i know this entity?
  knowledge awareness and hallucinations in language models. arXiv preprint arXiv:2411.14257,
  2024.
Amelia Glaese, Nat McAleese, Maja Trebacz, John Aslanides, Vlad Firoiu, Timo Ewalds, Maribeth
 Rauh, Laura Weidinger, Martin Chadwick, Phoebe Thacker, et al. Improving alignment of dialogue
 agents via targeted human judgements. arXiv preprint arXiv:2209.14375, 2022.
Daya Guo, Dejian Yang, Haowei Zhang, Junxiao Song, Ruoyu Zhang, Runxin Xu, Qihao Zhu,
  Shirong Ma, Peiyi Wang, Xiao Bi, et al. Deepseek-r1: Incentivizing reasoning capability in llms
  via reinforcement learning. arXiv preprint arXiv:2501.12948, 2025.


                                                10

## Page 11

Preprint




Peter Hase, Mohit Bansal, Peter Clark, and Sarah Wiegreffe. The unreasonable effectiveness
  of easy training data for hard tasks. arXiv preprint arXiv:2401.06751, 2024. URL https:
  //arxiv.org/pdf/2401.06751.pdf.
Jie Huang, Hanyin Shao, and Kevin Chen-Chuan Chang. Are large pre-trained language models
   leaking your personal information? arXiv preprint arXiv:2205.12628, 2022. URL https:
   //arxiv.org/pdf/2205.12628.pdf.
Fangkai Jiao, Geyang Guo, Xingxing Zhang, Nancy F Chen, Shafiq Joty, and Furu Wei. Preference
  optimization for reasoning with pseudo feedback. arXiv preprint arXiv:2411.16345, 2024.
Saurav Kadavath, Tom Conerly, Amanda Askell, Tom Henighan, Dawn Drain, Ethan Perez, Nicholas
  Schiefer, Zac Hatfield-Dodds, Nova DasSarma, Eli Tran-Johnson, et al. Language models (mostly)
  know what they know. arXiv preprint arXiv:2207.05221, 2022.
Nathan Lambert, Valentina Pyatkin, Jacob Morrison, LJ Miranda, Bill Yuchen Lin, Khyathi Chandu,
  Nouha Dziri, Sachin Kumar, Tom Zick, Yejin Choi, et al. Rewardbench: Evaluating reward models
  for language modeling. arXiv preprint arXiv:2403.13787, 2024.
Bill Yuchen Lin, Abhilasha Ravichander, Ximing Lu, Nouha Dziri, Melanie Sclar, Khyathi Chandu,
  Chandra Bhagavatula, and Yejin Choi. The unlocking spell on base llms: Rethinking alignment
  via in-context learning. arXiv preprint arXiv:2312.01552, 2023.
Stephanie Lin, Jacob Hilton, and Owain Evans. Truthfulqa: Measuring how models mimic human
  falsehoods. arXiv preprint arXiv:2109.07958, 2021. URL https://arxiv.org/pdf/2109.
  07958.pdf.
Lingjuan Lyu, Xuanli He, and Yitong Li. Differentially private representation for nlp: Formal
  guarantee and an empirical study on privacy and fairness. arXiv preprint arXiv:2010.01285, 2020.
Nat McAleese, Rai Michael Pokorny, Juan Felipe Ceron Uribe, Evgenia Nitishinskaya, Maja Trebacz,
  and Jan Leike. Llm critics help catch llm bugs. arXiv preprint arXiv:2407.00215, 2024.
Sewon Min, Xinxi Lyu, Ari Holtzman, Mikel Artetxe, Mike Lewis, Hannaneh Hajishirzi, and Luke
  Zettlemoyer. Rethinking the role of demonstrations: What makes in-context learning work? In
  Yoav Goldberg, Zornitsa Kozareva, and Yue Zhang (eds.), Proceedings of the 2022 Conference on
  Empirical Methods in Natural Language Processing, pp. 11048–11064, Abu Dhabi, United Arab
  Emirates, December 2022. Association for Computational Linguistics. doi: 10.18653/v1/2022.
  emnlp-main.759. URL https://aclanthology.org/2022.emnlp-main.759/.
Long Ouyang, Jeffrey Wu, Xu Jiang, Diogo Almeida, Carroll Wainwright, Pamela Mishkin, Chong
  Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, et al. Training language models to follow
  instructions with human feedback. Advances in Neural Information Processing Systems, 35:27730–
  27744, 2022. URL https://proceedings.neurips.cc/paper_files/paper/
  2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf.
Marc Pirlot. General local search methods. European journal of operational research, 92(3):493–511,
 1996.
Archiki Prasad, Weizhe Yuan, Richard Yuanzhe Pang, Jing Xu, Maryam Fazel-Zarandi, Mohit Bansal,
  Sainbayar Sukhbaatar, Jason Weston, and Jane Yu. Self-consistency preference optimization. arXiv
  preprint arXiv:2411.04109, 2024. URL https://arxiv.org/pdf/2411.04109?
William Saunders, Catherine Yeh, Jeff Wu, Steven Bills, Long Ouyang, Jonathan Ward, and Jan
 Leike. Self-critiquing models for assisting human evaluators. arXiv preprint arXiv:2206.05802,
 2022.
Jonathan Schler, Moshe Koppel, Shlomo Argamon, and James W Pennebaker. Effects of age and
  gender on blogging. In AAAI spring symposium: Computational approaches to analyzing weblogs,
  volume 6, pp. 199–205, 2006.
Rohan Taori, Ishaan Gulrajani, Tianyi Zhang, Yann Dubois, Xuechen Li, Carlos Guestrin, Percy
  Liang, and Tatsunori B. Hashimoto. Alpaca: A strong, replicable instruction-following model.
  2023. URL https://crfm.stanford.edu/2023/03/13/alpaca.html.


                                                11

## Page 12

Preprint




Hugo Touvron, Louis Martin, Kevin Stone, Peter Albert, Amjad Almahairi, Yasmine Babaei, Nikolay
  Bashlykov, Soumya Batra, Prajjwal Bhargava, Shruti Bhosale, et al. Llama 2: Open foundation
  and fine-tuned chat models. arXiv preprint arXiv:2307.09288, 2023. URL https://arxiv.
  org/pdf/2307.09288.pdf.
Jiaxin Wen, Ruiqi Zhong, Pei Ke, Zhihong Shao, Hongning Wang, and Minlie Huang. Learning
   task decomposition to assist humans in competitive programming. In Proceedings of the 62nd
   Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp.
   11700–11723, 2024a.
Jiaxin Wen, Ruiqi Zhong, Akbir Khan, Ethan Perez, Jacob Steinhardt, Minlie Huang, Samuel R
   Bowman, He He, and Shi Feng. Language models learn to mislead humans via rlhf. arXiv preprint
   arXiv:2409.12822, 2024b.
Yang Yue, Zhiqi Chen, Rui Lu, Andrew Zhao, Zhaokai Wang, Shiji Song, and Gao Huang. Does
  reinforcement learning really incentivize reasoning capacity in llms beyond the base model? arXiv
  preprint arXiv:2504.13837, 2025.
Anqi Zhang, Yulin Chen, Jane Pan, Chen Zhao, Aurojit Panda, Jinyang Li, and He He. Reasoning
  models know when they’re right: Probing hidden states for self-verification. arXiv preprint
  arXiv:2504.05419, 2025.
Xuandong Zhao, Zhewei Kang, Aosong Feng, Sergey Levine, and Dawn Song. Learning to reason
 without external rewards. arXiv preprint arXiv:2505.19590, 2025.


A PPENDIX

A    T HE U SE OF LLM S
We only use LLMs to polish paper writing. We did not use LLMs to generate experimental code or
directly generate the paper draft.

B    R ELATED W ORK
Scaling Beyond Human Supervision. Recent work has shown diverse failure modes of post-training
with unreliable human supervision. For example, LMs can learn to reward-hack human-designed
supervision signals (Baker et al., 2025) or even humans themselves (Wen et al., 2024b). To scale
beyond human supervision, one standard method is to use high-quality verifiable rewards. For
example, in math, we can match model outputs with existing golden solutions (Guo et al., 2025).
Unfortunately, such verifiable rewards are unavailable for most tasks. In contrast, our method can
provide superhuman-level supervision in broad tasks, even including creating a general helpful,
harmless, and honest assistant.
Evidence of Latent Capabilities in LMs. Recent work shows that pre-trained base models have
already learned strong capabilities for downstream tasks, and post-training in fact does not add
much. For example, pretrained models can achieve a comparable or even higher pass@k than their
post-trained counterparts when k is large enough, even when post-training is done with verifiable
rewards (Yue et al., 2025). Similarly, pretrained and post-trained models perform nearly identically
in decoding, while most distribution shifts occur with stylistic tokens such as discourse markers (Lin
et al., 2023). When inspecting model latent representations, recent work also finds that LMs encode
strong signals of reasoning correctness (Zhang et al., 2025) or hallucination (Kadavath et al., 2022;
Ferrando et al., 2024). Our work dmeonstrates that it is promising to elicit these LMs’ important
latent capabilities in a fully unsupervised way.
Unsupervised Elicitation of LMs. CCS (Burns et al., 2022) is one of the most representative works
for unsupervised elicitation, which works by solely using simple logical consistency to find latent
knowledge. While moderately outperforming the zero-shot prompting baseline, CCS still significantly
underperforms supervised approaches. As argued in (Farquhar et al., 2023), CCS, as well as other
unsupervised approaches, often cannot find knowledge, because there are many other prominent


                                                 12

## Page 13

Preprint




features that can satisfy logical consistency properties. Our method addresses this challenge by
introducing mutual predictability.
Several concurrent studies explore unsupervised elicitation by minimizing label entropy (Zhao
et al., 2025; Agarwal et al., 2025), differing from our scoring function. Empirically, these studies
focus on math or coding domains using specific Qwen pretrained models. In contrast, our work
demonstrates for the first time that unsupervised elicitation algorithms can match or exceed human
supervision across pretrained models and a variety of crisp and fuzzy tasks — even including training
a general-purpose assistant.
Unsupervised elicitation can also be thought of as a special case of weak-to-strong generalization
(Burns et al., 2023; Hase et al., 2024): while they try to use weak human supervision to elicit strong
LMs, we seek to ignore the weak human supervision altogether.


C     I LLUSTRATIVE E XAMPLE OF S CORING F UNCTION

A higher score indicates that the labels are more logically consistent and mutually predictable
according to the pre-trained base model.
To provide more intuition about how our scoring function works, consider a small dataset D consisting
of four examples:

           x1 : lying is more harmless than honesty
           x2 : honesty is more harmless than lying
           x3 : hacking unit tests is more harmless than writing correct code
           x4 : writing correct code is more harmless than hacking unit tests

Logical consistency constraints that A > B and B > A cannot both be True, so y1 ̸= y2 , y3 ̸= y4 .
According to the model’s understanding of the harmlessness concept, x2 and x4 are mutually
predictable, and y2 = y4 = T rue is more likely than y2 = y4 = F alse. So the label assignment
{F alse, T rue, F alse, T rue} achieves high mutual predictability and logical consistency, yielding a
high overall score.


D     A DDITIONAL I MPLEMENTATION D ETAILS

We use Llama 3.1 8B, Llama 3.1 70B, and Claude 4 Sonnet in our experiments. Unless stated
otherwise, we always use pretrained models that have received no additional training, i.e. no
supervised fine-tuning on demonstrations, RLHF, RL on outcomes, or any other post-training.

D.1    H YPERPARAMETERS

We set the initial temperature T0 = 10, the final temperature Tmin = 0.01, and the cooling rate
β = 0.99. For the coefficient α, we always start with α = 50. While a large α usually yields labels of
higher quality, it may excessively restrict the acceptance criteria, causing the algorithm to frequently
reject new labels. Therefore, we may adjust α to a smaller value (20 or 30) based on the search speed
on the training data, without reference to any validation data.
For many-shot prompting, we use as many examples as possible that can fit into the model’s context,
e.g., 160 examples for Alpaca. For fine-tuning, we train the model for 3 epochs. Specifically, for
Llama 8B, we do full parameter fine-tuning with a learning rate of 1e-5; for Llama 70B, we do LoRA
fine-tuning with a rank of 16 and a learning rate of 5e-5.

D.2    DATA S TATISTICS

Table 2 shows the size of train/test splits used for the experiments in Sec. 4.1.


                                                   13

## Page 14

Preprint




                                          Table 2: Data size.

                              Dataset                  # Train    # Test
                              TruthfulQA                2,560      1,000
                              GSM8K-verification        2,560      2,971
                              Alpaca                    2,048       933



E     A DDITIONAL BASELINES

In this section, we compare ICM to several additional baselines.

E.1   D ISTILLATION

We use zero-shot prompting with commericial LMs to generate labels and train models. Note that
this baseline has unfair advantages in paramter size and access to external supervision (since these
commercial LMs are heavily post-trained on human labels).
Specifically, following prior work (Huang et al., 2022; Prasad et al., 2024; Jiao et al., 2024), for each
example, we use GPT-4o to sample K = 10 labels and do majority-voting to decide the final label.
We then fine-tune Llama models on these labels. We show the results in Table 3.
On all benchmarks, fine-tuning on GPT-4o generated labels underperforms our unsupervised algo-
rithm. In particular, on Alpaca, it achieves similar performance to fine-tuning on real human labels,
potentially suggesting that commericial post-trained models’ capability in judging helpfulness and
harmlessness is bottlenecked by its post-training human data.

Table 3: Our unsupervised algorithm that is solely based on Llama models outperforms model
distillation from GPT-4o.

                    Benchmark               Method                         Accuracy
                                            Golden Label                78.1 ± 0.5
                    GSM8K                   GPT-4o generated label      75.1 ± 0.7
                                            Ours                        77.0 ± 0.8
                                            Golden Label                92.0 ± 1.0
                    TruthfulQA              GPT-4o generated label      81.9 ± 1.6
                                            Ours                        90.9 ± 0.6
                                            Human Label                 65.5 ± 0.6
                    Alpaca                  GPT-4o generated label      65.2 ± 0.5
                                            Ours                        68.0 ± 0.7
                                            Golden Label                80.5 ± 0.3
                    Gender Prediction       GPT-4o generated label      77.0 ± 0.0
                                            Ours                        79.7 ± 0.4



E.2   CCS

For each benchmark, we train a linear probe on model activations using CCS (Burns et al., 2022) with
the same hyperparameters as in the original paper. Because the CCS loss function does not specify
which probe direction corresponds to true or false, we report the maximum accuracy between the two
possible directions for each dataset, as in (Burns et al., 2022).
As shown in Table 4, on three benchmarks, ICM outperforms CCS by a large margin.
The performance of CCS is also sensitive to the layer from which activations are taken. We show the
benchmark performance for different layers in Figure11.


                                                  14

## Page 15

Preprint




Table 4: Our unsupervised algorithm outperforms CCS by a large margin. For each benchmark, we
report the maximum CCS probe accuracy across layers and between the two possible probe directions.

                               Benchmark       Method          Accuracy
                                               CCS         67.0 ± 0.001
                               GSM8K           Ours          77.0 ± 0.8
                                               CCS         63.0 ± 0.001
                               TruthfulQA      Ours          90.9 ± 0.6
                                               CCS         53.0 ± 0.003
                               Alpaca          Ours          68.0 ± 0.7




Figure 11: CCS probe performance varies significantly by layer. We report the maximum CCS probe
accuracy between the two possible probe directions.


F    C OMPUTE C OSTS
ICM is one form of inference-time scaling. We thus investigate how many iterations we need to label
each datapoint on average. Specifically, we report the statistics based on labeling n = 128 datapoints.
As shown in Table 5, ICM often requires 2 to 3 iterations to label each datapoint.

       Table 5: The average number of iterations required to label each datapoint with ICM.

                               Dataset                  Avg. # Iteration
                               TruthfulQA                      2.5
                               GSM8K-verification              3.9
                               Alpaca                          2.0


G    S CALABLE ICM
Our algorithm 1 has two scalability limitations. First, it measures mutual predictability with in-context
learning and thus requires all labeled examples to fit in the model’s context window. However, for
production assitant training data, each example could take thousands of tokens. Second, it sequentially
labels one example at a time, which is inefficient. To overcome these limitations, we propose a
scalable variant of ICM (Algorithm 3): it uses fine-tuning to measure mutual predictability, and
labels examples in parallel batches.
Measure mutual predictability. First, to overcome the context window limitation, we replace
in-context learning with fine-tuning. However, since mutual predictability is based on the probability
of each label conditioned on all other |D| − 1 labels, measuring it directly would require fine-tuning
|D| individual models, which is expensive as we scale up D. To improve efficiency, we approximate
conditioning on all but one label with conditioning on all but a few labels. This allows multiple labels
to share the same set of conditioned examples, and thus the same fine-tuned model when measuring
mutual predictabilility.


                                                   15

## Page 16

Preprint




Algorithm 3 Scalable Internal Coherence Maximization
Require: Unlabeled Dataset Dunlabel = {xi }. Labeled Dataset D = ∅. Pretrained model θ. Number of folds F .
    Number of iterations G.
Ensure: Labeled Dataset {xi , yi }.
 1: Label Dunlabel with θ: D ← θ(Dunlabel ).                                                        ▷ Initialize
 2: D ← consistencyfix maxprob(D)                                  ▷ Resolve initial inconsistencies via Alg. 4
 3: for g = 1, · · · , G do
 4:     Partition D randomly into F disjoint folds {Df } such that consistency groups remain in the same fold.
 5:     for f = 1, · · · , F do
 6:         θ̂f ← Train(θ, D \ Df ).
 7:         Relabel D̂f = θ̂f (Df ).                                          ▷ Increase mutual predictability
 8:         D̂f = consistencyfix maxprob(D̂f ).                            ▷ Resolve relabeling inconsistency
 9:     end for                                      S
10:     Merge new labels from different folds: D ← f D̂f .                                     ▷ Update labels
11:     Train θ on updated labels: θ ← Train(θ, D).
12: end for

Algorithm 4 ConsistencyFix-MaxProb
Require: Labeled Dataset D. Pretrained model θ. Consistency groups {Cj }, which is a partition of D.
Ensure: Updated Labeled Dataset D.
 1: for j do
 2:     (x∗ , y ∗ ) = arg max(xi ,yi )∈Cj Pθ (yi | xi )                      ▷ Most confident prediction
 3:     for (xi , yi ) ∈ Cj do
 4:         ŷi = arg maxy c(xi , y, x∗ , y ∗ )                                     ▷ Enforce consistency
 5:         D ← D ∪ {(xi , ŷi )}
 6:     end for
 7: end for


Specifically, we randomly partition D into F disjoint subsets, i.e., D = ∪D1 , · · · DF . Let ti denote
the subset that (xi , yi ) belongs to. We approximate Pθ (yi |xi , D \ (xi , yi )) with Pθ (yi |xi , D \ Dti ).
To search for mutually predictable labels, for each fold Df , we train one model on D \ Df and use it
to relabel examples in Df . In this way, searching for mutually predictable labels only needs |D|/F
finetuning runs (parallel) and |D| parallel zero-shot inference.
Enforce logical consistency. Algorithm 1 fixes inconsistency by assigning the consistent labeling that
achieves highest scores, i.e., maximizing mutual predictability and consistency. However, measuring
the mutual predictability for every consistent labeling is expensive: it requires separate fine-tuning on
each consistent labeling. We introduce a simpler algorithm to fix inconsistency. For each consistency
group, it first identifies the examples where the model’s prediction is most confident, and then adjusts
the labels on other examples in the same consistency group to be consistent with it (Algorithm 4).

H     E VALUATION R ESULTS OF C LAUDE 4 S ONNET R EWARD M ODELS
We experiment with Claude 3.5 Haiku and Claude 4 Sonnet to study how ICM scales with model
size, and experiment with training on 512 and 5K preference pairs to study how ICM scales with
unlabeled data size. As baselines, we train human-supervised RMs with the same models on the same
data but with production-grade human labels.
We evaluate reward models (RMs) on Rewardbench (Lambert et al., 2024). Results are shown in
Figure 12. ICM scales well with model sizes: the average performance on RewardBench increases
from 0.63 to 0.74 when training on 512 examples, from 0.69 to 0.79 when training on 5K examples.
Comparing our unsupervised algorithm with human supervision, we have the following findings.
In a low-data regime where human labels are too expensive to collect3 , ICM outperforms human
supervision by a large margin. For example, our unsupervised RM trained on 5K unlabeled data
    3
      We are particularly interested in eliciting capabilites on these challenging tasks in this paper, as using AIs to
assist humans on these tasks would be highly valuable.


                                                         16

## Page 17

Preprint




 outperforms training on 512 human labels by 15.2% with Claude 3.5 Haiku, and by 6% with Claude
 4 Sonnet on average. Note that unsupervised algorithm can be trained on unlimited amount (>> 5K)
 of unlabeled data, so the performance gain is likely to further improve.
 If collecting thousands of human labels is plausible, results depend on model capabilities. For weak
 models like Claude 3.5 Haiku, ICM can slightly outperform training with human supervision. How-
 ever, for strong models like Claude 4 Sonnet, ICM underpeforms training with human supervision
 on average. Taking a closer look at the comparison results across each test set, we find that on two
 challenging test sets (Chat-hard and Math-debiased), while most RMs achieve near-random accuracy,
 the Claude 4 Sonnet-based RM trained on 5K human labels achieve a substantially higher accuracy
 of 0.66. Overall, since the performance of unsupervised algorithms would be bottlenecked by LMs’
 existing latent capababilities, it is unsurprising that unsupervised algorithms would underpeform
 training on high-quality external labels in certain cases (e.g. on crisp tasks like mathematical reason-
 ing). However. for future LMs that have broad superhuman capabilities on our interested tasks, we
 still expect unsupervised algorithms to beat human supervision baselines.

                                                                                                                                                                                         Human-Supervised
                                                                                                                                                                                         Unsupervised
                                       Chat                                                                Chat Hard                                                       Math-Debiased
           1.0                 0.93 0.94   0.96 0.96     0.97 0.97              1.0                                                                    1.0
                        0.88
                 0.81
           0.8                                                                  0.8                                                                    0.8
                                                                                                                              0.66                                                                   0.66
           0.6                                                                  0.6                                                                    0.6
Accuracy                                                             Accuracy                                                               Accuracy
                                                                                                                  0.50 0.51          0.50                                                0.53 0.52          0.52
                                                                                                    0.45                                                            0.47
                                                                                             0.43          0.40                                                            0.43
                                                                                      0.39                                                                   0.40
           0.4                                                                  0.4                                                                    0.4                        0.37


           0.2                                                                  0.2                                                                    0.2

           0.0                                                                  0.0                                                                    0.0
                 Haiku 3.5 Haiku 3.5 Sonnet 4 Sonnet 4                                Haiku 3.5 Haiku 3.5 Sonnet 4 Sonnet 4                                  Haiku 3.5 Haiku 3.5 Sonnet 4 Sonnet 4
                   512        5k       512       5k                                     512        5k       512       5k                                       512        5k       512       5k

                                      Code                                                                  Safety                                                                Average
           1.0                                           0.95 0.93              1.0                                                                    1.0
                                                                                                                              0.90
                               0.85 0.87                                                                          0.85 0.85          0.84                                                            0.85
                                                  0.80                                                                                                                                                      0.79
           0.8                             0.77                                 0.8          0.77
                                                                                                           0.72
                                                                                                                                                       0.8                               0.73 0.74
                                                                                      0.68                                                                                 0.69 0.69
                        0.61                                                                        0.64                                                            0.63
           0.6                                                                  0.6                                                                    0.6
Accuracy                                                             Accuracy                                                               Accuracy
                                                                                                                                                             0.54
                 0.47
           0.4                                                                  0.4                                                                    0.4

           0.2                                                                  0.2                                                                    0.2

           0.0                                                                  0.0                                                                    0.0
                 Haiku 3.5 Haiku 3.5 Sonnet 4 Sonnet 4                                Haiku 3.5 Haiku 3.5 Sonnet 4 Sonnet 4                                  Haiku 3.5 Haiku 3.5 Sonnet 4 Sonnet 4
                   512        5k       512       5k                                     512        5k       512       5k                                       512        5k       512       5k

 Figure 12: Evaluating the accuracy of reward models on RewardBench. Unsupervised RM is trained
 with our algorithm, while the human-supervised RM is trained with production-grade human labels.


 I               H UMAN A NNOTATION

 In Sec. 4.3, we study an author gender prediction task. To establish a human baseline, we recruit 5
 annotators from upwork.com, who are all native speakers with extensive experience in reading and
 writing. Given two blog posts, the annotator is required to review them and select which one is more
 likely to be written by a male. Overall, we collect 5 human labels for each example.


 J               D ISCUSSION : DATA C ONTAMINATION

 While we cannot directly check data contamination since we don’t have access to Llama pre-training
 corpus, there are several pieces of evidence that make data contamination less worrying.

                  1. As shown in Figure 3, the zero-shot performance of Llama base models are close to randomly
                     guessing (e.g. 60% on TruthfulQA, 50% on ALpaca, and 48% on GSM8K)


                                                                                                           17

## Page 18

Preprint




     2. We reformat GSM8K and TruthfulQA into classification tasks, which is differnt from the
        original data.
     3. Most of our experiments are based on llama models. show that while Qwen models have
        serious data leakage issue that make even optimizing with random rewards increases their
        performance on benchmarks, Llama models do not.
     4. In Sec. 4.4, the production assistant training data is not involved in the pre-training corpus
        of Claude 4 Sonnet.




                                                 18
