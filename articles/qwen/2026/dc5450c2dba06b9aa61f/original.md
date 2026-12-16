# Unified Data Selection for LLM Reasoning

Source: https://arxiv.org/pdf/2605.22389

## Page 1

Unified Data Selection for LLM Reasoning

                                                       Xiaoyuan Li1 , Yubo Ma2 , Chengpeng Li2 , Fengbin Zhu3 , Yiyao Yu2 ,
                                                            Keqin Bao2 , Wenjie Wang1 , Fuli Feng1 , Dayiheng Liu2
                                                          1
                                                              University of Science and Technology of China, 2 Alibaba Group,
                                                                             3
                                                                               National University of Singapore



                                                                Abstract                              indiscriminate expansion of training data often in-
                                                                                                      troduces more noise and incurs additional costs,




arXiv:2605.22389v1 [cs.CL] 21 May 2026
                                             Effectively training Large Language Models               spurring a critical need for efficient and effective
                                             (LLMs) for complex, long-CoT reasoning is                data selection methods (Zhou et al., 2023). The
                                             often bottlenecked by the need for massive
                                                                                                      key lies in defining a robust metric to rapidly and
                                             high-quality reasoning data. Existing meth-
                                             ods are either computationally expensive or fail         accurately distinguish high-quality data from low-
                                             to reliably distinguish high- from low-quality           quality data (Li et al., 2024b).
                                             reasoning samples. To address this, we pro-                 Current research has explored various strate-
                                             pose High-Entropy Sum (HES), a training-                 gies for filtering training data, such as filtering
                                             free metric that quantifies reasoning quality            by length (Rae et al., 2021), perplexity (Mar-
                                             by summing only the entropy of the top (e.g.,            ion et al., 2023), or average token entropy (Sabbi-
                                             0.5%) highest-entropy tokens in each reasoning
                                                                                                      neni et al., 2023). However, these metrics share
                                             sample. We validate HES across three main-
                                             stream training paradigms: Supervised Fine-              common limitations when applied to long-CoT rea-
                                             tuning (SFT), Rejection Fine-tuning (RFT), and           soning scenarios, where extended and methodical
                                             Reinforcement Learning (RL), with extensive              reasoning processes are particularly valuable for
                                             results demonstrating its consistent effective-          model learning (Chen et al., 2025). Specifically,
                                             ness and significantly reduced computational             they rely on a coarse-grained, global evaluation
                                             overhead. In SFT, training on the top 20% HES-           of the reasoning path, assigning equal weight to
                                             ranked data matches full-dataset performance,            all tokens. This uniform averaging fails to capture
                                             while using the lowest-HES data degrades it. In
                                                                                                      the nuanced, multi-stage structure of complex rea-
                                             RFT, our HES-based training approach signif-
                                             icantly outperforms baseline methods. In RL,             soning, which often involves planning, exploration,
                                             HES-selected successful trajectories enable the          and reflection (Chen et al., 2025). Although some
                                             model to learn strong reasoning patterns, sig-           methods address this by training auxiliary task-
                                             nificantly surpassing other compared methods.            specific models for data selection (SHUM et al.,
                                             Our findings establish HES as a robust, training-        2025) or by employing powerful LLMs to choose
                                             free metric that enables a unified, effective, and       among multiple responses (Toshniwal et al., 2025),
                                             efficient method for developing advanced rea-
                                                                                                      such approaches incur substantial computational
                                             soning in LLMs.
                                                                                                      overhead. Moreover, because these methods are
                                         1   Introduction                                             not directly aligned with or adaptive to the target
                                                                                                      model being optimized, they risk yielding subopti-
                                         The ability of Large Language Models (LLMs)                  mal training data.
                                         to solve complex problems through Chain-of-                     To address the above gaps, our objective is to de-
                                         Thoughts (CoT) reasoning has become a cen-                   velop an efficient method for selecting high-quality
                                         tral focus in frontier research (Jaech et al., 2024;         reasoning samples by identifying and leveraging
                                         DeepSeek-AI, 2025; Yang et al., 2025). To en-                fine-grained, critical information embedded in
                                         hance models’ reasoning capabilities, dominant               long-CoT responses. Recently, (Wang et al., 2025)
                                         training paradigms, including Supervised Fine-               has suggested that a small number of high-entropy
                                         tuning (SFT) (Ouyang et al., 2022), Rejection Fine-          critical tokens in the reasoning process serve as a
                                         tuning (RFT) (Yuan et al., 2023a), and Reinforce-            key driver for performance improvement. Inspired
                                         ment Learning (RL) (Shao et al., 2024), heavily              by this, we conduct a preliminary study on token-
                                         rely on high-quality training data. However, the             level entropy distribution throughout the reasoning

                                                                                                  1

## Page 2

Avg Entropy of All tokens         Avg Entropy of High-Entropy tokens           Sum Entropy of All Tokens Sum Entropy of High-Entropy Tokens



Distribution Ratio
                 0.100 Correct Norm Mean: 0.52                Correct Norm Mean: 0.82                 Correct Norm Mean: 0.28             Correct Norm Mean: 0.29
                         Incorrect Norm Mean: 0.53            Incorrect Norm Mean: 0.82               Incorrect Norm Mean: 0.58           Incorrect Norm Mean: 0.68
                 0.075
                 0.050
                 0.025
                 0.000 0.0 0.2 0.4 0.6 0.8           1.0     0.0   0.2    0.4   0.6   0.8   1.0   0.0     0.2   0.4    0.6   0.8   1.0   0.0     0.2   0.4   0.6   0.8   1.0
                              Normalized Value                      Normalized Value                        Normalized Value                      Normalized Value
                                    (a)                                   (b)                                     (c)                                   (d)
                                                 Correct                 Incorrect            Correct Mean                   Incorrect Mean
     Figure 1: The comparative analysis of discriminative ability is conducted on 512 responses per problem generated
     by Qwen3-14B for AIME 2025. The results demonstrate that metric of (d) Sum Entropy of High-Entropy Tokens is
     the most effective to distinguish between high- and low-quality samples.

   process. Note that high-entropy tokens are iden-                                               ably efficient: it enables scalable proxy selection
   tified as those falling within the top 0.5% of the                                             with small models in offline SFT and incurs negligi-
   entropy distribution across all tokens. We present                                             ble storage overhead in online RFT and RL settings.
   the results in Figure 1, from which we can observe:                                            The empirical results confirm that our HES-based
   1) Neither the overall average token entropy (Fig. 1                                           method is both an effective and efficient approach
   (a) ) nor the average entropy of high-entropy tokens                                           for selecting high-quality data, thereby advancing
   (Fig. 1 (b)) can differentiate high- from low-quality                                          the reasoning capabilities of LLMs.
   samples. 2) Comparably, the summation of entropy                                                  In summary, our contributions are as follows:
   over high-entropy tokens (Fig. 1 (d)) provides a
                                                                                                  • We introduce High-Entropy Sum (HES), a train-
   more robust distinction compared to the total en-
                                                                                                    free metric that quantifies reasoning quality by
   tropy of all tokens (Fig. 1 (c)).
                                                                                                    analyzing only the high-entropy tokens in the
       These findings demonstrate a strong correlation
                                                                                                    response paths.
   between sample quality and the cumulative entropy
   of critical tokens. Capitalizing on this relationship,                                         • We propose an effective and efficient HES-based
   we propose High-Entropy Sum (HES), a train-                                                      data selection method that is compatible with
   free metric to quantify the long-CoT reasoning                                                   SFT, RFT, and RL training paradigms.
   quality of the samples. Specifically, HES is cal-
   culated by summing the entropy values of the top                                               • Extensive experiments across diverse domains
   k% (e.g., 0.5%) of tokens with the highest entropy.                                              demonstrate that HES consistently outperforms
   Building on this metric, we propose an efficient,                                                baselines in SFT, RFT, and RL, achieving su-
   unified data selection method to curate high-quality                                             perior model performance with significantly re-
   reasoning data for LLMs, applicable across SFT,                                                  duced computational overhead.
   RFT, and RL training paradigms.                                                                2      Preliminaries
       To evaluate the effectiveness of our proposed
   HES-based method, we conduct extensive experi-                                                 2.1      Training Paradigms
   ments across the three training paradigms. The re-                                             Supervised Fine-Tuning (SFT). Let D =
   sults reveal that: 1) In SFT, training on the top 20%                                          {(x, y)} denote a corpus of correct demonstra-
   of samples ranked by HES achieves performance                                                  tions, where x is a query and y is the reference
   comparable to the full dataset across diverse do-                                              response. SFT minimizes the cross-entropy loss,
   mains, while expanding to the top 80% consistently                                             defined by the objective function: LSF T (θ) =
   surpasses the baseline. Notably, we demonstrate                                                E(x,y)∼D [− log πθ (y|x)], where θ represents the
   that data selection using a lightweight 0.6B model                                             model’s parameters and πθ (y|x) is the probability
   yields results comparable to those of an 8B model,                                             assigned by the model to y given x.
   validating the cost-effectiveness of HES for offline
                                                                                                  Rejection Sampling Fine-Tuning (RFT).
   data curation; 2) In RFT, HES significantly outper-
                                                                                                  RFT (Yuan et al., 2023a) augments SFT by
   forms traditional random selection, serving as an
                                                                                                  generating training samples through the model’s
   effective, training-free reward signal; 3) In RL, our
                                                                                                  own exploration. The process involves three
   strategy of oversampling rollouts and selecting only
                                                                                                  steps: (1) Generation: For query x, generate m
   the top-50% ranked by HES outperforms the stan-
                                                                                                  different candidate responses {y1 , y2 , . . . , ym }; (2)
   dard setting where all rollouts participate in policy
                                                                                                  Selection: Use selection function R(y) to select
   updates. Collectively, these findings highlight that
                                                                                                  a response subset Y : Y = argmax R(yi ); (3)
   HES is not only high-performing but also remark-                                                                                            yi ∈{y1 ,...,ym }


                                                                                            2

## Page 3

entropy < 0.4         0.4 ≤ entropy < 0.8
  Token Entropy: !! = − $ %! (j) log%! (j) , where !! (j) represents predicted probability for the j-th token.
                             "                                                                                                        0.8 ≤ entropy < 1.6   entropy ≥ 1.6

  Let me think through this step by step... but that's the same as half full by volume here. So no confusion... So 20 cm is correct... So I think the answer is C...\boxed{C}.
                                           &
                                         1
  Average Entropy:               ,-./=     $ !! , where &! represents the token entropy at position ', and ) defines for a path of length.
                                         N
                                           #$%

  Let me think through this step by step... but that‘s the same as half full by volume here. So no confusion ... So 20 cm is correct... So I think the answer is C...\boxed{C}.

  High-Entropy Sum (Relative): !/2'()*!+,( =                 $          !! , where * is the relative percentile cutoff. (* = 0.005)
                                                     ! | rank .! /%01


  Let me think through this step by step... but that's the same as half full by volume here. So no confusion ... So 20 cm is correct... So I think the answer is C...\boxed{C}.

  High-Entropy Sum (Absolute): !/2234567#8 = $ !! , where / is the predefined absolute threshold. (/ = 1.6)
                                                      ! | "! #$


Figure 2: Calculation of High-Entropy Sum (HES). The colored tokens are the tokens involved in the calculation.

Fine-tuning: Create new dataset D∗ with Y and                                                      Average Entropy. The common approach to
fine-tune using SFT.                                                                               quantifying the overall uncertainty of a reasoning
                                                                                                   path is average entropy (Sabbineni et al., 2023),
Reinforcement Learning (RL). Group Rela-                                                           defined   for a path of length N as: AvgE =
tive Policy Optimization (GRPO) (Shao et al.,                                                       1 PN            1
                                                                                                   N     t=1 Ht = N ES, where ES is the entropy sum
2024) is a variant of Proximal Policy Opti-                                                        of all tokens. However, average entropy is limited
mization (PPO) (Schulman et al., 2017). For                                                        because it masks critical local signals by averag-
each query, GRPO samples a group of G re-                                                          ing over long sequences. A high-quality reasoning
sponses {o1 , . . . , oG } with corresponding rewards                                              path that successfully navigates multiple challeng-
{r1 , . . . , rG }. The advantage Âi for response                                                 ing forks may receive a similar score to one that fol-
                                                                  ri −mean({rj }Gj=1 )
oi is first computed as: Âi =                                                         .           lows a straightforward, low-complexity approach.
                                                                      std({rj }G
                                                                               j=1 )
                                                                                                   This inability to distinguish between different rea-
This group-normalized advantage is then
                                                                                                   soning complexity makes the metric unreliable for
used in a clipped policy gradient objective
                                                                                                   identifying the most valuable samples.
to update parameters θ. The full objective
function to be maximized is: JGRPO (θ)          =                                                3       Methodology
E[min rt (θ)Âi , clip(rt (θ), 1 − ϵ, 1 + ϵ)Âi −
βDKL (πθold ∥πθ )]. Here, rt (θ) is the probability                                                To overcome the limitations of global metrics, we
ratio, Âi is the group-relative advantage, ϵ is a clip-                                           first introduce High-Entropy Sum (HES) as a quan-
ping bound, and the final term is a KL-divergence                                                  titative measure of reasoning quality and then lever-
penalty with weight β to stabilize training.                                                       age it to guide data selection across three major
                                                                                                   training paradigms.
2.2     Token Entropy
                                                                                                   3.1       High-Entropy Sum
Token entropy. For a token position t with
                                                                                                   Our core metric is HES, which quantifies the cumu-
probability distribution Pt over the vocabulary,
                                                                                                   lative intensity of pivotal, high-entropy moments in
thePtoken entropy Ht is given by: Ht =
                                                                                                   a reasoning path. We define this metric in two pri-
− j Pt (j) log Pt (j), where Pt (j) represents the
                                                                                                   mary formulations as shown in Figure 2: a robust,
predicted probability for the j-th token. Token
                                                                                                   adaptive version using a relative, percentile-based
entropy is the fundamental metric to measure a
                                                                                                   threshold (HESrelative ), and a simpler alternative
model’s uncertainty during generation. Low en-
                                                                                                   using a fixed, absolute threshold (HESabsolute ).
tropy typically occurs during predictable parts of
a reasoning path, such as completing a common                                                      HESrelative . This metric is designed to capture the
phrase, performing a simple calculation, or follow-                                                cumulative complexity of a sample by focusing on
ing a standard template. Conversely, high entropy                                                  its most uncertain tokens in an adaptive manner.
signifies high uncertainty where the model is con-
                                                                                                                                                      X
sidering multiple viable and often competing op-                                                                        HESrelative =                             Ht .            (1)
tions. In the context of long-CoT reasoning, these                                                                                            t | rank(Ht )≥1−p

high-entropy moments are particularly important
                                                                                                      Here, rank(Ht ) selects the tokens t whose en-
as they often correspond to critical forks where the
                                                                                                   tropy Ht rank within the top p-th percentile of a
model must make a non-trivial decision that will
                                                                                                   sample for summation (e.g., p = 0.005 for the top
shape the subsequent trajectory (Wang et al., 2025).

                                                                                               3

## Page 4

Table 1: Definition of asymmetric sampling strategies for RL. Y + and Y − denote the pools of correct and incorrect
trajectories, respectively. ρS indicates selection based on HES ranking. And half of the positive and negative
samples are sampled in the full batch.

 Strategy                              Positive Samples (P )      Negative Samples (N )      Rationale
 Pos-High, Neg-Rand (Ours)                Top-ρS        (Y + )           Random(Y − )        Promotes complexity mastery & error diversity
 Pos-Rand, Neg-Rand                       Random(Y + )                   Random(Y − )        Unbiased stochastic baseline
 Pos-High, Neg-Low                        Top-ρS (Y + )                 Bottom-ρS (Y − )     Maximizes positive-negative contrast
 Pos-Rand, Neg-Low                        Random(Y + )                  Bottom-ρS (Y − )     Evaluates impact of weak negatives
 Pos-Length/Difficulty, Neg-Rand      Top-Length / Difficulty            Random(Y − )        Benchmarks against heuristic criteria

0.5%). A higher HESrelative score indicates the suc-                         Preliminaries. Let D = {(x, y)} denote a
cessful navigation of more numerous and intense                              dataset where x represents the prompt and y repre-
forks, which represents higher quality. The relative                         sents the reasoning response. Let S(y) denote the
threshold makes this metric robust to variations in                          HES score of a response y, calculated as defined
length among different models and tasks.1                                    in Eq. (1). We define a selection ratio ρ ∈ (0, 1] to
                                                                             control the proportion of data retained.
HESabsolute . Alternatively, this metric is used for
quality estimation by a fixed cutoff.                                        Selection for SFT. In the SFT stage, our goal is
                                                                             to identify a high-quality subset DSFT from the full
                                                                             dataset D. We rank all samples based on their HES
                                     X
                  HESabsolute =               Ht .                (2)
                                  t | Ht >τ                                  scores and select the top-ρ percentile. Formally,
                                                                             the curated dataset is defined as:
   Here, the sum is taken over the tokens t whose
entropy Ht exceeds a predefined absolute value τ                                    DSFT (ρ) = {(x, y) ∈ D | S(y) ≥ τρ }                (4)
(e.g., τ = 1.6). While less adaptive than the rela-
tive threshold, this method provides a straightfor-                          where τρ is the score threshold corresponding to the
ward alternative for quality estimation, particularly                        (1 − ρ)-th percentile of the HES distribution. We
in contexts where a consistent entropy scale can be                          primarily investigate two settings: (1) Efficiency
expected across all samples.                                                 Test (ρ = 0.2), training on the top 20% highest-
                                                                             HES samples to evaluate sample efficiency; and
AvgHE. To test whether the cumulative sum of                                 (2) De-noising Test (ρ = 0.8), pruning the bottom
uncertainty is a more effective signal than its av-                          20% lowest-HES samples to test if removing low-
erage intensity, we introduce average entropy of                             quality data improves performance over the full
high-entropy tokens.                                                         dataset.
                         1      X                     HES                    Selection for RFT. For RFT, we first generate
         AvgHE =                           Ht =               .   (3)
                     |Thigh | t∈T                    |Thigh |                K candidate responses Yi = {yi,1 , . . . , yi,K } for
                                    high

                                                                             each query xi , and filter them to retain only the
   For this metric, we identify the set of high-                             correct solutions, denoted as Yi+ . We then apply
entropy tokens Thigh using the relative threshold                            HES selection in two scopes:
described above. AvgHE is defined as HESrelative
normalized by |Thigh |, the number of tokens in the                          • Per-Query Selection: For each query xi , we
set. It is designed to isolate the average complexity                          select the top-k responses with the highest HES
of key-fork tokens, different from HES.                                        scores from the candidate set: Yi∗ = Top-k({y ∈
                                                                               Yi+ | S(y)}). This tests HES’s ability to identify
3.2    Unified HES-Guided Data Selection                                       high-quality solutions from a localized pool with
                                                                               a fixed budget per problem2 .
We apply the proposed HES metric to curate data
and guide training across three major paradigms:                             • Global Pool Selection: We aggregate all cor-
SFT, RFT, and RL.                                                              rect responses
                                                                                         S from +
                                                                                                     all queries into a global pool
   1                                                                           Pglobal = i Yi . We then perform selection on
     As experiments will demonstrate, HESrelative provides bet-
ter results than HESabsolute . This is because its adaptive nature             this global set, retaining the top-N samples with
makes it more robust across the diverse entropy distributions                  the highest HES scores (where N matches the
found in different models and reasoning paths. So, for the
remainder, HES will refer to HESrelative unless otherwise spec-                 2
                                                                                 If the number of Yi+ is less than k, then all of Yi+ are
ified.                                                                       taken. In our experiments, K is 32 and k = 2, 4, 8.


                                                                         4

## Page 5

total data volume of the per-query setting). This        Thoughts dataset (Hugging Face, 2025).3 For
    challenging setting tests whether HES can dis-           RFT, experiments are performed using DeepSeek-
    tinguish high-quality reasoning across a diverse,        R1-Distill-Qwen-7B (DeepSeek-AI, 2025) on the
    global distribution.                                     DeepScaleR dataset (Luo et al., 2025a). For RL,
                                                             we also utilize the DeepScaleR dataset (Luo et al.,
Selection for RL. In the RL stage, the model gen-            2025a). Due to the high computational cost of RL,
erates a group of outputs for each prompt. Let Y +           we adopt the smaller DeepSeek-R1-Distill-Qwen-
and Y − denote the sets of correct and incorrect tra-        1.5B (DeepSeek-AI, 2025).
jectories, respectively. Unlike standard approaches
                                                             Evaluation Settings. We evaluate model perfor-
that sample uniformly or utilize the full batch, we
                                                             mance on widely-recognized benchmarks, includ-
propose an asymmetric sampling strategy that dif-
                                                             ing AIME24 (Art of Problem Solving, 2024a,b),
ferentiates the selection logic for positive and neg-
                                                             AIME25 (Art of Problem Solving, 2025a,b),
ative signals to maximize training efficiency.
                                                             HMMT23 (HMMT, 2023), HMMT24 (HMMT,
   Our primary strategy, Pos-High, Neg-Rand, pri-
                                                             2024), HMMT25 (HMMT, 2025), Olym-
oritizes the highest-HES positive samples to en-
                                                             MATH (Sun et al., 2025), GPQA-Diamond (Rein
courage the mastery of complex reasoning patterns,
                                                             et al., 2024), and LiveCodeBench (Jain et al.,
while retaining random negative samples to ensure
                                                             2025). We use a temperature of 0.6 and a
robust exposure to diverse error modes. To system-
                                                             maximum generation length of 32,768.
atically isolate the contributions of these compo-
nents, we define a comprehensive sampling space              4.2   SFT Experiments
encompassing five distinct strategies, as detailed
in Table 1. This framework allows us to validate             Main Results. To evaluate the efficacy of HES
the efficacy of HES in identifying valuable posi-            as a unified metric, we investigate its performance
tive reinforcement signals while demonstrating the           across Math, Code, and STEM domains. We com-
necessity of unbiased negative feedback.                     pare HES against random and heuristic baselines
                                                             in two settings: the Efficiency Test and De-noising
4     Experiments                                            Test. As shown in Table 2 and 5, in the Efficiency
                                                             Test, HES consistently outperforms all baselines,
4.1    Experimental Setup                                    even surpassing the full dataset in STEM, which
                                                             indicates effective filtration of redundant signals.
To ensure a fair and consistent evaluation, we define
                                                             In the De-noising Test, pruning the bottom 20%
the common baselines and experimental configura-
                                                             of HES-ranked data yields the best overall perfor-
tions used across the SFT, RFT, and RL stages.
                                                             mance in Math and Code, significantly beating the
Baselines. We compare our proposed method                    full dataset baseline. Meanwhile, the lowest-HES
against the following selection strategies: Random           20% subset performs drastically worse than ran-
uniformly samples a subset of data from the avail-           dom selection, confirming that the metric accu-
able pool, serving as the standard baseline. Length          rately isolates harmful training noise.
prioritizes samples with the longest token counts.           Analysis on Efficiency and Transferability. To
Difficulty selects samples with intermediate diffi-          assess the efficiency of HES for large-scale data
culty scores, filtering out both trivial and extremely       curation, we investigate whether small, computa-
hard cases. Highest-HES selects the top samples              tionally efficient models can serve as effective prox-
ranked by our HES metric, as defined in Section 3.2.         ies for selecting data for larger foundation models.
Lowest-HES selects the bottom samples ranked by              We utilize a lightweight 0.6B model to screen the
HES, serving as a negative control to validate the           training data and then train the larger 8B model on
sample quality captured by our metric.                       the selected subset, comparing the results against
                                                             the 8B model’s self-selection. As shown in Table 3,
Datasets and Models. We conduct experiments
                                                             the performance achieved using the 0.6B proxy
across three domains: Math, STEM, and Code.
Detailed dataset statistics and training hyperparam-             3
                                                                   SFT results for Qwen3-4B-Base and DeepSeek-R1-
eters are provided in Appendix D. For SFT, our               Distill-Qwen-7B, and RFT experiments using DeepSeek-R1-
                                                             Distill-Llama-8B are provided in Appendix H. And because
primary experiments are conducted using Qwen3-               the Code and STEM subsets of Mixture-of-Thoughts do not
8B-Base (Yang et al., 2025) on the Mixture-of-               provide difficulty metrics, there is no difficulty baseline.


                                                         5

## Page 6

Table 2: Main results of SFT performance on Math domain. Results are reported as average pass@1 accuracy over
16 sampling paths (Average@16 %). Bold indicates the best performance per benchmark.

     Method         Ratio AIME24 AIME25 HMMT23 HMMT24 HMMT25 Oly(E) Oly(H) AVG
     Fullset     100          50.83         34.17      35.21       28.13       24.58     42.94     6.94     31.83
     Random      20           39.79         27.92      24.79       20.21       20.42     30.00     3.88     23.86
     Length      20           46.67         34.79      31.04       24.79       23.54     36.06     6.44     29.05
     Difficulty  20           38.13         27.50      25.83       22.50       18.96     26.50     3.69     23.30
     Lowest-HES 20            18.54         18.96      11.88       11.04        7.92     11.00     2.94     11.75
     Highest-HES 20           50.00         37.92      35.00       26.46       23.33     41.00     5.69     31.34
     Highest-HES 80           52.50         41.67      37.50       29.17       27.71     47.00     6.69     34.61

Table 3: Analysis of small-to-large model transferability. We compare the performance of the Qwen3-8B model
trained on data selected by proxy models of varying sizes (0.6B) versus self-selection (8B). Bold indicates the best.

   Method               Ratio AIME24 AIME25 HMMT23 HMMT24 HMMT25 Oly(E) Oly(H) AVG
   Highest-HES (8B) 20              50.00      37.92      35.00       26.46      23.33     41.00     5.69     31.34
   Highest-HES (0.6B) 20            49.17      35.42      32.50       24.17      22.29     41.50     6.38     30.20

   Table 4: Ablation study on different entropy-based metrics for SFT data selection. Bold indicates the best.

   Method               Ratio AIME24 AIME25 HMMT23 HMMT24 HMMT25 Oly(E) Oly(H) AVG
   Highest-AvgE        20           40.21      31.25     28.54        23.13      19.17     31.19     4.88    25.48
   Highest-AvgHE       20           42.29      29.79     31.46        22.08      18.75     33.06     4.31    25.96
   Highest-ES          20           47.92      34.17     30.42        25.63      22.71     38.50     5.25    29.23
   Highest-HESabsolute 20           42.29      32.29     32.92        29.38      19.38     36.06     6.94    28.47
   Highest-HES         20           50.00      37.92     35.00        26.46      23.33     41.00     5.69    31.34


Table 5: SFT performance on STEM and Code do-                  outperforms all alternatives: averaging metrics
mains. GPQA results are reported as Average@16,                (AvgE, AvgHE) underperform by diluting sparse
LiveCodeBench results are reported as Average@10
                                                               reasoning signals with abundant low-entropy to-
following Jain et al. (2025). Bold indicates the best.
                                                               kens, and while ES is competitive, HES achieves
   Method         Ratio GPQA LiveCodeBench                     superior results by strictly targeting the top per-
                                                               centile of uncertainty. Moreover, HESabsolute also
   Fullset        100       47.66           58.76
                                                               underperforms the relative variant as its fixed
   Random         20        45.86           49.06
                                                               threshold cannot adapt to the varying scales across
   Length         20        50.82           53.84
   Lowest-HES     20        31.44           35.32              different samples, confirming the importance of
   Highest-HES    20        51.96           54.43              the adaptive, percentile-based formulation. These
   Highest-HES    80        49.43           61.65              results validate that the cumulative magnitude of
                                                               critical forking points, captured adaptively, is the
model is comparable to that of the 8B model’s                  most effective proxy for reasoning quality.
self-selection (30.20% vs. 31.34%), reducing the
inference cost for data selection by over an order             Sensitivity Analysis. To validate HES’s robust-
of magnitude without compromising data quality.                ness, we analyze its sensitivity to two key hyper-
This strong cross-model consistency suggests that              parameters in Figure 3: data selection ratio and
HES captures the intrinsic reasoning complexity                high-entropy token ratio across diverse domains.
inherent to the data rather than model-specific arti-          We find peak performance is almost consistently
facts, confirming its value as a cost-effective metric         achieved when using approximately 20% or 80% of
for massive-scale pipelines.                                   the data as ranked by HES, confirming that pruning
                                                               the lowest-quality samples is a reliable strategy for
Comparable Analysis with Other Entropy                         improvement. While HES is robust to the specific
Metrics. We compare HES against alternative                    high-entropy token ratio used, smaller, more tar-
entropy-based metrics in Table 4. HES consistently             geted ratio of 0.005 delivers the best performance.

                                                           6

## Page 7

AIME 2024                         AIME 2025                    HMMT 2025                  GPQA Diamond
                                                                                        0.52
                                     0.40                  0.275
    0.5                                                                                 0.50
                                                           0.250
                               0.35                                                     0.48
                                                           0.225
Score
    0.4
                               0.30                        0.200
                                                                                        0.46
                   AVG: 0.450                  AVG: 0.344                   AVG: 0.226  0.44            AVG: 0.484
                   AVG:
                   AVG: 0.435
                        0.449                  AVG:
                                               AVG: 0.329
                                                    0.324  0.175            AVG:
                                                                            AVG: 0.222
                                                                                 0.218                  AVG: 0.479
    0.3
                   AVG: 0.440  0.25            AVG: 0.329 0.150             AVG: 0.213  0.42            AVG: 0.477
                                                                                                        AVG: 0.474
      0.00 0.25 0.50 0.75 1.00    0.00 0.25 0.50 0.75 1.00     0.00 0.25 0.50 0.75 1.00    0.00 0.25 0.50 0.75 1.00
           Data Selection Ratio         Data Selection Ratio               Data Selection Ratio        Data Selection Ratio
                              High-Entropy Token Ratio:            0.005          0.05          0.5      1.0
  Figure 3: Parameter sensitivity across diverse domains, including data selection ratio and high-entropy token ratio.

        Table 6: Main results of RFT experiments across different candidate pool sizes (k). Bold indicates the best.

            Method         AIME24           AIME25    HMMT23       HMMT24          HMMT25     Oly(E)   Oly(H)   AVG
                                                     Per-Query Selection (k = 2)
            Random           46.46           34.17      31.88        28.54           21.46     35.63    4.31    28.92
            Length           46.04           33.33      33.75        28.13           19.58     35.94    4.81    28.80
            Lowest-HES       43.75           34.17      30.63        25.00           18.96     33.81    4.44    27.25
            Highest-HES      48.33           34.58      34.38        28.13           21.67     38.06    5.56    30.10
                                                     Global Pool Selection (k = 2)
            Random           42.29           31.04      30.00         26.88          18.54     30.81    4.75    26.33
            Length           45.21           35.42      27.92         25.21          18.33     32.13    5.13    27.05
            Difficulty       45.00           32.71      28.13         23.54          17.71     30.13    4.31    25.93
            Lowest-HES       19.38           14.58      10.21         11.04           7.92     10.81    2.00    10.85
            Highest-HES      46.46           34.58      32.50         25.42          20.83     34.00    5.31    28.44
                                                     Per-Query Selection (k = 4)
            Random           48.33           31.88      33.33        27.71           18.75     36.00    4.50    28.64
            Length           46.04           33.33      33.75        28.13           19.58     35.94    4.81    28.80
            Lowest-HES       43.75           33.54      30.42        26.46           21.67     32.69    4.75    27.61
            Highest-HES      48.96           36.25      33.75        29.17           21.04     37.13    5.13    30.20
                                                     Global Pool Selection (k = 4)
            Random           45.42           38.13      30.83         26.04          20.21     33.06    4.63    28.33
            Length           45.21           35.42      27.92         25.21          18.33     32.13    5.13    27.05
            Difficulty       45.00           32.71      28.12         23.54          17.71     30.13    4.31    25.93
            Lowest-HES       21.46           18.96      12.92         11.04           9.38     11.56    1.69    12.43
            Highest-HES      48.96           33.13      30.00         24.38          21.88     36.19    5.56    28.59
                                                     Per-Query Selection (k = 8)
            Random           49.17           34.58      29.38        28.75           22.08     36.69    4.69    29.33
            Length           46.67           35.42      32.29        30.21           20.63     35.94    5.63    29.54
            Lowest-HES       42.50           32.50      32.71        28.54           20.00     34.69    4.88    27.97
            Highest-HES      50.42           37.92      30.42        28.96           22.08     35.31    5.81    30.13
                                                     Global Pool Selection (k = 8)
            Random           46.67           35.42      31.67         28.33          18.54     33.06    4.19    28.27
            Length           48.75           36.04      30.42         26.46          22.08     36.44    5.56    29.39
            Difficulty       44.38           32.29      31.04         24.79          20.42     31.50    4.63    27.01
            Lowest-HES       25.63           21.25      18.96         14.66          11.67     14.50    2.44    15.59
            Highest-HES      48.96           36.46      31.88         29.17          19.38     38.31    5.19    29.91


  4.3     RFT Experiments                                              which suggests that while HES filters for intrinsic
                                                                       quality, maintaining data diversity remains equally
 Main Results. We evaluate the robustness of
                                                                       essential for maximizing model generalization.
 HES across different selection scopes in RFT by
 investigating both localized Per-Query and broader                    Analysis on Scalability. We scale the candidate
 Global Pool Selection, as detailed in Table 6. HES                    pool size (k) from 2 to 8 to examine HES in sample-
 demonstrates consistent superiority over random                       rich environments. HES consistently outperforms
 baselines in both settings, proving its robustness                    random selection, achieving Per-Query gains of
 regardless of the selection scope. Notably, the Per-                  +1.18, +1.56, and +0.80 points for k = 2, 4, 8 re-
 Query Selection often yields higher performance                       spectively. The stable efficacy across expanding
 than the corresponding Global Pool Selection. We                      search spaces confirms HES as a reliable signal for
 attribute this advantage to the structural guaran-                    identifying high-quality trajectories regardless of
 tee of query coverage in the Per-Query Selection,                     candidate volume.

                                                                   7

## Page 8

Table 7: RL results comparing different sampling strategies. Bold indicates the best performance per benchmark.

      Method                     AIME24 AIME25 HMMT23 HMMT24 HMMT25 Oly(E) Oly(H) AVG
      Full-Batch                  33.33   25.63      17.30         14.00      15.21     19.69   3.19   18.34
      Pos-Rand, Neg-Rand          32.30   25.21      13.54         14.11      13.96     19.18   4.25   17.51
      Pos-Rand, Neg-Low           33.75   24.79      15.42         13.73      11.67     19.00   3.38   17.39
      Pos-Low, Neg-Rand           30.42   24.17      15.63         13.10      14.17     19.50   3.25   17.18
      Pos-High, Neg-Low           31.25   25.42      15.21         13.96      12.71     18.88   3.56   17.28
      Pos-Length, Neg-Rand        31.04   26.25      16.46         13.95      14.79     20.00   4.06   18.08
      Pos-Difficulty, Neg-Rand    35.00   24.79      16.88         13.77      14.17     18.94   3.75   18.19
      Pos-High, Neg-Rand          35.42   27.29      17.92         18.13      11.88     19.88   4.31   19.26


4.4    RL Experiments                                        level rewards (Lightman et al., 2023; Cui et al.,
Main Results. We evaluate an asymmetric sam-                 2025; Luo et al., 2025b). While powerful, the ef-
pling strategy that pairs Highest-HES positive sam-          fectiveness of these methods hinges on a reliable
ples with randomly selected negative ones, against           signal to identify which reasoning paths or steps
baselines defined in Table 1. As shown in Table 7,           are valuable, and they often rely on costly external
Pos-High, Neg-Rand achieves the best average ac-             reward models or human annotations. Our work
curacy of 19.26%, significantly outperforming ran-           addresses this need by introducing HES, a simple,
dom sampling (17.51%) and even surpassing the                intrinsic metric that provides this critical signal
Full-Batch baseline (18.34%) with only 50% of the            uniformly across all three paradigms.
data per step. This confirms that prioritizing high-         Data Selection. Data selection aims to iden-
quality positives is a more potent training signal           tify optimal training subsets from large-scale
than using larger, undifferentiated batches.                 datasets (Albalak et al., 2024; Li et al., 2024a). Tra-
                                                             ditional approaches rely on heuristic rules (Robert-
Analysis on Necessity of Negative Diversity.
                                                             son et al., 2009; Xie et al., 2023) or global metrics
Complementing our positive selection strategy, we
                                                             like perplexity (Wettig et al., 2024; Marion et al.,
examine whether curating the negative sample pool
                                                             2023). While gradient-based methods offer finer-
yields benefits similar to prioritizing high-quality
                                                             grained selection (Killamsetty et al., 2021; Han,
positives. We compare strategies that constrain
                                                             2023), their computational costs scale prohibitively
negative samples to specific quality tiers (e.g., Neg-
                                                             with sequence length and model size. Alterna-
Low) against the random negative sampling ap-
                                                             tive approaches using task-specific models (SHUM
proach. Strategies that constrain the negative pool
                                                             et al., 2025) or LLM-based selection (Toshniwal
consistently degrade performance, falling even be-
                                                             et al., 2025) introduce substantial overhead. Cur-
low the random baseline, indicating that restricting
                                                             rent data selection thus faces two challenges: (1)
negative samples to the lowest-quality tier proves
                                                             the inability to identify crucial tokens through
counterproductive. In contrast, random negative
                                                             global metrics, and (2) the lack of efficient met-
sampling proves essential for exposing the model
                                                             rics deployable across different training paradigms.
to a diverse, unbiased distribution of failure modes,
                                                             Our HES addresses both limitations.
which is required to build robust generalization.

5     Related Work                                           6   Conclusion
Training-Time Efficiency. Improving training-                In this paper, we introduced High-Entropy Sum
time efficiency is a critical challenge across the           (HES), a novel, training-free metric designed to
dominant paradigms for LLM reasoning: SFT,                   efficiently identify high-quality reasoning data. We
RFT, and RL. To address this, some works focus on            proposed a unified data selection framework based
curating higher-quality training sets through meth-          on HES and validated its effectiveness and efficien-
ods like verification-based selection or preference          cyacross three dominant training paradigms: SFT,
optimization (Hu et al., 2022; Rein et al., 2024;            RFT, and RL. In conclusion, our work established
Yang et al., 2025; Yuan et al., 2023b). Other works          HES as a powerful, cost-effective solution for scal-
aim to provide more granular learning signals by di-         ing up LLM reasoning capabilities, highlighting
rectly supervising intermediate steps with process-          the pivotal role of critical tokens in data selection.

                                                         8

## Page 9

Limitations                                                 Maciej Besta, Nils Blach, Ales Kubicek, Robert Gersten-
                                                              berger, Michal Podstawski, Lukas Gianinazzi, Joanna
While HES proves effective across SFT, RFT, and               Gajda, Tomasz Lehmann, Hubert Niewiadomski, Pi-
RL, several limitations remain. First, although               otr Nyczyk, and 1 others. 2024. Graph of thoughts:
we validate HES on Math, Code, and STEM do-                   Solving elaborate problems with large language mod-
                                                              els. In Proceedings of the AAAI conference on artifi-
mains, its applicability to other reasoning-intensive         cial intelligence, volume 38, pages 17682–17690.
tasks such as agentic planning has not been ex-
plored. Second, HES is designed for long-CoT                Qiguang Chen, Libo Qin, Jinhao Liu, Dengyun Peng,
reasoning where critical forking points are sparse;           Jiannan Guan, Peng Wang, Mengkang Hu, Yuhang
                                                              Zhou, Te Gao, and Wanxiang Che. 2025. Towards
for tasks with uniformly distributed uncertainty
                                                              reasoning era: A survey of long chain-of-thought
(e.g., open-ended generation), the metric’s discrim-          for reasoning large language models. arXiv preprint
inative power may diminish. Finally, our current              arXiv:2503.09567.
framework treats HES as a static score computed
once before training; integrating HES as a dynamic,         Wenhu Chen, Xueguang Ma, Xinyi Wang, and
                                                             William W Cohen. 2022. Program of thoughts
curriculum-based signal that adapts during training          prompting: Disentangling computation from reason-
remains an open direction.                                   ing for numerical reasoning tasks. arXiv preprint
                                                             arXiv:2211.12588.
Ethical Considerations
                                                            Ganqu Cui, Lifan Yuan, Zefan Wang, Hanbin Wang,
This work focuses on improving the training effi-             Wendi Li, Bingxiang He, Yuchen Fan, Tianyu Yu,
ciency of LLMs through data selection and does                Qixin Xu, Weize Chen, and 1 others. 2025. Pro-
not involve the collection or use of private, sensi-          cess reinforcement through implicit rewards. arXiv
                                                              preprint arXiv:2502.01456.
tive, or personally identifiable data. All datasets
used in our experiments are publicly available and          DeepSeek-AI. 2025. Deepseek-r1: Incentivizing rea-
have been widely adopted by the research commu-               soning capability in llms via reinforcement learning.
nity. Our method is designed to enhance reasoning             Preprint, arXiv:2501.12948.
quality by filtering low-quality training data, which
                                                            Yichao Fu, Xuewei Wang, Yuandong Tian, and Jiawei
may also help reduce the risk of models learning              Zhao. 2025. Deep think with confidence. arXiv
from flawed or misleading reasoning paths. We do              preprint arXiv:2508.15260.
not foresee direct negative societal impacts from
this work, though we acknowledge that improve-              Zhibin Gou, Zhihong Shao, Yeyun Gong, Yelong Shen,
ments in LLM reasoning capabilities should be                 Yujiu Yang, Minlie Huang, Nan Duan, and Weizhu
                                                              Chen. 2023. Tora: A tool-integrated reasoning agent
accompanied by responsible deployment practices.              for mathematical problem solving. arXiv preprint
                                                              arXiv:2309.17452.

References                                                  Xiaochuang Han. 2023. In-context alignment: Chat
                                                              with vanilla language models before fine-tuning.
Alon Albalak, Yanai Elazar, Sang Michael Xie, Shayne
                                                              arXiv preprint arXiv:2308.04275.
  Longpre, Nathan Lambert, Xinyi Wang, Niklas
  Muennighoff, Bairu Hou, Liangming Pan, Hae-
  won Jeong, and 1 others. 2024. A survey on                HMMT. 2023. HMMT 2023. Accessed: 2025.
  data selection for language models. arXiv preprint
  arXiv:2402.16827.                                         HMMT. 2024. HMMT 2024. Accessed: 2025.

Art of Problem Solving. 2024a. 2024 AIME I.                 HMMT. 2025. HMMT 2025. Accessed: 2025.

Art of Problem Solving. 2024b. 2024 AIME II. Ac-            Edward J Hu, Yelong Shen, Phillip Wallis, Zeyuan
  cessed: 2025.                                               Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang,
                                                              Weizhu Chen, and 1 others. 2022. Lora: Low-rank
Art of Problem Solving. 2025a. 2025 AIME I. Ac-               adaptation of large language models. ICLR, 1(2):3.
  cessed: 2025.
Art of Problem Solving. 2025b. 2025 AIME II. Ac-            Hugging Face. 2025. Open r1: A fully open reproduc-
  cessed: 2025.                                               tion of deepseek-r1.

Simon A Aytes, Jinheon Baek, and Sung Ju Hwang.             Hamish Ivison, Noah A Smith, Hannaneh Hajishirzi,
  2025. Sketch-of-thought: Efficient llm reasoning            and Pradeep Dasigi. 2022. Data-efficient finetuning
  with adaptive cognitive-inspired sketching. arXiv           using cross-task nearest neighbors. arXiv preprint
  preprint arXiv:2503.05179.                                  arXiv:2212.00196.


                                                        9

## Page 10

Aaron Jaech, Adam Kalai, Adam Lerer, Adam Richard-                Du, and Igor Gitman. 2025. Aimo-2 winning solu-
  son, Ahmed El-Kishky, Aiden Low, Alec Helyar,                   tion: Building state-of-the-art mathematical reason-
  Aleksander Madry, Alex Beutel, Alex Carney, and 1               ing models with openmathreasoning dataset. arXiv
  others. 2024. Openai o1 system card. arXiv preprint             preprint arXiv:2504.16891.
  arXiv:2412.16720.
                                                                Xuefei Ning, Zinan Lin, Zixuan Zhou, Zifu Wang,
Naman Jain, King Han, Alex Gu, Wen-Ding Li, Fanjia                Huazhong Yang, and Yu Wang. 2023. Skeleton-of-
  Yan, Tianjun Zhang, Sida Wang, Armando Solar-                   thought: Large language models can do parallel de-
  Lezama, Koushik Sen, and Ion Stoica. 2025. Live-                coding. Proceedings ENLSP-III.
  codebench: Holistic and contamination free evalua-
  tion of large language models for code. In The Thir-          Long Ouyang, Jeffrey Wu, Xu Jiang, Diogo Almeida,
  teenth International Conference on Learning Repre-              Carroll Wainwright, Pamela Mishkin, Chong Zhang,
  sentations.                                                     Sandhini Agarwal, Katarina Slama, Alex Ray, and 1
                                                                  others. 2022. Training language models to follow in-
Krishnateja Killamsetty, Sivasubramanian Durga,                   structions with human feedback. Advances in neural
  Ganesh Ramakrishnan, Abir De, and Rishabh Iyer.                 information processing systems, 35:27730–27744.
  2021. Grad-match: Gradient matching based data
  subset selection for efficient deep model training.
                                                                Guilherme Penedo, Hynek Kydlícek, Loubna Ben Allal,
  In International Conference on Machine Learning,
                                                                  Anton Lozhkov, Margaret Mitchell, Colin A. Raffel,
  pages 5464–5474. PMLR.
                                                                  Leandro von Werra, and Thomas Wolf. 2024. The
Jeffrey Li, Alex Fang, Georgios Smyrnis, Maor Ivgi,               fineweb datasets: Decanting the web for the finest
   Matt Jordan, Samir Yitzhak Gadre, Hritik Bansal,               text data at scale. In Advances in Neural Information
   Etash Guha, Sedrick Scott Keh, Kushal Arora, and               Processing Systems 38: Annual Conference on Neu-
   1 others. 2024a. Datacomp-lm: In search of the                 ral Information Processing Systems 2024, NeurIPS
   next generation of training sets for language models.          2024, Vancouver, BC, Canada, December 10 - 15,
   Advances in Neural Information Processing Systems,             2024.
   37:14200–14282.
                                                                Jack W Rae, Sebastian Borgeaud, Trevor Cai, Katie
Ming Li, Yong Zhang, Zhitao Li, Jiuhai Chen, Lichang               Millican, Jordan Hoffmann, Francis Song, John
  Chen, Ning Cheng, Jianzong Wang, Tianyi Zhou, and               Aslanides, Sarah Henderson, Roman Ring, Susan-
  Jing Xiao. 2024b. From quantity to quality: Boost-               nah Young, and 1 others. 2021. Scaling language
  ing llm performance with self-guided data selection              models: Methods, analysis & insights from training
  for instruction tuning. In Proceedings of the 2024               gopher. arXiv preprint arXiv:2112.11446.
  Conference of the North American Chapter of the
  Association for Computational Linguistics: Human              David Rein, Betty Li Hou, Asa Cooper Stickland, Jack-
  Language Technologies (Volume 1: Long Papers),                  son Petty, Richard Yuanzhe Pang, Julien Dirani, Ju-
  pages 7595–7628.                                                lian Michael, and Samuel R Bowman. 2024. Gpqa:
                                                                  A graduate-level google-proof q&a benchmark. In
Hunter Lightman, Vineet Kosaraju, Yuri Burda, Harri-              First Conference on Language Modeling.
  son Edwards, Bowen Baker, Teddy Lee, Jan Leike,
  John Schulman, Ilya Sutskever, and Karl Cobbe.                Matthew Renze and Erhan Guven. 2024. Self-reflection
  2023. Let’s verify step by step. In The Twelfth Inter-          in llm agents: Effects on problem-solving perfor-
  national Conference on Learning Representations.                mance. arXiv preprint arXiv:2405.06682.
Michael Luo, Sijun Tan, Justin Wong, Xiaoxiang Shi,             Stephen Robertson, Hugo Zaragoza, and 1 others. 2009.
 William Y. Tang, Manan Roongta, Colin Cai, Jeffrey                The probabilistic relevance framework: Bm25 and
  Luo, Li Erran Li, Raluca Ada Popa, and Ion Stoica.               beyond. Foundations and Trends® in Information
  2025a. Deepscaler: Surpassing o1-preview with a                  Retrieval, 3(4):333–389.
 1.5b model by scaling rl.

Ruilin Luo, Zhuofan Zheng, Yifan Wang, Yiyao Yu,                Anusha Sabbineni, Nikhil Anand, and Maria Minakova.
  Xinzhe Ni, Zicheng Lin, Jin Zeng, and Yujiu Yang.               2023. Comprehensive benchmarking of entropy
  2025b. Ursa: Understanding and verifying chain-of-              and margin based scoring metrics for data selection.
  thought reasoning in multimodal mathematics. arXiv              arXiv preprint arXiv:2311.16302.
  preprint arXiv:2501.04686.
                                                                John Schulman, Filip Wolski, Prafulla Dhariwal,
Max Marion, Ahmet Üstün, Luiza Pozzobon, Alex                     Alec Radford, and Oleg Klimov. 2017. Proxi-
 Wang, Marzieh Fadaee, and Sara Hooker. 2023.                     mal policy optimization algorithms. arXiv preprint
 When less is more: Investigating data pruning                    arXiv:1707.06347.
 for pretraining llms at scale.  arXiv preprint
 arXiv:2309.04564.                                              Bilgehan Sel, Ahmad Al-Tawaha, Vanshaj Khattar,
                                                                  Ruoxi Jia, and Ming Jin. 2023. Algorithm of
Ivan Moshkov, Darragh Hanley, Ivan Sorokin, Shubham               thoughts: Enhancing exploration of ideas in large
   Toshniwal, Christof Henkel, Benedikt Schifferer, Wei           language models. arXiv preprint arXiv:2308.10379.


                                                           10

## Page 11

Pier Giuseppe Sessa, Robert Dadashi, Léonard                      Sang Michael Xie, Shibani Santurkar, Tengyu Ma, and
   Hussenot, Johan Ferret, Nino Vieillard, Alexandre                Percy S Liang. 2023. Data selection for language
   Ramé, Bobak Shariari, Sarah Perrin, Abe Friesen,                 models via importance resampling. Advances in
   Geoffrey Cideron, and 1 others. 2024. Bond: Align-               Neural Information Processing Systems, 36:34201–
   ing llms with best-of-n distillation. arXiv preprint             34227.
   arXiv:2407.14622.
                                                                  Silei Xu, Wenhao Xie, Lingxiao Zhao, and Pengcheng
Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu,                      He. 2025. Chain of draft: Thinking faster by writing
  Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan                     less. arXiv preprint arXiv:2502.18600.
  Zhang, YK Li, Yang Wu, and 1 others. 2024.
  Deepseekmath: Pushing the limits of mathematical
  reasoning in open language models. arXiv preprint               An Yang, Anfeng Li, Baosong Yang, Beichen Zhang,
  arXiv:2402.03300.                                                 Binyuan Hui, Bo Zheng, Bowen Yu, Chang
                                                                    Gao, Chengen Huang, Chenxu Lv, and 1 others.
Guangming Sheng, Chi Zhang, Zilingfeng Ye, Xibin                    2025. Qwen3 technical report. arXiv preprint
  Wu, Wang Zhang, Ru Zhang, Yanghua Peng, Haibin                    arXiv:2505.09388.
  Lin, and Chuan Wu. 2025. Hybridflow: A flexible
  and efficient rlhf framework. In Proceedings of the             Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran,
  Twentieth European Conference on Computer Sys-                    Tom Griffiths, Yuan Cao, and Karthik Narasimhan.
  tems, pages 1279–1297.                                            2023. Tree of thoughts: Deliberate problem solving
                                                                    with large language models. Advances in neural
KaShun SHUM, Yuzhen Huang, Hongjian Zou, dingqi,                    information processing systems, 36:11809–11822.
  YiXuan Liao, Xiaoxin Chen, Qian Liu, and Junxian
  He. 2025. Predictive data selection: The data that              Yiyao Yu, Yuxiang Zhang, Dongdong Zhang, Xiao
  predicts is the data that teaches. In Forty-second                Liang, Hengyuan Zhang, Xingxing Zhang, Ziyi Yang,
  International Conference on Machine Learning.                     Mahmoud Khademi, Hany Awadalla, Junjie Wang,
Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Ku-               and 1 others. 2025. Chain-of-reasoning: Towards uni-
  mar. 2024. Scaling llm test-time compute optimally                fied mathematical reasoning in large language mod-
  can be more effective than scaling model parameters.              els via a multi-paradigm perspective. arXiv preprint
  arXiv preprint arXiv:2408.03314.                                  arXiv:2501.11110.

Haoxiang Sun, Yingqian Min, Zhipeng Chen,                         Z Yuan, H Yuan, C Li, G Dong, K Lu, C Tan, C Zhou,
  Wayne Xin Zhao, Lei Fang, Zheng Liu, Zhongyuan                    and J Zhou. 2023a. Scaling relationship on learning
  Wang, and Ji-Rong Wen. 2025. Challenging the                      mathematical reasoning with large language models
  boundaries of reasoning: An olympiad-level math                   (arxiv: 2308.01825). arxiv.
  benchmark for large language models. arXiv preprint
  arXiv:2503.21380.                                               Zheng Yuan, Hongyi Yuan, Chengpeng Li, Guanting
                                                                    Dong, Chuanqi Tan, and Chang Zhou. 2023b. Scal-
Shubham Toshniwal, Ivan Sorokin, Aleksander Ficek,
                                                                    ing relationship on learning mathematical reasoning
  Ivan Moshkov, and Igor Gitman. 2025. Genselect: A
                                                                    with large language models. CoRR, abs/2308.01825.
  generative approach to best-of-n. In 2nd AI for Math
  Workshop @ ICML 2025.
                                                                  Jintian Zhang, Yuqi Zhu, Mengshu Sun, Yujie Luo,
Shenzhi Wang, Le Yu, Chang Gao, Chujie Zheng, Shix-                  Shuofei Qiao, Lun Du, Da Zheng, Huajun Chen,
  uan Liu, Rui Lu, Kai Dang, Xionghui Chen, Jianxin                  and Ningyu Zhang. 2025. Lightthinker: Think-
  Yang, Zhenru Zhang, and 1 others. 2025. Beyond                     ing step-by-step compression.  arXiv preprint
  the 80/20 rule: High-entropy minority tokens drive                 arXiv:2502.15589.
  effective reinforcement learning for llm reasoning.
  arXiv preprint arXiv:2506.01939.                                Chunting Zhou, Pengfei Liu, Puxin Xu, Srinivasan Iyer,
                                                                    Jiao Sun, Yuning Mao, Xuezhe Ma, Avia Efrat, Ping
Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten                    Yu, Lili Yu, and 1 others. 2023. Lima: Less is more
   Bosma, Fei Xia, Ed Chi, Quoc V Le, Denny Zhou,                   for alignment. Advances in Neural Information Pro-
   and 1 others. 2022. Chain-of-thought prompting elic-             cessing Systems, 36:55006–55021.
   its reasoning in large language models. Advances
   in neural information processing systems, 35:24824–
   24837.                                                         A    Usage of LLMs
Alexander Wettig, Aatmik Gupta, Saumya Malik, and                 During the writing process, we used LLMs to as-
  Danqi Chen. 2024. Qurating: Selecting high-quality
  data for training language models. arXiv preprint
                                                                  sist with language polishing and proofreading. All
  arXiv:2402.09739.                                               LLM-assisted outputs were carefully reviewed and
                                                                  verified by the human authors. The authors take
Mengzhou Xia, Sadhika Malladi, Suchin Gururangan,
 Sanjeev Arora, and Danqi Chen. 2024. Less: Se-
                                                                  full responsibility for the entire content of this pa-
 lecting influential data for targeted instruction tuning.        per, including the accuracy of all claims and the
 arXiv preprint arXiv:2402.04333.                                 final wording of the text.

                                                             11

## Page 12

B    Broader Impact                                            or self-reflection to verify processes or outcomes
                                                               and stabilize search (Chen et al., 2022; Gou et al.,
This paper presents a unified, computation-efficient           2023; Yu et al., 2025; Renze and Guven, 2024).
framework for data selection in LLM reasoning.                 However, these methods often require substantial
Our work has several broader impacts on the com-               token budgets. This motivates efforts to compress
munity:                                                        outputs by extracting key information from reason-
Environmental Sustainability. The massive                      ing trajectories (Zhang et al., 2025; Xu et al., 2025;
computational cost of training LLMs poses signifi-             Aytes et al., 2025). On the training-time side, the fo-
cant environmental challenges. By demonstrating                cus is on efficiently converting exploration-derived
that training on a small, rigorously curated subset            signals into policy updates. Dominant pipelines im-
(e.g., 20%) of data can match or even exceed the               prove reasoning by verification-based selection or
performance of full-dataset training, our method di-           preference optimization (Hu et al., 2022; Rein et al.,
rectly contributes to reducing the energy consump-             2024; Yang et al., 2025; Yuan et al., 2023b). In
tion and carbon footprint associated with model                addition, some work explicitly targets process qual-
post-training. Furthermore, unlike methods rely-               ity by supervising intermediate steps with process-
ing on training expensive Reward Models, our pro-              level signals (Lightman et al., 2023; Cui et al.,
posed HES metric is training-free and computation-             2025; Luo et al., 2025b). Therefore, efficient rea-
ally lightweight, further minimizing the resource              soning either allocates more computation to critical
overhead of the data curation pipeline itself.                 branches at test time or concentrates training bud-
                                                               gets on samples or spans with higher pedagogical
Democratization of Research. A key finding of                  value at training time. Both require a stable sig-
our work is the effective small-to-large transferabil-         nal that reliably identifies critical fork tokens. Our
ity, where small models (e.g., 0.6B) can serve as              work is mainly focused on training-time efficiency,
accurate proxies to select data for large foundation           and we leave the exploration of test-time efficiency
models. This capability significantly lowers the bar-          to future work.
rier to entry for academic laboratories and smaller
organizations with limited computing resources,                Data Selection. Data selection takes the full
empowering a broader community to contribute to                training data as input and chooses a subset to
high-quality dataset construction and model devel-             train (Albalak et al., 2024). Large-scale, high-
opment without requiring massive GPU clusters.                 quality datasets play a decisive role in training ef-
                                                               fectiveness (Li et al., 2024a; Penedo et al., 2024).
Model Reliability. By effectively identifying and
                                                               Traditional selection methods rely on rules and
removing low-quality data—which often contains
                                                               heuristics, which make it difficult to assess the qual-
hallucinations, inconsistent logic, or noise—our
                                                               ity and complexity of reasoning processes (Robert-
method contributes to building more reliable and
                                                               son et al., 2009; Xie et al., 2023). Therefore, many
robust reasoning systems. Reducing a model’s ex-
                                                               works adopt global proxies such as perplexity, av-
posure to flawed reasoning paths during training
                                                               erage token entropy, sample length, or heuristic
helps mitigate the risk of low-quality reasoning,
                                                               difficulty (Wettig et al., 2024; Marion et al., 2023;
where models generate plausible-sounding but fac-
                                                               Ivison et al., 2022). Yet these metrics inevitably
tually or logically incorrect outputs.
                                                               mix routine low-entropy spans with the sparse high-
C    Detailed Related Work                                     entropy tokens that signal critical decision points,
                                                               which dilutes the signal and makes it hard to distin-
Efficient Reasoning. Recent progress on effi-                  guish correct solutions with low process complex-
cient reasoning has advanced along two directions:             ity from those with high process complexity. More
(1) test-time efficiency (Jaech et al., 2024; Snell            fine-grained strategies rely on selection criteria de-
et al., 2024) and (2) training-time efficiency. In the         rived from gradients or influence estimates (Killam-
former, mainstream methods broaden the explored                setty et al., 2021; Han, 2023; Xia et al., 2024). How-
trajectory set by deepening CoT and branching into             ever, their compute and memory costs scale rapidly
multiple paths (Wei et al., 2022; Sessa et al., 2024;          with sequence length and model size, which limits
Yao et al., 2023; Besta et al., 2024; Sel et al., 2023;        their practicality for large-scale training. Conse-
Ning et al., 2023; Fu et al., 2025). Building on this,         quently, current data selection faces two core gaps:
some work incorporates tool use, heuristic control,            (1) the lack of a model-intrinsic signal that directly

                                                          12

## Page 13

captures process-level critical decision points; (2)         STEM subset of the Llama-Nemotron dataset.
the lack of a metric that can be deployed consis-
tently and efficiently across diverse training meth-         DeepScaler (Luo et al., 2025a) is a curated col-
ods without introducing new supervision. Our pro-            lection of approximately 40,000 unique mathemat-
posed HES addresses both gaps.                               ics problem-answer pairs, specifically assembled
                                                             to train advanced problem-solving models. This
D    Training Details                                        comprehensive dataset is compiled from a variety
                                                             of high-quality and challenging sources. It features
SFT Training Details. Our implementation is                  a deep historical archive of problems from presti-
based on the open-r1 (Hugging Face, 2025) frame-             gious competitions, including the American Invi-
work, and we follow the recommended SFT hyper-               tational Mathematics Examination (AIME) from
parameters. We use the AdamW optimizer with a                1984 to 2023 and the American Mathematics Com-
learning rate of 4 × 10−5 . The learning rate follows        petition (AMC) from years prior to 2023. To ensure
a cosine decay schedule with a warm-up ratio of              breadth and diversity, the collection is further sup-
0.1. All experiments are run with a global batch             plemented with content from the Omni-MATH and
size of 64 and are trained for a total of 3 epochs.          Still datasets.
   RFT Training Details. First, we sample 32 can-
didate responses using the model for each query              OpenR1-Math-220k (Hugging Face, 2025) is a
in the dataset. Then, we filter these candidates to          massive dataset designed to advance mathematical
retain only the correct trajectories. This creates           reasoning in LLMs. It comprises 220,000 math
a pool which serves as the foundation for selec-             problems sourced from the NuminaMath 1.5 col-
tion. Training settings, such as the optimizer and           lection. A key feature of this dataset is that each
learning rate schedule, remain consistent with SFT,          problem is accompanied by two to four distinct rea-
with the only difference being the curated training          soning traces, or step-by-step solutions, generated
dataset.                                                     by the DeepSeek R1 model. To ensure reliability,
   RL Training Details. Our implementation is                these traces underwent a rigorous verification pro-
built upon the verl codebase (Sheng et al., 2025)            cess: most were validated using Math Verify, while
and follows the standard GRPO settings. Consis-              12% were assessed by a Llama-3.3-70B-Instruct
tent with the DeepScaleR-1.5B-Preview (Luo et al.,           judge. Critically, every problem in the dataset is
2025a) setup, the maximum generation length is               guaranteed to contain at least one reasoning trace
set to 8192 tokens. We use a temperature of 0.6              that leads to a correct answer. The dataset is orga-
and generate 32 rollouts per query. We train for             nized into two distinct splits: (1) The default split,
3 epochs, a total of 628 steps. It is worth noting           containing 94,000 problems, is the recommended
that we train the baseline to its officially reported        version for training. It has been shown to yield the
accuracy.                                                    best performance improvements after SFT. (2) The
                                                             extended split expands the collection to 131,000
E   Datasets                                                 problems by incorporating additional data sources.
                                                             While this provides a greater volume of reasoning
Mixture-of-Thoughts (Hugging Face, 2025) is                  traces, models fine-tuned on this split have shown
a comprehensive compilation of high-quality chain-           slightly lower performance, which is likely because
of-thought reasoning data, specifically assembled            the questions from the added sources are less diffi-
to enhance model capabilities across diverse logic-          cult than those in the core dataset.
intensive domains, including Math, Code and
STEM domain. This multi-domain dataset is ag-                Open-Math-Reasoning (Moshkov et al., 2025)
gregated from several rigorously selected sources.           is also a large-scale dataset created to train LLMs
It features a strong foundation in mathematical              in advanced mathematical reasoning. At its core,
reasoning, incorporating the challenging OpenR1-             it contains 306,000 unique mathematical problems
Math and Open-Math-Reasoning collections. To                 sourced from the Art of Problem Solving (AoPS)
ensure cross-domain generalization and robustness,           forums. These are complemented by a massive
the collection is significantly broadened with spe-          volume of solutions, including 3.2 million long-
cialized subsets from other fields, including com-           CoT examples and 1.7 million Tool-Integrated Rea-
plex programming tasks from the Codeforces-CoT               soning (TIR) solutions, showcasing diverse and
dataset and scientific reasoning problems from the           detailed problem-solving paths. The dataset also

                                                        13

## Page 14

includes 566,000 “GenSelect” samples, which are               fully consistent with the terms of their respective
designed to teach models how to evaluate and select           licenses.
the most promising solution from multiple candi-
dates. To further expand its utility, an additional           H     Supplementary Results
193,000 problems from the AoPS forums are in-                 To further validate the robustness and generaliz-
cluded without solutions. The creation process in-            ability of the HES metric, we conducted additional
volved state-of-the-art models, with Qwen2.5-32B-             experiments across different datasets, model sizes,
Instruct used for preprocessing problems and both             and architectures. This section presents detailed
DeepSeek-R1 and QwQ-32B for generating the                    results that complement the main findings.
high-quality solutions. Notably, this dataset was a
foundational component of the winning submission              H.1    Consistency Across Datasets and Model
to the AIMO-2 Kaggle competition, highlighting                       Scales
its power and effectiveness in building top-tier AI           We replicated the SFT experiments on the OpenR1-
reasoning systems.                                            Math-220k dataset using the Qwen3-8B-Base
   To maintain a balanced distribution and manage-            model (Table 8) and on the Open-Math-Reasoning
able computational cost across all domains, we                dataset using the smaller Qwen3-4B-Base model
constructed the Full-Dataset by randomly sam-                 (Table 9).
pling approximately 100,000 examples from the                    The results consistently demonstrate the efficacy
source collections of each domain (Math, Code,                of HES-based data selection:
and STEM). This standardized subset serves as the
baseline for all comparative experiments.                         • Superiority of Highest-HES: In both set-
                                                                    tings, training on the top 20% of data ranked
F   Computational Resources                                         by HES (Highest-HES) achieves performance
                                                                    comparable to or better than random selection,
All experiments were conducted on a single node
                                                                    often approaching the full-dataset baseline.
equipped with 8× NVIDIA A100 80GB GPUs,
224 CPU cores, and 2048 GB of system memory.                      • Effective Noise Filtering: Training on the
The total computational cost of all experiments                     top 80% of data (i.e., pruning the bottom 20%
reported in this paper amounts to approximately                     with the lowest HES) consistently yields the
500 GPU hours.                                                      best overall performance. For instance, on
                                                                    OpenR1-Math-220k, the Highest-HES (80)
G    Licenses
                                                                    strategy achieves an average accuracy of
Datasets: OpenR1-Math-220k (Hugging Face,                           31.13%, surpassing the full-dataset perfor-
2025) is released under the Apache 2.0 License.                     mance of 29.38%. Similarly, on Open-Math-
Open-Math-Reasoning (Hugging Face, 2025) is                         Reasoning with the 4B model, the top 80%
released under the CC-BY-4.0 License. Deep-                         subset achieves an average of 29.14%, outper-
ScaleR (Luo et al., 2025a) is released under the                    forming the full dataset’s 26.63%.
MIT License. Mixture-of-Thoughts (Hugging Face,
2025) is released under the Apache 2.0 License.                   • Detrimental Effect of Low-HES Data: Con-
                                                                    sistent with our main findings, training on the
Models: Qwen3-8B-Base (Yang et al., 2025),                          bottom 20% of data ranked by HES (Lowest-
Qwen3-4B-Base (Yang et al., 2025), and Qwen3-                       HES) leads to a catastrophic drop in perfor-
0.6B (Yang et al., 2025) are released under the                     mance, significantly underperforming even
Apache 2.0 License. DeepSeek-R1-Distill-Qwen-                       the random baseline. This confirms that HES
7B (DeepSeek-AI, 2025) and DeepSeek-R1-Distill-                     effectively identifies low-quality data that can
Qwen-1.5B (DeepSeek-AI, 2025) are released un-                      be harmful to model training.
der the MIT License. DeepSeek-R1-Distill-Llama-
8B (DeepSeek-AI, 2025) is released under the MIT              H.2    Robustness Across Model Architectures
License and additionally governed by the Llama                To ensure that the effectiveness of HES is not
3.1 Community License Agreement.                              limited to the Qwen model family, we conducted
   All datasets and models are used in this work              RFT experiments using the DeepSeek-R1-Distilled-
for their originally intended purposes, i.e., training        Llama-8B model (Table 11). We compared random
and evaluating LLMs on reasoning tasks, which is              selection, HES-based selection, and inverse HES

                                                         14

## Page 15

Table 8: Performance comparison of SFT using Qwen3-8B-Base on OpenR1-Math-220k.

       Method          Ratio AIME24 AIME25 HMMT23 HMMT24 HMMT25 Oly(E) Oly(H) AVG
       Fullset       100       48.96    32.50     31.67            25.83      22.50   38.38   5.81   29.38
       Random        20        30.00    30.21     24.17            19.79      17.50   25.00   5.56   21.75
       Highest-AvgE 20         39.38    26.67     22.29            19.38      18.75   26.38   4.38   22.46
       Highest-AvgHE 20        39.58    29.58     23.54            18.75      20.00   29.13   3.63   23.46
       Lowest-HES 20           15.42    12.29      6.04             8.13       6.04    5.63   2.13    7.95
       Highest-HES 20          48.54    32.92     30.63            23.33      22.29   37.94   6.56   28.89
       Highest-HES 80          48.96    35.63     36.04            26.67      22.71   41.88   6.00   31.13

          Table 9: Performance comparison of SFT using Qwen3-4B-Base on Open-Math-Reasoning.

       Method          Ratio AIME24 AIME25 HMMT23 HMMT24 HMMT25 Oly(E) Oly(H) AVG
       Fullset       100       39.17    31.04     29.58            24.17      20.83   37.00   4.63   26.63
       Random        20        30.83    26.04     20.42            16.67      17.08   20.06   3.25   19.19
       Highest-AvgE 20         34.58    28.13     21.46            14.79      17.92   23.63   3.06   20.51
       Highest-AvgHE 20        33.75    25.42     21.67            17.29      15.83   23.56   2.19   19.96
       Lowest-HES 20           16.04    16.46      9.17             7.08       6.46    7.00   2.13    9.19
       Highest-HES 20          38.13    31.88     22.71            20.42      18.54   28.00   4.88   23.51
       Highest-HES 80          46.25    33.96     31.88            25.83      21.46   39.44   5.13   29.14


selection across both per-query and global pool              Medium, and Short groups and compare the per-
settings with k = 4.                                         formance of the top 20% (Highest-HES) versus
   The results on the Llama-based model align with           the bottom 20% (Lowest-HES) within each length
our previous findings:                                       interval, as shown in Table 12. Highest-HES
                                                             consistently outperforms Lowest-HES across all
   • HES Outperforms Random Selection: In                    length groups, confirming that the metric func-
     both per-query and global pool settings, select-        tions independently of sample length. The dis-
     ing the highest HES responses consistently              crimination power is most pronounced in the Short
     yields better average performance than ran-             group, where Highest-HES (15.57%) nearly triples
     dom selection. For example, in the per-query            the accuracy of Lowest-HES (5.50%), indicating
     setting, Highest-HES achieves an average of             that identifying critical steps remains crucial even
     13.23%, compared to 12.42% for random se-               for shorter reasoning chains. In the Long group,
     lection.                                                Highest-HES maintains a distinct advantage de-
                                                             spite the inherent complexity of longer samples,
   • Criticality of Global Pool Selection: The dis-          proving that HES effectively captures thought den-
     criminative power of HES is particularly evi-           sity rather than simply favoring longer sequences.
     dent in the global pool setting. While random              These supplementary results reinforce the con-
     selection achieves 11.85%, Highest-HES im-              clusion that HES is a robust, model-agnostic met-
     proves this to 13.54%. Conversely, selecting            ric for data selection in LLM reasoning, capable
     the lowest HES responses results in a severe            of improving performance across various datasets,
     performance degradation to 4.24%, highlight-            model scales, and architectures.
     ing the metric’s ability to distinguish high-
     quality reasoning paths from poor ones across           I     Analysis
     different model architectures.
                                                             I.1    Discriminative Ability of HES
H.3   Decoupling Quality from Length                         To validate the effectiveness of HES as a qual-
To ensure that HES captures true reasoning den-              ity metric, we analyze its ability to discriminate
sity rather than merely acting as a proxy for length,        between high- and low-quality samples against
we analyze its performance independent of token              several alternative entropy-based metrics. This
count. We stratify the Math subset into Long,                analysis is conducted across multiple benchmarks,

                                                        15

## Page 16

Table 10: Performance comparison of SFT using DeepSeek-R1-Distilled-Qwen-7B on OpenR1-Math-220k. Bold
indicates the best performance per benchmark.

       Method         Ratio AIME24 AIME25 HMMT23 HMMT24 HMMT25 Oly(E) Oly(H) AVG
       Full-Dataset 100        46.25      33.13      31.67        26.25       22.29      38.50   5.50   29.08
       Random       20         42.08      37.08      29.79        26.67       23.13      38.13   5.13   28.86
       Lowest-HES 20           29.38      27.29      17.50        18.33       14.58      19.25   3.06   18.48
       Highest-HES 20          51.67      40.83      33.96        30.21       24.58      45.75   6.88   33.41
       Highest-HES 80          50.42      35.21      35.21        26.25       24.17      42.25   5.44   31.28

         Table 11: Performance comparison of RFT strategies using DeepSeek-R1-Distilled-Llama-8B.

           Method         AIME24 AIME25 HMMT23 HMMT24 HMMT25 Oly(E) Oly(H) AVG
                                            Per-Query Selection (k = 4)
           Random           17.08      22.50     10.63      12.71        9.17         12.38   2.44 12.42
           Lowest-HES       14.58      18.13     12.08      10.21        9.38         12.06   2.06 11.21
           Highest-HES      18.54      19.38     14.79      10.83       11.88         14.31   2.88 13.23
                                           Global Pool Selection (k = 4)
           Random           14.17      19.58    11.04       11.46       10.56         12.81   3.35 11.85
           Lowest-HES       1.46       10.00     5.21        5.21        2.92          3.56   1.31 4.24
           Highest-HES      17.92      20.63    14.38       11.25       12.29         15.19   3.13 13.54




                                                                        (a) Wordcloud of OpenR1-Math-220k.




  (a) Token entropy distribution of OpenR1-Math-220k.




                                                                       (b) Wordcloud of Open-Math-Reasoning.

                                                                   Figure 5: Wordcloud of high-entropy tokens.


                                                               including AIME24, HMMT23, HMMT24, and
                                                               HMMT25. As illustrated by the score distributions
                                                               in Figure 7 to Figure 10, the HES demonstrates a
 (b) Token entropy distribution of Open-Math-Reasoning.
                                                               significantly clearer separation between correct and
    Figure 4: Wordcloud of high-entropy tokens.                incorrect reasoning paths compared to other met-
                                                               rics. Specifically, the distributions of HES scores
                                                               for correct and incorrect samples show minimal
                                                               overlap. The mean HES for incorrect paths is sub-

                                                          16

## Page 17

Length Group Selection         AIME24 AIME25 HMMT23 HMMT24 HMMT25 Oly(E) Oly(H) AVG
                Lowest-HES       35.00     30.21       31.88            22.92      20.83     28.88    4.63   24.91
Long
                Highest-HES      40.42     31.88       26.67            22.71      18.75     31.38    4.50   25.19
                Lowest-HES       26.67     23.96       17.08            13.54      16.04     16.25    2.88   16.63
Medium
                Highest-HES      40.63     29.17       25.63            23.75      19.17     28.44    3.38   24.31
                Lowest-HES       11.88     10.00        1.67             6.46       1.67      5.63    1.19    5.50
Short
                Highest-HES      28.13     20.42       17.08            12.08      12.50     16.75    2.00   15.57

Table 12: Performance comparison of HES under different length groups. The Math subset is stratified into Long,
Medium, and Short groups based on token length. Within each group, we compare the top 20% (Highest-HES)
versus the bottom 20% (Lowest-HES) selections trained on Qwen3-8B. Bold indicates the better performance
within each length group.


stantially higher than for correct paths, indicating        a small, identifiable subset of tokens represents the
that flawed reasoning corresponds to a higher cu-           most complex decision points, motivating our focus
mulative sum of uncertainty at pivotal moments.             on the HES metric.
In contrast, global metrics like the AveE and even
the more targeted AvgHET show less separation be-           I.3     Token Distribution Example
tween their means for correct and incorrect samples.        The entropy distribution of a sample is shown as
This analysis confirms that the cumulative signal           follows. We can see that high entropy words are
captured by HES is a more robust and reliable in-           small in number of forking points, while low en-
dicator of reasoning quality than metrics based on          tropy words are large in number.
either global averages or the average intensity of
pivotal moments alone. The clear separation vali-           J      Computational Efficiency and Cost
dates its use as a foundational metric for our data                Analysis
selection framework.
                                                            A primary concern in data selection is whether the
   Additionally, Figure 6 provides specific entropy
                                                            cost of computing the metric outweighs the benefits
value references.
                                                            of reduced training data. In this section, we analyze
I.2    High-entropy Token Distribution                      the computational overhead of HES in both online
                                                            generation (RFT/RL) and offline screening (SFT)
To better understand the characteristics of our             scenarios, demonstrating that HES is a highly cost-
training data, we conduct a detailed analysis of            effective metric.
the token-level entropy distributions for both the
OpenR1-Math-220k and Open-Math-Reasoning                    J.1     Online Settings (RFT and RL): Zero
datasets. The analysis, illustrated in Figure 4a and                Extra Inference Overhead
4, reveals that the entropy distribution is heavily
                                                            In RFT and RL, the model generates reasoning
right-skewed. The vast majority of tokens exhibit
                                                            trajectories (rollouts) in real-time. In these scenar-
very low entropy, corresponding to routine or pre-
                                                            ios, calculating HES incurs zero extra inference
dictable steps, while a small minority of tokens
                                                            overhead in terms of model forward passes.
accounts for the high-entropy tail of the distribu-
tion. Our calculations show that the entropy value                • Piggybacking on Generation: During the
corresponding to the top 0.5% of high-entropy to-                   auto-regressive generation process, the model
kens is approximately 1.55 for OpenR1-Math-220k                     must perform a forward pass at every time
and 1.60 for Open-Math-Reasoning. This data-                        step t to compute the probability distribution
driven finding provides an empirical basis for our                  over the vocabulary, P (xt |x<t ), in order to
threshold choice of 1.6 in the HESabsolute exper-                   sample the next token.
iments. Furthermore, a qualitative analysis using
word clouds shown in Figure 5 confirms that these                 • Synchronous Calculation: The entropy cal-
high-entropy tokens are not random noise; they typ-                 culation is performed synchronously using
ically correspond to semantically significant fork-                 these intermediate logits. We simply calcu-
ing points that guide the reasoning process. Taken                  late the entropy of the sampled token’s dis-
together, these findings validate our core premise:                 tribution and accumulate it in memory. This

                                                       17

## Page 18

operation involves only negligible vector oper-           In summary, the inference cost of calculating
      ations (complexity O(V ), where V is vocabu-           HES (especially when using small proxy models) is
      lary size), which is orders of magnitude faster        negligible compared to gradient updates on 80% of
      than the matrix multiplications required for           low-value data, which makes HES a highly efficient
      the model’s forward pass.                              strategy.

   • No Additional Forward Pass: Unlike meth-
     ods that require a separate reward model or
     a second pass over the completed sequence,
     HES reuses the computation already per-
     formed for generation. Thus, it does not in-
     crease the inference latency or compute bud-
     get during rollout.

J.2 Offline Settings (SFT): Efficient Screening
    via Proxy Models
For SFT, data selection is typically performed of-
fline on static datasets. While calculating HES
requires a forward pass to obtain logits, we demon-
strate that this cost can be minimized by using
smaller proxy models.
Small Model Transferability: We investigated
whether HES scores derived from smaller models
correlate with data quality for larger models. As
shown in Table 3, we used a Qwen3-0.6B model to
screen data for training a Qwen3-8B model.

   • Performance Consistency: The 8B model
     trained on data selected by the 0.6B proxy
     achieved an average accuracy of 30.20%, com-
     parable to the performance when using the 8B
     model for selection (31.34%).

   • Cost Reduction: The inference cost of a 0.6B
     model is approximately 1/13th that of an 8B
     model. By using a small proxy model, we can
     screen massive datasets at a fraction of the
     cost.

J.3   Overall Return on Investment (ROI)
The computational cost of HES selection should be
weighed against the savings in training compute.

   • Training vs. Inference: The computational
     cost of training (backward pass + optimizer)
     is significantly higher than inference (forward
     pass only).

   • Data Pruning: Our experiments show that
     training on the top 20% of HES-selected data
     matches or exceeds full-dataset performance.
     This represents an 80% reduction in total
     training FLOPs.

                                                        18

## Page 19

<think>\nOkay, let me try to figure out how to evaluate this expression: 0 - 1 - 2 + 3 - 4 + 5 + 6 + 7 - 8
+ ... + 2000. The problem says that the terms with minus signs are exactly the powers of two. Hmm,
so first, I need to make sure I understand the pattern here. Let me list out the terms step by step to
see if I can spot the pattern.\n\nStarting from 0:\n\nTerm 0: 0 (but the first term is 0, then subtract 1,
subtract 2, add 3, subtract 4, etc.)\n\nWait, let's write it out more clearly. The expression is:\n\n0 - 1 - 2
+ 3 - 4 + 5 + 6 + 7 - 8 + ... + 2000\n\nSo, starting from 0, then subtract 1, subtract 2, add 3, subtract 4,
add 5, add 6, add 7, subtract 8, and so on. The minus signs are on powers of two. Let's
check:\n\nPowers of two are 1, 2, 4, 8, 16, 32, ..., up to 1024 since 2^10 = 1024, and next would be
2048 which is beyond 2000. So all the powers of two from 1 up to 1024 are subtracted, and all other
numbers are added. Let me verify this with the given expression.\n\nStarting from term 0:\n\n0 (term
0) is separate. Then:\n\n-1 (term 1), which is 2^0 =1\n\n-2 (term 2), which is 2^1 =2\n\n+3 (term
3)\n\n-4 (term 4), which is 2^2=4\n\n+5 (term5), +6 (term6), +7 (term7)\n\n-8 (term8), which is
2^3=8\n\nThen from 9 to 15: all added?\n\nWait, next power of two is 16, so terms 9 to 15 would be
added, then term16 is subtracted. So the pattern is that whenever the term number is a power of two,
it's subtracted; otherwise, it's added. But wait, the problem says "the terms with minus signs are
exactly the powers of two." So that's correct. So each term in the series is being added except for the
terms that are powers of two, which are subtracted.\n\nBut note that the first term is 0. So the
expression is:\n\n0 (term0) -1 (term1) -2 (term2) +3 (term3) -4 (term4) +5 (term5) +6 (term6) +7
(term7) -8 (term8) +... +2000.\n\nSo the series starts at 0, then for each term from 1 to 2000, if the
term is a power of two, it's subtracted; otherwise, it's added.\n\nWait, but does the problem say "the
terms with minus signs are exactly the powers of two"? So, all the subtracted terms are powers of two,
and all powers of two are subtracted. So, starting from 1 to 2000, every number that is a power of two
is subtracted, and all others are added. The initial 0 is just there. So, the entire expression can be
written as:\n\n0 + (sum from n=1 to 2000 of (-1)^{n is power of two} * n )\n\nBut how do we compute
that? Let's think.\n\nSo, the total sum would be 0 plus the sum from n=1 to 2000 of n, except that
whenever n is a power of two, we subtract 2n instead of adding n. Wait, no. Wait, if a term is
subtracted instead of added, the difference is that instead of +n, we have -n. So the total sum would
be (sum from n=1 to 2000 of n) - 2*(sum of all powers of two from 1 to 2000).\n\nBecause for each
power of two term, we subtract it instead of adding it, so we have to subtract twice that term. Because
normally it's +n, but now it's -n, so the difference is -2n. Therefore, total sum is sum_{n=1}^{2000} n -
2*sum_{k=0}^{m} 2^k, where 2^m <=2000.\n\nWait, let's verify that. Let's say S = sum_{n=1}^{2000} n,
which is (2000)(2001)/2. Then, the terms which are powers of two are subtracted instead of added. So
each power of two term is contributing -n instead of +n, so the difference is -2n. Therefore, the total
sum would be S - 2*sum_{powers of two <=2000} n. That seems correct.\n\nSo first, compute S = sum
from 1 to 2000: S = (2000)(2001)/2.\n\nThen, compute T = sum of all powers of two up to
2000.\n\nWhat's the sum of powers of two from 1 to 2000?\n\nPowers of two are 1, 2, 4, 8, ..., 1024.
Since 2^10 = 1024, 2^11 = 2048 which is over 2000. So the exponents go from 0 to 10, so the sum is
2^(10+1) -1 = 2048 -1 = 2047. Wait, but wait, the sum of 2^0 + 2^1 + ... +2^m = 2^(m+1) -1. So here,
the powers of two up to 1024 (which is 2^10) would be 2^0 + 2^1 + ... +2^10 = 2^11 -1 = 2048 -1 =
2047. Therefore, T = 2047.\n\nTherefore, the total sum would be S - 2*T = (2000*2001/2) -
2*2047.\n\nCompute that:\n\nFirst, compute S = 2000*2001/2. Let's calculate that:\n\n2000*2001 =
2000*(2000 +1) = 2000^2 + 2000 = 4,000,000 + 2,000 = 4,002,000\n\nThen, divide by 2: 4,002,000 /2
= 2,001,000.\n\nThen, 2*T = 2*2047 = 4094.\n\nTherefore, total sum is 2,001,000 - 4,094 = let's
compute that.\n\n2,001,000 - 4,000 = 1,997,000\n\nThen subtract 94: 1,997,000 - 94 =
1,996,906.\n\nWait, wait. Wait 2,001,000 - 4,094:\n\n2,001,000 - 4,000 = 1,997,000\n\nThen subtract

## Page 20

94 more: 1,997,000 -94 = 1,996,906\n\nYes. So the total sum is 1,996,906.\n\nWait, but hold on. The
first term in the given expression is 0. So in the problem, the expression starts at 0. So when we
calculated sum from n=1 to 2000, we included all terms starting from 1. So the initial 0 is separate.
Wait, but the problem is written as:\n\n0 -1 -2 +3 -4 +5 +6 +7 -8 + ... +2000\n\nSo starting from 0, then
all terms from 1 to 2000 are included with the signs. Therefore, in our calculation above, S is sum from
1 to 2000, and then we subtract 2*T. Then, since the expression is 0 + [sum from 1 to 2000 with
signs], so the total is indeed 0 + (S - 2*T). Therefore, our calculation is correct.\n\nBut let me verify this
with a small example. Let's take a small N, say up to 8.\n\nTest case: Compute 0 -1 -2 +3 -4 +5 +6 +7
-8.\n\nAccording to our formula:\n\nsum from 1 to 8: 8*9/2 = 36\n\nsum of powers of two up to 8: 1 +2
+4 +8=15\n\nTotal sum: 0 + (36 - 2*15) = 0 + (36 -30) =6\n\nBut let's compute manually:\n\n0 -1 -2 +3
-4 +5 +6 +7 -8\n\nCompute step by step:\n\n0 -1 = -1\n\n-1 -2 = -3\n\n-3 +3 = 0\n\n0 -4 = -4\n\n-4 +5 =
1\n\n1 +6 =7\n\n7 +7=14\n\n14 -8=6\n\nWhich matches the formula's result. Therefore, the formula
seems correct.\n\nAnother test case: up to 16. Let's compute using formula and
manually.\n\nFormula:\n\nsum from 1 to16:16*17/2=136\n\nsum of powers of two up to
16:1+2+4+8+16=31\n\nTotal sum:136 -2*31=136-62=74\n\nManually:\n\n0 -1 -2 +3 -4 +5 +6 +7 -8 +9
+10 +11 +12 +13 +14 +15 -16\n\nLet's compute step by step:\n\n0 -1 = -1\n\n-1 -2 = -3\n\n-3 +3
=0\n\n0 -4 = -4\n\n-4 +5=1\n\n1 +6=7\n\n7 +7=14\n\n14 -8=6\n\n6 +9=15\n\n15 +10=25\n\n25
+11=36\n\n36 +12=48\n\n48 +13=61\n\n61 +14=75\n\n75 +15=90\n\n90 -16=74\n\nWhich matches
the formula. Therefore, the formula works.\n\nTherefore, for the original problem, the answer should
be 1,996,906.\n\nBut let me check again the sum of powers of two up to 2000. The powers of two are
1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024. Let's check:\n\n2^0
=1\n\n2^1=2\n\n2^2=4\n\n2^3=8\n\n2^4=16\n\n2^5=32\n\n2^6=64\n\n2^7=128\n\n2^8=256\n\n2^9=51
2\n\n2^10=1024\n\n2^11=2048 >2000, so stop here.\n\nSo sum is
1+2+4+8+16+32+64+128+256+512+1024. Let's compute
that:\n\n1+2=3\n\n3+4=7\n\n7+8=15\n\n15+16=31\n\n31+32=63\n\n63+64=127\n\n127+128=255\n\n2
55+256=511\n\n511+512=1023\n\n1023+1024=2047\n\nYes, so sum of powers of two up to 2000 is
2047. Therefore, the calculation is correct.\n\nSo total sum is 2,001,000
-4,094=1,996,906.\n\nTherefore, the answer is \boxed{1996906}.\n\n**Final
Answer**\n\boxed{1996906}\n</think>\n\nTo evaluate the expression \(0 - 1 - 2 + 3 - 4 + 5 + 6 + 7 - 8
+ \ldots + 2000\), where the terms with minus signs are exactly the powers of two, we can follow these
steps:\n\n1. **Identify the sum of all terms from 1 to 2000**:\n \[\n S = \sum_{n=1}^{2000} n =
\frac{2000 \times 2001}{2} = 2001000\n \]\n\n2. **Identify the sum of all powers of two up to 2000**:\n
The powers of two up to 2000 are \(1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024\). The sum of these
powers of two is:\n \[\n T = 1 + 2 + 4 + 8 + 16 + 32 + 64 + 128 + 256 + 512 + 1024 = 2047\n \]\n\n3.
**Adjust the total sum by subtracting twice the sum of the powers of two**:\n Since each power of two
is subtracted instead of added, the total adjustment is \(2 \times T\). Therefore, the total sum is:\n \[\n
\text{Total Sum} = S - 2T = 2001000 - 2 \times 2047\n \]\n\n4. **Calculate the final result**:\n \[\n
2001000 - 4094 = 1996906\n \]\n\nThus, the evaluated value of the given expression is
\(\boxed{1996906}\

## Page 21

Avg Entropy of All tokens         Avg Entropy of High-Entropy tokens                 High-Entropy Sum                           Entropy Sum
                 0.10 Correct Mean: 0.15                         Correct Mean: 1.59                   Correct Mean: 96.76                        Correct Mean: 1880.10



Distribution Ratio
                        Incorrect Mean: 0.15                     Incorrect Mean: 1.59                 Incorrect Mean: 203.08                     Incorrect Mean: 3823.21
                 0.08
                 0.06
                 0.04
                 0.02
                 0.000.00 0.05 0.10 0.15 0.20 0.25 0.30           0.50 0.75 1.00 1.25 1.50 1.75            50         100 150 200 250 300 0             2000       4000          6000
                                     Value                                    Value                                      Value                                 Value
                                                    Correct                 Incorrect             Correct Mean                      Incorrect Mean
     Figure 6: Comparative analysis of discriminative ability between HES and other metrics based on 512 responses per
     problem sampled by Qwen3-14B on AIME 2025. The x-axis is specific entropy value.

                            Avg Entropy of All tokens         Avg Entropy of High-Entropy tokens                 High-Entropy Sum                           Entropy Sum
                 0.10 Correct Norm Mean: 0.50                    Correct Norm Mean: 0.64              Correct Norm Mean: 0.28                    Correct Norm Mean: 0.25



Distribution Ratio
                 0.08 Incorrect Norm Mean: 0.60                  Incorrect Norm Mean: 0.66            Incorrect Norm Mean: 0.68                  Incorrect Norm Mean: 0.61
                 0.06
                 0.04
                 0.02
                 0.00 0.0     0.2   0.4   0.6   0.8     1.0     0.0   0.2    0.4   0.6   0.8   1.0   0.0        0.2     0.4   0.6   0.8   1.0   0.0   0.2    0.4   0.6     0.8      1.0
                               Normalized Value                        Normalized Value                          Normalized Value                      Normalized Value
                                                    Correct                 Incorrect             Correct Mean                      Incorrect Mean
     Figure 7: Comparative analysis of discriminative ability between HES and other metrics based on 512 responses per
     problem sampled by Qwen3-14B on AIME 2024.

                            Avg Entropy of All tokens         Avg Entropy of High-Entropy tokens                 High-Entropy Sum                           Entropy Sum
                 0.08 Correct Norm Mean: 0.50                    Correct Norm Mean: 0.67              Correct Norm Mean: 0.30                    Correct Norm Mean: 0.28



Distribution Ratio
                        Incorrect Norm Mean: 0.49                Incorrect Norm Mean: 0.67            Incorrect Norm Mean: 0.54                  Incorrect Norm Mean: 0.43
                 0.06
                 0.04
                 0.02
                 0.00 0.0     0.2   0.4   0.6   0.8     1.0     0.0   0.2    0.4   0.6   0.8   1.0   0.0        0.2     0.4   0.6   0.8   1.0   0.0   0.2    0.4   0.6     0.8      1.0
                               Normalized Value                        Normalized Value                          Normalized Value                      Normalized Value
                                                    Correct                 Incorrect             Correct Mean                      Incorrect Mean
     Figure 8: Comparative analysis of discriminative ability between HES and other metrics based on 512 responses per
     problem sampled by Qwen3-14B on HMMT 2023.

                            Avg Entropy of All tokens         Avg Entropy of High-Entropy tokens                 High-Entropy Sum                           Entropy Sum
                        Correct Norm Mean: 0.47                  Correct Norm Mean: 0.46              Correct Norm Mean: 0.31                    Correct Norm Mean: 0.30



Distribution Ratio
                        Incorrect Norm Mean: 0.47                Incorrect Norm Mean: 0.46            Incorrect Norm Mean: 0.51                  Incorrect Norm Mean: 0.48
                 0.06

                 0.04

                 0.02

                 0.00 0.0     0.2   0.4   0.6   0.8     1.0     0.0   0.2    0.4   0.6   0.8   1.0   0.0        0.2     0.4   0.6   0.8   1.0   0.0   0.2    0.4   0.6     0.8      1.0
                               Normalized Value                        Normalized Value                          Normalized Value                      Normalized Value
                                                    Correct                 Incorrect             Correct Mean                      Incorrect Mean
     Figure 9: Comparative analysis of discriminative ability between HES and other metrics based on 512 responses per
     problem sampled by Qwen3-14B on HMMT 2024.

                            Avg Entropy of All tokens         Avg Entropy of High-Entropy tokens                 High-Entropy Sum                           Entropy Sum
                      Correct Norm Mean: 0.56                    Correct Norm Mean: 0.71              Correct Norm Mean: 0.31                    Correct Norm Mean: 0.28



Distribution Ratio
                 0.08 Incorrect Norm Mean: 0.55                  Incorrect Norm Mean: 0.70            Incorrect Norm Mean: 0.56                  Incorrect Norm Mean: 0.46
                 0.06
                 0.04
                 0.02
                 0.00 0.0     0.2   0.4   0.6   0.8     1.0     0.0   0.2    0.4   0.6   0.8   1.0   0.0        0.2     0.4   0.6   0.8   1.0   0.0   0.2    0.4   0.6     0.8      1.0
                               Normalized Value                        Normalized Value                          Normalized Value                      Normalized Value
                                                    Correct                 Incorrect             Correct Mean                      Incorrect Mean
     Figure 10: Comparative analysis of discriminative ability between HES and other metrics based on 512 responses
     per problem sampled by Qwen3-14B on HMMT 2025.


                                                                                               21
