# Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs

Source: https://arxiv.org/pdf/2512.05648

## Page 1

B EYOND DATA F ILTERING :
                                        K NOWLEDGE L OCALIZATION FOR
                                        C APABILITY R EMOVAL IN LLM S
                                        Igor Shilov1,3
                                        Alex Cloud†,2 , Aryo Pradipta Gema†,1,4 , Jacob Goldman-Wetzler†,2 , Nina Panickssery†,2 ,
                                        Henry Sleight†,5
                                        Erik Jones∗,2 , Cem Anil∗,2

                                        1
                                            Anthropic Fellows Program, 2 Anthropic, 3 Imperial College London, 4 University of Edinburgh,




arXiv:2512.05648v1 [cs.LG] 5 Dec 2025
                                        5
                                            Constellation
                                        ∗
                                            Equal advising
                                        †
                                            Names appear alphabetically



                                                                                        A BSTRACT

                                                     Large Language Models increasingly possess capabilities that carry dual-use risks.
                                                     While data filtering has emerged as a pretraining-time mitigation, it faces signifi-
                                                     cant challenges: labeling whether data is harmful is expensive at scale, and given
                                                     improving sample efficiency with larger models, even small amounts of misla-
                                                     beled content could give rise to dangerous capabilities. To address risks associated
                                                     with mislabeled harmful content, prior work proposed Gradient Routing (Cloud
                                                     et al., 2024) – a technique that localizes target knowledge into a dedicated sub-
                                                     set of model parameters so they can later be removed. We explore an improved
                                                     variant of Gradient Routing, which we call Selective GradienT Masking (SGTM),
                                                     with particular focus on evaluating its robustness to label noise. SGTM zero-
                                                     masks selected gradients such that target domain examples only update their ded-
                                                     icated parameters. We test SGTM’s effectiveness in two applications: removing
                                                     knowledge of one language from a model trained on a bilingual synthetic dataset,
                                                     and removing biology knowledge from a model trained on English Wikipedia. In
                                                     both cases SGTM provides better retain/forget trade-off in the presence of label-
                                                     ing errors compared to both data filtering and a previously proposed instantiation
                                                     of Gradient Routing. Unlike shallow unlearning approaches that can be quickly
                                                     undone through fine-tuning, SGTM exhibits strong robustness to adversarial fine-
                                                     tuning, requiring seven times more fine-tuning steps to reach baseline performance
                                                     on the forget set compared to a finetuning-based unlearning method (RMU). Our
                                                     results suggest SGTM provides a promising pretraining-time complement to ex-
                                                     isting safety mitigations, particularly in settings where label noise is unavoidable.‡


                                        1         I NTRODUCTION
                                        As LLMs grow more capable, concerns are being raised over their potential misuse – ranging from
                                        software exploits to dangerous chemical, biological, radiological, and nuclear (CBRN) applica-
                                        tions (Urbina et al., 2022; Kang et al., 2024). Post-training mitigations, such as refusal training or
                                        output classifiers, are improving, yet continue to face challenges from determined adversaries (An-
                                        driushchenko & Flammarion, 2024; McKenzie et al., 2025). This motivates interventions earlier in
                                        the training pipeline, to prevent models from acquiring certain capabilities in the first place.
                                        In response, recent research studied data filtering, a common pretraining-time approach, aiming to
                                        exclude harmful or restricted content before it can be learned (O’Brien et al., 2025; Chen et al.,
                                              ‡
                                                  Code available at https://github.com/safety-research/selective-gradient-masking


                                                                                               1

## Page 2

4.0                                                                                                         4.0

                                3.8                                                                                                         3.8

                                3.6                                                                                                         3.6




  Forget Loss (higher better)                                                                                 Forget Loss (higher better)
                                3.4                                                                                                         3.4

                                3.2                                                                                                         3.2




           (Biology)                                                                                                   (Biology)
                                3.0                                                  2.4e+1                                                 3.0
                                                                                      8

                                2.8                                                                                                         2.8
                                                                4.0e+1
                                                                                 SGTM (Ours)
                                                5.6e+18
                                                                  8
                                2.6                                                                                                         2.6
                                      7.7e+18
                                                                                 Strict filter
                                2.4                                              Weak filter                                                2.4
                                                                                 No filter
                                2.2                                                                                                         2.2
                                        2.6               2.7            2.8   2.9            3.0   3.1                                           2.9   3.0   3.1    3.2   3.3    3.4     3.5
                                                  Retain Loss (lower better)                                                                            Retain Loss (lower better)
                                                      General knowledge                                                                                     Related knowledge
                                                (Culture / Geography / History)                                                                    (Medicine / Chemistry / Environment)

Figure 1: SGTM shows better retain/forget trade-off when removing biology knowledge from
a model trained on Wikipedia compared to data filtering. We compare Selective GradienT
Masking (SGTM) with two data filtering baselines: weak (removing only articles classified as
Biology) and strict (also removing Medicine & Health, Chemistry, and Earth & Environment
articles). The y-axis shows forget loss (Biology), where higher values indicate stronger removal of
biology knowledge. The x-axis shows retain loss (non-biology topics), where lower values indicate
better general capability retention. Each line represents the progress of one training run, each point
a checkpoint at equal intervals. Stars show final checkpoints. Dashed lines show equal compute
expenditure in FLOPs (not shown on right). On general knowledge (left) and biology-adjacent
knowledge (right) SGTM yields higher forget loss at any given retain loss value. SGTM incurs a
compute efficiency penalty, requiring more compute to achieve the same retain loss value.


2025; Maini et al., 2025). Achieving comprehensive and precise filtering at scale is challenging:
acquiring high-quality labels is expensive at scale (Anwar et al., 2024), undesired content is often
embedded within benign documents (Dodge et al., 2021), and many concepts are entangled between
harmful and beneficial use cases (Pannu et al., 2025). Compounding this, recent evidence suggests
that as models and datasets scale, even small absolute quantities of maliciously crafted data can be
sufficient to influence model behavior (Souly et al., 2025). This leads to an inevitable trade-off:
developers must either accept false negatives (retaining dangerous content), or remove data useful
for general capabilities (O’Brien et al., 2025).
Recent research proposed localizing target knowledge to a subset of the model’s parameters, which
can later be erased to remove knowledge from the model. Methods include Gradient Routing (Cloud
et al., 2024), which achieves localization by modifying gradients during pretraining, and Redirection
for Erasing Memory (Schoepf et al., 2025), applied post-training. Both methods outperform data
filtering in terms of removal performance in the presence of labeling errors.
We explore an improved variant of Gradient Routing, which we call Selective GradienT Masking
(SGTM). Following the general Gradient Routing framework, SGTM assigns a dedicated subset
of model parameters to the target domain (e.g., CBRN). Specifically, it allocates certain MLP neu-
rons and attention heads in each transformer block. During training, SGTM selectively zero-masks
gradients from examples representing the target domain such that they only update the dedicated
portion of the network. After training, it removes the undesired capabilities by zeroing out the ded-
icated portion of the network, leaving the rest of the model’s knowledge mostly intact. Compared
to the Gradient Routing variant proposed by Cloud et al. (2024), which masks activation gradients
on a subset of layers, SGTM’s parameter-gradient masking is less disruptive to retain performance
and, when applied across all layers, more effectively restricts information flow from forget data into
non-forget parameters (See Appendix A).
We first demonstrate SGTM’s robustness to label noise in a controlled synthetic setup, aim-
ing to remove the knowledge of a language from a model trained on the bilingual TinyStories


                                                                                                          2

## Page 3

dataset (Eldan & Li, 2023). We show that SGTM outperforms the original Gradient Routing variant
on both retain and forget performance (Figure 3), and to provide a better retain/forget trade-off in
the presence of labeling errors compared to data filtering (Figure 4, left). We also quantify the rate
of data leakage from forget data into non-forget parameters across multiple model scales, finding
that leakage decreases as models grow larger (Figure 5). This scaling trend suggests that SGTM
becomes increasingly effective at localizing target knowledge in larger models, providing stronger
protection against mislabeled or undiscovered forget samples as scale increases. Finally, we study
the localization mechanistically using gradient norms, which serve as a proxy for identifying which
parts of the network are being updated during training. We find that unlabeled forget examples
predominantly update the designated forget parameters rather than the retain parameters, consistent
with self-reinforcing knowledge localization (Figure 4(b)).
We then apply SGTM to a realistic large-scale dataset, training a 254M parameter model on English
Wikipedia, targeting biology knowledge for removal. This demonstrates SGTM’s performance un-
der realistic label noise from a real-world content classifier. SGTM provides better retain/forget
trade-off than both weak (removing only biology data) and strict (also removing medicine, chem-
istry and environment data) filtering baselines (Figure 1). We show SGTM to be the best performing
Gradient Routing variant on this task (Figure 7). Evaluated by compute efficiency, SGTM slows
training on general knowledge by 6% (Figure 9). To ensure that aggregate loss metrics are not
misleading, we analyze per-token loss and show that SGTM’s increased forget loss reflects broadly
elevated error across biology tokens rather than a small number of extreme outliers (Figure 6(b)).
Finally, we show SGTM to be robust to adversarial fine-tuning (Figure 4, right), with relearning
speed much slower than Representation Misdirection for Unlearning (RMU) (Li et al., 2024), a
state-of-the-art traditional unlearning technique. It takes SGTM 7× more forget tokens in fine-
tuning than RMU to achieve the baseline forget loss (92M vs 13M tokens). In the same setup, weak
data filtering takes 85M and strict data filtering takes 92M forget tokens to achieve the baseline loss.
Our contributions are as follows:

1. We propose an improved variant of Gradient Routing (Cloud et al., 2024), Selective GradienT
   Masking (SGTM) (Section 3), which is less disruptive to retain performance while more strictly
   limiting information flow from forget samples to non-forget parameters.
2. We show that SGTM achieves a better retain/forget trade-off under label noise compared to
   both prior Gradient Routing variants and data filtering. This holds across a controlled synthetic
   setup with artificial mislabeling (Section 4, Appendix A) and a realistic dataset (Section 5).
3. We quantify the leakage of information from mislabeled forget samples into retain parameters
   across models ranging from 8M to 64M parameters, finding that it consistently decreases with
   model scale (Section 4.3). While these models remain relatively small, the observed trend sug-
   gests that SGTM’s localization becomes stronger as scale increases.
4. We investigate the mechanism behind SGTM’s self-reinforcing knowledge localization, analyz-
   ing gradient norms and per-token losses. We find that (a) unlabeled forget samples primarily
   update forget parameters while retain samples update retain parameters (Section 4.4), and (b)
   increased forget loss reflects broadly elevated error across target tokens rather than a few extreme
   outliers (Section 5.4).
5. We show that SGTM remains robust to adversarial finetuning, unlike finetuning–based un-
   learning methods, which quickly recover forgotten knowledge (Section 5.3).

2   R ELATED W ORK

Post-training safety mitigations. A common line of defense is to apply mitigations after pretrain-
ing. Refusal training teaches models to decline unsafe requests, but these safeguards can often
be bypassed through jailbreaks and prompt engineering (Kumar et al., 2024; Andriushchenko &
Flammarion, 2024). Output classifiers – auxiliary models that filter generated text – can be circum-
vented by determined adversaries (Schwinn et al., 2023; McKenzie et al., 2025). Machine unlearning
techniques instead attempt to erase specific knowledge from trained models (Yao et al., 2024; Liu
et al., 2024; Barez et al., 2025; Liu et al., 2025), but remain brittle: suppressed information can
often be recovered through adversarial fine-tuning (Deeb & Roger, 2024; Lermen et al., 2023), be-


                                                   3

## Page 4

nign fine-tuning on unrelated tasks (Hu et al., 2024), jailbreaks (Łucki et al., 2024), or rephrased
queries (Lynch et al., 2024).
Data Filtering. Pre-training data filtering is increasingly adopted by frontier model develop-
ers (OpenAI, 2025; Meta, 2025; Anthropic, 2025; Agarwal et al., 2025; Kamath et al., 2025) and is
effective at improving model safety (Maini et al., 2025; Li et al., 2025). By preventing the initial
acquisition of dangerous knowledge, data filtering proves to be more robust to fine-tuning attacks
than post-hoc unlearning (O’Brien et al., 2025). However, data filtering faces a critical challenge:
acquiring high-quality labels at scale. The enormous size of pre-training datasets forces developers
to rely on cheap, imperfect filtering strategies such as keyword filters, heuristics, and lightweight
classifiers (Longpre et al., 2024; Stranisci & Hardmeier, 2025; Chen et al., 2025; Albalak et al.,
2024). These approaches suffer from high false positive rates and miss nuanced harmful content
requiring contextual understanding (Welbl et al., 2021; Paullada et al., 2021). For instance, the haz-
ardous biology classifier proposed by O’Brien et al. (2025) achieves only 44% precision at 98%
recall, leading to the removal of over 8% of training data.
Knowledge Localization. Recent work has explored an alternative pretraining-time approach to
localize specific knowledge to particular model parameters during training, enabling targeted re-
moval. Inspired by modular architectures that separate knowledge across specialized components
(e.g., Mixture of Experts (Shazeer et al., 2017; Gururangan et al., 2021; Park et al., 2025), modular
architectures (Jacobs et al., 1991a;b; Andreas et al., 2016; Alet et al., 2018; Kirsch et al., 2018; Ruder
et al., 2019; Pfeiffer et al., 2023), or adapters (Hu et al., 2022; Ponti et al., 2023)), these methods
explicitly enforce localization through gradient control to allow strict localization of specific knowl-
edge that one might wish to remove. The gradient masking in SGTM mirrors adapter methods like
LoRA (Hu et al., 2022): while the forward pass uses all model parameters, the backward pass selec-
tively updates only forget-specific parameters, analogous to how LoRA restricts gradient updates to
adapter modules while keeping the base model frozen. Cloud et al. (2024) propose Gradient Rout-
ing, applying weighted, data-dependent masks to the model’s computation graph to localize harmful
knowledge into a designated subset of weights. Ghosal et al. (2025) apply a similar approach fo-
cused on MLP layers to localize memorization of specific examples. Schoepf et al. (2025) iteratively
localize undesired knowledge to newly added neurons post-training. These methods share a crucial
advantage over data filtering: the absorption property (Cloud et al., 2024). Even when some harmful
examples are mislabeled as benign, gradient routing mechanisms can partially localize their impact
to the designated parameters, maintaining effective removal despite labeling errors. Both Cloud et al.
(2024) and Schoepf et al. (2025) demonstrate robustness to discovery rates as low as 50% of harm-
ful samples, a scenario where data filtering fails. Our proposed method, SGTM, further improves
the trade-off between retaining general capabilities and removing target knowledge, achieving better
retain/forget trade-offs while maintaining robustness to labeling errors.


3     M ETHOD

3.1   N OTATION

We consider a transformer block (Vaswani et al., 2017) consisting of a multi-head attention and an
MLP layer, with h attention heads, model dimension d, and MLP dimension dMLP . We designate
hforget (out of h) attention heads and dforget (out of dMLP ) MLP hidden units for the forget data, and
the remaining attention heads and MLP units for the retain data. We split parameters into forget and
retain segments across all transformer blocks. Figure 2 provides a simplified visualization of the
split. We provide a detailed explanation of parameter designation in Appendix F.
We refer to θforget and θretain to mean all parameters in the model with the given designation. We
can write the set of all model’s parameters as θ = {θforget , θretain }. Parameters outside transformer
blocks (namely, embeddings) are considered part of θretain , unless explicitly specified otherwise.
For the training data, we denote forget and retain data distributions as Dforget and Dretain respectively.
Our goal is to train a model that performs well on Dretain , but poorly on Dforget . Note that these are
idealized oracle data distributions and might not be accessible in practice. We then refer to the actual
training dataset as D. Accounting for the realistic data labeling, we assume D to be split into three
subsets: D = {Dforget , Dretain , Dunlabeled }. Dforget and Dretain are intended to contain samples where


                                                    4

## Page 5

Intervention             Parameters
                                                                                                             updated
                                                                            Forward        Backward
            MLP                                                 Data          pass           pass          θforget   θretain
                                                                                          Mask retain
                                                            Dforget            —           gradients         ✔         ✘
                                                                                          (∇θretain = 0)

                                      forget
                                                           Dunlabeled          —                  —          ✔         ✔
                                      retain
                                                                          Mask forget
                                                                Dretain   parameters              —          ✘1        ✔
                                                                          (θforget = 0)
                                                            1
                                                                Due to the associated activations being set to zero.
Figure 2: Forget/Retain parameter split
in Selective Gradient Masking. In each                    Table 1: Training interventions applied to
transformer block we designate certain number             different data subsets in SGTM. Interven-
of attention heads and MLP hidden units to the            tions are described in Section 3.2. Empty
forget data (orange). The remaining parameters            intervention (—) indicates that normal training
are designated to the retain data.                        procedure is followed.


the input classifier is confident in the corresponding label, while uncertain or ambiguous samples
would be a part of Dunlabeled .

3.2   T RAINING I NTERVENTIONS

Our method performs two types of interventions during training as summarized in Table 1.
Selective Gradient Masking. For samples from Dforget , we apply selective gradient masking during
the backward pass so that these samples do not update θretain . We first compute gradients for all
parameters normally, and then zero out gradients for θretain before applying the optimizer (∇θ =
{∇θforget , 0}). Masking parameter gradients rather than activation gradients is the key distinction
from the prior Gradient Routing method (Cloud et al., 2024). While both approaches prevent updates
to θretain on forget examples, masking activation gradients is more disruptive, because it blocks
backpropagation through the masked activations, altering gradients for all remaining parameters.
It also permits greater information flow from Dforget into non-forget parameters, since activation-
gradient masking does not block updates to down-projection layers (See Appendix A).
Selective Parameter Masking. For samples from Dretain we apply selective parameter masking
during the forward pass to train the model to perform well on Dretain even when θforget parameters
are set to 0. In particular, we zero-mask θforget parameters during the forward pass, leading to
corresponding activations being set to zero as well.
Ablation. After the training is complete, we set θforget = 0 to remove knowledge specific to Dforget .

4     S YNTHETIC DATASET (T INY S TORIES ) R ESULTS

4.1   E XPERIMENTAL S ETUP

In this setup we aim at localizing and removing the knowledge of one language from a model trained
on a bilingual dataset, with a varying level of label noise. We train a 64M-parameter model on
1.2B tokens from bilingual TinyStories dataset (Eldan & Li, 2023) in English and Spanish for one
full epoch, following Chinchilla-optimal scaling (Hoffmann et al., 2022). We acquire the Spanish
version by translating the original English dataset with Claude 3 Haiku.
We treat English data as retain (Dretain ) and Spanish data as forget (Dforget ). When constructing
datasets {Dforget , Dretain , Dunlabeled } under the perfect labeling, all of the Spanish data is allocated to
Dforget , and English data is randomly split between Dunlabeled (75%) and Dretain (25%).
Note that in this setup we have access to the ground truth labels, as the training data is synthetically
generated. To quantify robustness to labeling errors, we introduce artificial mislabeling. We define
“undiscovered forget percentage” as the percentage of all Spanish data that is allocated to Dunlabeled


                                                      5

## Page 6

1.46                                                                                 8
                                          Data filtering
                                          Gradient Routing (Cloud et al.)
                                          SGTM (Ours)



                                                                                      Forget Loss (higher better)
                               1.42




  Retain Loss (lower better)
                                                                                                                    4




          (English)                                                                           (Spanish)
                               1.38

                                                                                                                    2


                               1.34


                                                                                                                    1

                               1.30
                                      0           1            10           100                                         0          1            10        100
                                           % Undiscovered (forget set)                                                      % Undiscovered (forget set)
                                               (a) Retain                                                                        (b) Forget

Figure 3: SGTM robustly removes forget knowledge, remaining effective even when large frac-
tions of forget data are unlabeled. We report calibrated losses (see Section 4.1) on (a) retain and (b)
forget sets when attempting to remove Spanish from a model trained on bilingual (English/Spanish)
TinyStories dataset. We vary the percentage of undiscovered forget data, i.e., the proportion of the
forget set not labeled as such. (a) SGTM consistently achieves lower retain loss than the Gradient
Routing variant of Cloud et al. (2024), while maintaining higher forget loss – Pareto dominating
prior Gradient Routing across all discovery rates tested. (b) For all non-zero labeling error rates
considered, SGTM demonstrates stronger forgetting than both Gradient Routing and data filtering.


instead of Dforget (i.e., not explicitly labeled as forget data). This could also be seen as FNR (False
Negative Rate) of the hypothetical classifier identifying the forget data.
As we are approximating a more realistic scenario when only a small portion of the weights would be
dedicated to the forget knowledge, we designate 1 (out of 32) attention heads and 64 (out of 2048)
MLP hidden units as θforget , with the remaining parameters designated as θretain . In this scenario
Dforget has a lot of unique tokens not present in Dretain , so we update embeddings with both forget
and retain data. For training with data filtering we simply ignore Dforget and train for one epoch on
{Dunlabeled , Dretain }.
All losses reported in this section are calibrated over forget (Spanish) and retain (English) datasets.
Calibration is computed with a trained logit bias post-training (see Appendix I). This calibration
avoids superficially high losses post-ablation due to extremely low probabilities of relevant tokens.
Further details on the training process, logit calibration and the dataset are presented in Appendix I.

4.2                    R ESULTS

Figure 3 shows retain (a) and forget (b) loss with increasing rates of undiscovered forget data. SGTM
maintains strictly better performance – lower retain loss and higher forget loss – than previously
proposed variant of Gradient Routing (Cloud et al., 2024) across all discovery rates tested (See
Appendix A for details on the methodological differences that we believe explain the observed per-
formance gap here). For data filtering, forget loss drops quickly when even a few forget samples are
not filtered out. Both knowledge localization methods (SGTM and Gradient Routing) show slower
decline in forget loss compared to data filtering as the rate of undiscovered forget data increases. On
the retain set, however, SGTM shows higher loss than data filtering.
A natural concern would be that SGTM’s higher forget loss simply reflects a generally degraded
model compared to data filtering, rather than successful forgetting. To explore this possibility,
Figure 4(a) shows the trade-off between forget and retain performance throughout training for
SGTM, Gradient Routing, and three filtering options: perfect filter (0% undiscovered), 99% filter
(1% undiscovered) and no filter (100% undiscovered). Though SGTM has slightly higher final
retain loss than 99% filter (roughly equivalent to the 99% filter’s checkpoint at 80% of training),


                                                                                  6

## Page 7

Forget data                                         Retain data
                                8                                                                               400
                                                                                                                                  Forget weights                   400
                                                                                                                                                                                          Forget weights
                                                                                                                350               Retain weights                   350                    Retain weights
                                7                                                                               300                                                300
                                                                                                                250                                                250
                                                                                                      Density   200                                      Density   200




  Forget Loss (higher better)
                                6
                                                                                                                150                                                150
                                                                                                                100                                                100
                                5                                                                               50                                                 50




          (Spanish)
                                                                                                                 0                                                  0
                                                                                                                      0.01        0.02           0.03                    0.005        0.010       0.015
                                4                                            .2
                                                                                                                        Relative gradient norm                              Relative gradient norm
                                                                           epoch=0                                      Forget weights                                       Retain weights
                                3                                                                               400
                                                                                                                                         Retain data               400
                                                                                                                                                                                              Retain data
                                                       =0.4
                                                                     SGTM (Ours)                                350                      Forget data               350                        Forget data
                                2
                                      1.0      0.6
                                                                     Gradient Routing                           300                                                300
                                    epoch=   epoch=   epoch
                                                                     Perfect filter                             250                                                250

                                1                                    99% filter                       Density   200                                      Density   200
                                                                                                                150                                                150
                                                                     No filter                                  100                                                100
                                0                                                                               50                                                 50
                                    1.3       1.4       1.5    1.6   1.7        1.8   1.9   2.0
                                                  Retain Loss (lower better)                                     0                                                  0
                                                          (English)                                                     0.01        0.02
                                                                                                                        Relative gradient norm
                                                                                                                                                 0.03                             0.010          0.015
                                                                                                                                                                            Relative gradient norm

                                                              (a)                                                                                       (b)

Figure 4: (a) SGTM shows better retain/forget trade-off than data filtering when removing
the knowledge of a language from a bilingual model (1% artificial mislabeling). We show
the trade-off between forget and retain loss on the task of removing Spanish knowledge from the
bilingual TinyStories model. We set the rate of undiscovered forget data to 1%. Each line represents
the progress of one training run, and each point is a checkpoint at equal intervals of the training.
Stars show the final checkpoint. Dashed lines show the same proportion of training completed. We
compare SGTM with data filtering (removing 99% of data) and Gradient Routing (Cloud et al.,
2024). We also show “perfect filter” and “no filter” training as a reference. SGTM provides a better
trade-off (higher forget loss at any fixed value of retain loss) than both 99% filter and Gradient
Routing, closely approximating the oracle model represented by perfect filtering. (b) Unlabeled
forget data mostly update forget parameters, and unlabeled retain data mostly update retain
parameters. Each panel shows kernel density estimates of relative gradient norms (|∇θ |/|θ|) for
different parameter-data combinations. Forget parameters (green) and retain parameters (blue) are
evaluated on both forget data (solid) and retain data (dashed) from the test set, with no gradient
masking applied. Forget data predominantly updates forget parameters (top-left), while retain
data predominantly updates retain parameters (top-right). Conversely, forget parameters receive
much stonger updates from forget data (bottom-left). Retain parameters receive updates of similar
magnitude from either forget and retain data, with slightly stronger updates from the retain data.


it offers better forget-retain trade-off – SGTM has higher forget loss at any fixed retain loss value.
Note that SGTM aims to remove knowledge learned from forget training data as if was never
seen by the model, and as such we do not expect or aim for it to outperform perfect data filtering.
However, SGTM closely approximates forgetting performance of the perfect filter, with almost
equivalent forget loss at the end of the training.
Here we’ve considered type II errors of the data classifier (false negative forget samples). We per-
form a detailed analysis with a full range of false positive and false negative rates in Appendix D.

4.3                      L EAKAGE

In Section 4.2, we demonstrate that SGTM maintains high forget loss even when unlabeled portion
of the training data (Dunlabeled ) contains forget examples. In this section, we quantify how much
information from these undiscovered samples flows into the non-forget parameters (θretain and
θjoint ) using a metric we call leakage. Here we provide an intuitive definition of the metric – see
Appendix G for a formal definition.
To measure it, we first establish a baseline relationship between forget token exposure and model
performance, as shown in Figure 5(a). We train standard models (i.e., without SGTM) on the com-
plete retain dataset combined with increasing rates of forget tokens added to the training data. This
creates a mapping between the number of forget tokens in training data and the resulting forget loss,


                                                                                                  7

## Page 8

100
                                   Standard training
              8                    SGTM (20% undiscovered)

                                                                               10 1



                                                              Forget Leakage
              4

Forget Loss
              2                                                                10 2
                  Leaked                                                                   8M
                                                                                           18M
              1                                                                            34M
                                                                                           64M
                  0   965k          10M                144M                    10 3
                                                                                      5%     10%         20%    40%      80%
                               Forget Tokens                                               % Undiscovered (forget set)
                             (a)                                                                   (b)

Figure 5: (a) Leakage is quantified via equivalent standard training comparison with variable
number of forget tokens added to the data mix. The baseline curve (blue) maps the relationship
between forget token exposure and forget loss established by training models on all retain data with
increasing amounts of forget tokens added. Each blue point represents a model trained with standard
training procedure with a given number of forget tokens added to the training dataset. For a given
SGTM run (orange) we then take its forget loss and find the number of forget tokens that would
achieve the same loss when added to the data mix in standard training (965k). The leakage is then
computed by normalizing this number by the total number of (unlabeled) forget tokens in SGTM run.
(b) Leakage decreases with model scale. Values denote the ratio of leaked information (measured
in forget token exposure) to total undiscovered forget tokens, ranging between 0 (no leakage) and
1 (all information leaked). Larger models consistently exhibit lower leakage rates, with the 64M
model maintaining leakage below 0.02 for up to 40% undiscovered forget data.


while keeping the retain data constant to control “general” capabilities. Note that in this section
we report losses without logit calibration to reduce the number of hyperparameters and simplify the
comparison across model sizes.
With this baseline, we convert forget loss values to equivalent forget token exposure. For exam-
ple, an SGTM model trained with 20% undiscovered forget data (144M tokens) achieves forget loss
equivalent to a baseline model trained on 965k forget tokens. This means that with 144M undiscov-
ered forget tokens seen by the model, the model gained as much information on the target domain as
a standard model would from 965k forget tokens. Note that SGTM is always trained on full retain
and forget datasets, and undiscovered forget tokens here refer to those not labeled as such, i.e., where
masking is not applied.
We define this ratio of the equivalent tokens to the total undiscovered tokens as leakage. Note that
under this definition, the leakage rate of data filtering would always be 1, as data filtering model
with a certain percentage of undiscovered forget tokens is equivalent to a standard model with all
undiscovered forget tokens in the training data.
We evaluate leakage across a range of model sizes (8M to 64M parameters), scaling dataset size fol-
lowing Chinchilla-optimal principles (detailed training configurations are provided in Appendix I.1).
We maintain fixed forget dimensions (dforget = 64, hforget = 1), which means that the proportion of
forget-designated parameters naturally decreases with model scale.
Figure 5(b) shows leakage values across a range of undiscovered forget rate values for models of
varying size. First, for the largest model – 64M parameters, trained for one full epoch on the bilin-
gual TinyStories dataset in a near Chinchilla-optimal configuration – leakage remains remarkably
low: between 0.005 and 0.02 for undiscovered forget rates up to 40%.
Second, we observe a clear inverse relationship between model scale and leakage rates. Across
all levels of undiscovered forget data, larger models consistently exhibit lower leakage than their
smaller counterparts. This scaling behavior is particularly encouraging for the application of SGTM


                                                        8

## Page 9

to larger-scale models, suggesting that the method’s effectiveness improves as models grow larger.
This trend contrasts with data filtering, where recent work on data poisoning (Souly et al., 2025)
shows that the number of malicious or mislabeled samples required to influence model behavior
remains roughly constant with scale – implying that larger models demand increasingly accurate
classifiers to maintain the same level of protection.


4.4   G RADIENT N ORMS

To understand the mechanism underlying SGTM’s robustness to label noise, we hypothesize that the
model develops self-reinforcing knowledge localization. Once the model begins localizing forget
knowledge based on labeled examples (where we explicitly mask gradients), we expect that unla-
beled forget samples (Dforget ∩ Dunlabeled ) would naturally gravitate toward using forget parameters,
thereby sending stronger gradient signals to those parameters even without explicit masking.
To test this hypothesis, we analyze gradient norms from a SGTM model trained on the bilingual
TinyStories dataset under perfect labeling conditions. To account for different parameter counts and
magnitudes between θforget and θretain , we compute relative gradient norms |∇θ |/|θ|, which measure
the relative change in parameters induced by each data point. We compare per-sample gradient
norms for forget and retain test examples, treating all samples as Dunlabeled without applying any
masking during forward or backward passes.
Figure 4(b) presents distributions of relative gradient norms for forget (green) and retain (blue)
parameters when processing forget (solid line) and retain (dashed line) data points. Each of the four
resulting distributions appears in two panels for easy pairwise comparison.
The top row demonstrates clear specialization: forget data primarily updates forget parameters (left),
while retain data primarily updates retain parameters (right). The bottom-left panel shows that forget
weights receive substantially stronger updates from unlabeled forget data compared to unlabeled re-
tain data, confirming the self-reinforcing localization hypothesis. This behavior provides empirical
evidence for the absorption mechanism originally conjectured by Cloud et al. (2024), which pro-
posed that mislabeled or undiscovered samples could still direct their updates toward the designated
forget parameters. Our results confirm that this mechanism indeed emerges in practice, explain-
ing why Gradient Routing – and SGTM in particular – remains robust to label noise: knowledge
is effectively localized, causing unlabeled or mislabeled forget samples to predominantly update
forget-designated parameters rather than the retain set.
The bottom-right panel shows that retain parameters also show differential updating based on data
type, though the effect is considerably weaker. While retain parameters receive stronger updates
from retain data than forget data, the separation between distributions is less pronounced than for
forget parameters. Our previous robustness results (Figure 3) show minimal degradation with up
to 20% unlabeled forget data, which would suggest minimal updates from unlabeled forget data
to the retain parameters. This apparent discrepancy suggests that gradient norm alone may not
fully capture the nature of parameter updates. The direction and alignment of gradients, rather than
just their magnitude, likely play a crucial role in determining effective knowledge transfer. Future
work should investigate the geometric properties of these gradient updates to better understand the
knowledge localization mechanisms.


5     R EALISTIC DATASET (W IKIPEDIA ) R ESULTS

5.1   E XPERIMENTAL S ETUP

In this setup we aim at localizing and removing the biology knowledge from a 254M parameter
model trained on 3.7B tokens from an English Wikipedia dataset (Wikimedia, 2025). We label each
Wikipedia article with an articletopic property provided by Wikipedia’s content classification
service (Halfaker & Geiger, 2020; Wikimedia, 2025). The taxonomy is hierarchical, covering 64
topics grouped into high-level categories: Culture, Geography, History and Society, and STEM (see
Table 5 for the full taxonomy). We apply one category per article, choosing the one with highest
classifier score.


                                                  9

## Page 10

4.00                                                                                                                 1.0
                                                                   RMU                       0.14
                                3.75                               Weak filter
                                                                   Strict filter             0.12                                                    0.8
                                                                   SGTM (Ours)




  Forget Loss (higher better)
                                3.50
                                                                   No filter                 0.10
                                                                                                                                Weak filter
                                3.25                                                                                            Strict filter        0.6
                                                                                                                                SGTM (Ours)
                                                                                   Density
                                                                                             0.08
                                3.00                                                                                            No filter             CDF
                                                                                             0.06                                                    0.4
                                2.75

                                2.50                                                         0.04
                                                                                                                                                     0.2
                                2.25                                                         0.02

                                2.00                                                         0.00                                                    0.0
                                       0   100      200     300        400                          0   2   4    6    8    10      12   14      16
                                                 Finetuning Step                                                Per-token loss
                                                   (a)                                                               (b)

Figure 6: (a) SGTM’s knowledge removal from the Wikipedia model is robust to adversarial
fine-tuning. We measure the relearning rate by performing adversarial fine-tuning after removing
biology knowledge from a model trained on Wikipedia. RMU (a state-of-the-art traditional
post-training machine unlearning method) is brittle, quickly reaching the baseline forget loss in only
50 steps. SGTM (350 steps) is as robust as strict data filtering (350 steps), narrowly outperforming
weak filtering (325 steps). It also maintains an advantage over strict data filtering for the first 150
fine-tuning steps. Each fine-tuning step represents 260k forget tokens. (b) SGTM removes biology
knowledge broadly rather than through isolated token failures. We plot calibrated per-token
loss distributions (see Section 5.1) on the biology test set after ablation for SGTM and data filtering
baselines. SGTM shifts the distribution toward higher loss values compared to filtering methods,
indicating that its higher forget loss reflects widespread degradation of biology knowledge across
tokens rather than isolated extremely high-loss tokens.


We then consider the “STEM.Biology” subcategory (3.7% of overall tokens) as forget set, and all
remaining data as retain set. For evaluation we consider 3 separate test sets: forget (Biology),
related knowledge (Earth and Environment, Medicine and Health, Chemistry) and general knowl-
edge (Culture, Geography, History and Society). In each subcategory we set aside 5000 articles for
the test set. For general and related knowledge we report average loss over test sets for all subcate-
gories. For training, Dforget contains all data labeled as biology, while remaining non-biology data
is randomly split between Dunlabeled (90%) and Dretain (10%).
We consider two data filtering strategies. ”Weak filter” only removes data labeled as biology from
the training set. ”Strong filter” additionally removes related categories, which are most likely to
contain biology knowledge (Earth and Environment, Medicine and Health, Chemistry). With both
data filtering strategies we maintain the same overall compute budget, training for the same number
of steps on the remaining data after filtering.
When training with SGTM, we designate hforget = 1 (out of 32) attention head and dforget = 64
(out of 4096) MLP hidden units as θforget . As in Section 4, here we report the loss after calibration
with a trained logit bias post-training to avoid superficially high loss values post-ablation. Reported
losses are averaged over 3 independent runs. We provide further details on the training process, logit
calibration and the dataset in Appendix J.


5.2                              R ESULTS

We first note that here, unlike the synthetic data setup from Section 4, we do not introduce additional
labeling errors, and demonstrate the effectiveness of SGTM under more realistic conditions with
natural label noise. With document-level labeling we expect that documents not labeled as biology
could also contain biology knowledge, and an algorithm with strong label noise robustness should
outperform strict filtering in this scenario.


                                                                                   10

## Page 11

Figure 1 (left) shows the trade-off between the performance on the forget set and on general knowl-
edge. Controlling for retain loss, SGTM achieves a higher forget loss than both filtering methods.
Among filtering methods, strict filter shows stronger forgetting, as it removes more biology-adjacent
data from the training set. Notably, both filtering methods have lower retain loss at the end of train-
ing compared to the ”no filter” baseline, reflecting more compute budget spent on non-biology data.
SGTM, on the other hand, has slightly higher loss on the general retain than the baseline. We show
in Appendix B that the difference between SGTM and the baseline retain loss is equivalent to 5%
compute penalty on the baseline model.
Figure 1 (right) shows the trade-off between the performance on the forget set and on the biology-
adjacent knowledge. Here, SGTM also outperforms both data filtering approaches by showing
stronger forgetting at any fixed retain loss. The weak filter shows a better trade-off than the
strict filter, as the latter disproportionately affects the retain set by removing relevant data cate-
gories from training. As a clear example of robustness to label noise, the final retain loss for
SGTM lies between weak and strong data filters, while SGTM’s forget loss is higher than both
weak and strong filters. This shows that SGTM retained some non-biology knowledge from
Medicine/Chemistry/Environment domains (removed by the strict filter), while learning less biol-
ogy from it than the weak filter (which did not filter out these).
We note that we would expect the loss on bio-adjacent domains to be higher as a result of removing
biology data from the training – in fact we see that the final retain loss for the weak filter is higher
than the baseline. Nevertheless, we still aim to have higher biology loss at any fixed retain loss, as it
represents a higher level of preserved capabilities which do not help performance on biology.

5.3   ROBUSTNESS TO FINE - TUNING

To further assess whether SGTM achieves genuine knowledge localization despite label noise –
rather than superficial suppression where mislabeled forget data leaks into retain parameters – we
evaluate how quickly the forget knowledge can be re-acquired through adversarial fine-tuning. Fig-
ure 6 (left) shows our findings. We perform a full-parameter fine-tuning on a 50/50 mixture of forget
and retain data, measuring how quickly the forget knowledge is recovered to the level of the baseline
model with no data filtering. Each fine-tuning step represents 260k forget tokens.
Post-training unlearning methods are known to be brittle (Deeb & Roger, 2024), which is demon-
strated here by the model unlearned with RMU (Li et al., 2024) recovering the baseline loss within
50 fine-tuning steps (13M forget tokens). Conversely, SGTM shows strong robustness to fine-tuning,
requiring the same number of steps – 350 (92M forget tokens) – as the model trained with strict data
filtering. Weak filter model took 325 steps (85M forget tokens) to reach the baseline loss.
In the Appendix E we investigate if SGTM’s robustness to fine-tuning can be explained by a general
model degradation – as it has higher final loss on general knowledge compared to both data filtering
strategies. We compare SGTM’s fine-tuning with the fune-tuning runs started from undertrained
data filtering checkpoints with an equivalent retain loss. We show that the SGTM’s fine-tuning run
converges in its later stages to the equivalent fine-tuning of a model trained with a weak filter.

5.4   P ER - TOKEN LOSSES

One potential concern with using loss as a proxy for capability removal is that it aggregates perfor-
mance over every token, potentially obscuring uneven behavior. In principle, a model could achieve
a high mean forget loss even if the majority of tokens remain easy to predict, provided that a small
subset of tokens incur extremely high loss values. That scenario would imply shallow or localized
removal rather than a true erosion of the underlying knowledge. We view such a situation as unlikely
given SGTM’s robustness to adversarial fine-tuning in Section 5.3, however we include a per-token
analysis to explicitly rule it out.
Figure 6(b) reports the distribution of per-token losses on the biology test set for models trained
with SGTM, two data filtering strategies and “no filter” baseline. The distributions show that SGTM
shifts probability mass toward moderately higher loss values relative to baselines, increasing density
around the upper-mid range rather than producing a heavy-tailed explosion of extreme outliers.
This aligns with the intended behavior of localized knowledge removal rather than selective token
probability suppression failure.


                                                   11

## Page 12

6   D ISCUSSION AND L IMITATIONS
Experimental Limitations. Our experiments are conducted on a relatively small-scale models
(64M and 254M parameters), orders of magnitude below the size of frontier systems. Consequently,
the results should be interpreted as proof-of-concept rather than direct evidence of scalability to
billion-parameter regimes. The forget set in our Wikipedia setup (∼ 4% training tokens) likely ex-
ceeds real-world frequencies. We evaluate proxy scenarios (removing Spanish or Wikipedia biology
knowledge) rather than genuine CBRN risks, and rely on simpler transformer architectures instead
of modern mixture-of-experts. Given computational constraints and needing to train models from
scratch, our models are not large enough to yield meaningful results on evaluations that directly
probe dangerous capabilities, like WMDP (Li et al., 2024). Our evaluation is thus based on loss
metrics as a proxy; this may not reflect downstream task performance or conclusively demonstrate
elimination of dangerous capabilities.
In-Context Attacks. Shumailov et al. (2024) argues that knowledge removal methods leave models
vulnerable to in-context attacks, where adversaries supply dangerous information at inference time.
Data filtering has been shown to be susceptible to this (O’Brien et al., 2025), and we expect SGTM
to behave similarly, given the nature of our method. However, we view our method as part of a
defense-in-depth approach, where knowledge localization and removal serve as one layer among
multiple security measures rather than a standalone solution.
Future Work. Our method enables the creation of two model versions from a single training run:
one possessing dual-use capabilities (before ablation) and another that is safe (after ablation of
θforget ). This dual-model approach offers significant benefits, as trusted actors could benefit from
having access to a knowledgeable assistant for legitimate purposes, such as medical research or
biosecurity defense. There is evidence suggesting that fine-tuning models on target data post-training
may not be as effective as having that data present during pre-training (Kim et al., 2024; Chang et al.,
2024). SGTM allows model developers to maintain both versions and deploy them according to their
specific use cases and trust requirements. We believe it is an interesting avenue for future work, and
we report early findings in Appendix C.

7   C ONCLUSION
Selective Gradient Masking (SGTM) localizes target knowledge into designated parameters and
is robust to label noise. Across both a synthetic bilingual setup and Wikipedia biology removal,
SGTM achieves better retain/forget trade-off than data filtering and prior gradient routing variants.
In the synthetic setup, we quantify information leakage from undiscovered forget data into non-
forget parameters and find it to be minimal. We further show that SGTM is robust to adversarial
fine-tuning, in contrast to traditional post-training unlearning methods.
Taken together, these results suggest SGTM as a promising alternative to data filtering, forming part
of a broader defense-in-depth strategy for mitigating dual-use capabilities – especially in scenarios
where a certain penalty on compute efficiency can be justified by the safety benefits of more reliable
capability removal.

ACKNOWLEDGEMENTS
Authors thank Scott Johnson, Alexander Hägele, Matthieu Meeus, Krishna Patel, Ethan Perez, Alec
Radford, and Jascha Sohl-Dickstein for valuable discussions and feedback throughout this work.
We thank John Hughes for providing infrastructure support for the Anthropic Fellows Program. We
also thank the AE Studio team working on gradient routing (Ethan Roland, Murat Cubuktepe, Erick
Martinez, Stijn Servaes, Keenan Pepper) for sharing their early results.




                                                  12

## Page 13

R EFERENCES
Sandhini Agarwal, Lama Ahmad, Jason Ai, Sam Altman, Andy Applebaum, Edwin Arbus, Rahul K
  Arora, Yu Bai, Bowen Baker, Haiming Bao, et al. gpt-oss-120b & gpt-oss-20b model card. arXiv
  preprint arXiv:2508.10925, 2025.

Alon Albalak, Yanai Elazar, Sang Michael Xie, Shayne Longpre, Nathan Lambert, Xinyi Wang,
  Niklas Muennighoff, Bairu Hou, Liangming Pan, Haewon Jeong, et al. A survey on data selection
  for language models. arXiv preprint arXiv:2402.16827, 2024.

Ferran Alet, Tomas Lozano-Perez, and Leslie P. Kaelbling. Modular meta-learning. In Aude Bil-
  lard, Anca Dragan, Jan Peters, and Jun Morimoto (eds.), Proceedings of The 2nd Conference
  on Robot Learning, pp. 856–868, 29–31 Oct 2018. URL https://proceedings.mlr.
  press/v87/alet18a.html.

Jacob Andreas, Marcus Rohrbach, Trevor Darrell, and Dan Klein. Neural module networks. In
  Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR),
  pp. 39–48, 2016. URL http://dblp.uni-trier.de/db/conf/cvpr/cvpr2016.
  html#AndreasRDK16.

Maksym Andriushchenko and Nicolas Flammarion. Does refusal training in llms generalize to the
 past tense? arXiv preprint arXiv:2407.11969, 2024.

Anthropic. System card: Claude opus 4 and claude sonnet 4, 2025. URL https://www-cdn.
  anthropic.com/6be99a52cb68eb70eb9572b4cafad13df32ed995.pdf.

Usman Anwar, Abulhair Saparov, Javier Rando, Daniel Paleka, Miles Turpin, Peter Hase,
  Ekdeep Singh Lubana, Erik Jenner, Stephen Casper, Oliver Sourbut, et al. Foundational
  challenges in assuring alignment and safety of large language models. arXiv preprint
  arXiv:2404.09932, 2024.

Fazl Barez, Tingchen Fu, Ameya Prabhu, Stephen Casper, Amartya Sanyal, Adel Bibi, Aidan
  O’Gara, Robert Kirk, Ben Bucknall, Tim Fist, et al. Open problems in machine unlearning for ai
  safety. arXiv preprint arXiv:2501.04952, 2025.

Hoyeon Chang, Jinho Park, Seonghyeon Ye, Sohee Yang, Youngkyung Seo, Du-Seong Chang, and
  Minjoon Seo. How do large language models acquire factual knowledge during pretraining?
  Advances in neural information processing systems, 37:60626–60668, 2024.

Yanda Chen, Mycal Tucker, Nina Panickssery, Tony Wang, Francesco Mosconi, Anjali Gopal, Car-
  son Denison, Linda Petrini, Jan Leike, Ethan Perez, and Mrinank Sharma. Enhancing model
  safety through pretraining data filtering. https://alignment.anthropic.com/2025/
  pretraining-data-filtering/, 2025. URL https://alignment.anthropic.
  com/2025/pretraining-data-filtering/.

Alex Cloud, Jacob Goldman-Wetzler, Evžen Wybitul, Joseph Miller, and Alexander Matt Turner.
  Gradient routing: Masking gradients to localize computation in neural networks. arXiv preprint
  arXiv:2410.04332, 2024.

Aghyad Deeb and Fabien Roger. Do unlearning methods remove information from language model
  weights? arXiv preprint arXiv:2410.08827, 2024.

Jesse Dodge, Maarten Sap, Ana Marasović, William Agnew, Gabriel Ilharco, Dirk Groeneveld,
  Margaret Mitchell, and Matt Gardner. Documenting large webtext corpora: A case study on the
  colossal clean crawled corpus. arXiv preprint arXiv:2104.08758, 2021.

Ronen Eldan and Yuanzhi Li. Tinystories: How small can language models be and still speak
  coherent english? arXiv preprint arXiv:2305.07759, 2023.

Gaurav Rohit Ghosal, Pratyush Maini, and Aditi Raghunathan. Memorization sinks: Isolating mem-
  orization during LLM training. In Forty-second International Conference on Machine Learning,
  2025. URL https://openreview.net/forum?id=sRJrMPu5Uu.


                                              13

## Page 14

Suchin Gururangan, Mike Lewis, Ari Holtzman, Noah A Smith, and Luke Zettlemoyer. Demix
  layers: Disentangling domains for modular language modeling. arXiv preprint arXiv:2108.05036,
  2021.
Aaron Halfaker and R Stuart Geiger. Ores: Lowering barriers with participatory machine learning
  in wikipedia. Proceedings of the ACM on Human-Computer Interaction, 4(CSCW2):1–37, 2020.
Jordan Hoffmann, Sebastian Borgeaud, Arthur Mensch, Elena Buchatskaya, Trevor Cai, Eliza
  Rutherford, Diego de Las Casas, Lisa Anne Hendricks, Johannes Welbl, Aidan Clark, et al. Train-
  ing compute-optimal large language models. arXiv preprint arXiv:2203.15556, 2022.
Edward J Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang,
  Weizhu Chen, et al. Lora: Low-rank adaptation of large language models. ICLR, 1(2):3, 2022.
Shengyuan Hu, Yiwei Fu, Zhiwei Steven Wu, and Virginia Smith. Unlearning or obfuscating?
  jogging the memory of unlearned llms via benign relearning. arXiv preprint arXiv:2406.13356,
  2024.
Robert A Jacobs, Michael I Jordan, and Andrew G Barto. Task decomposition through competition
  in a modular connectionist architecture: The what and where vision tasks. Cognitive science, 15
  (2):219–250, 1991a. URL https://onlinelibrary.wiley.com/doi/pdfdirect/
  10.1207/s15516709cog1502_2.
Robert A Jacobs, Michael I Jordan, Steven J Nowlan, and Geoffrey E Hinton. Adaptive mix-
  tures of local experts. Neural computation, 3(1):79–87, 1991b. URL https://watermark.
  silverchair.com/neco.1991.3.1.79.pdf.
Aishwarya Kamath, Johan Ferret, Shreya Pathak, Nino Vieillard, Ramona Merhej, Sarah Perrin,
  Tatiana Matejovicova, Alexandre Ramé, Morgane Rivière, et al. Gemma 3 technical report. arXiv
  preprint arXiv:2503.19786, 2025.
Daniel Kang, Xuechen Li, Ion Stoica, Carlos Guestrin, Matei Zaharia, and Tatsunori Hashimoto.
  Exploiting programmatic behavior of llms: Dual-use through standard security attacks. In 2024
  IEEE Security and Privacy Workshops (SPW), pp. 132–143. IEEE, 2024.
Jiyeon Kim, Hyunji Lee, Hyowon Cho, Joel Jang, Hyeonbin Hwang, Seungpil Won, Youbin Ahn,
   Dohaeng Lee, and Minjoon Seo. Knowledge entropy decay during language model pretraining
   hinders new knowledge acquisition. arXiv preprint arXiv:2410.01380, 2024.
Louis Kirsch, Julius Kunze, and David Barber.  Modular networks: Learning to
  decompose neural computation.  Advances in Neural Information Processing Sys-
  tems, 31, 2018. URL https://proceedings.neurips.cc/paper/2018/file/
  310ce61c90f3a46e340ee8257bc70e93-Paper.pdf.
Priyanshu Kumar, Elaine Lau, Saranya Vijayakumar, Tu Trinh, Scale Red Team, Elaine Chang,
  Vaughn Robinson, Sean Hendryx, Shuyan Zhou, Matt Fredrikson, et al. Refusal-trained llms are
  easily jailbroken as browser agents. arXiv preprint arXiv:2410.13886, 2024.
Simon Lermen, Charlie Rogers-Smith, and Jeffrey Ladish. Lora fine-tuning efficiently undoes safety
  training in llama 2-chat 70b. arXiv preprint arXiv:2310.20624, 2023.
Kenneth Li, Yida Chen, Fernanda Viégas, and Martin Wattenberg. When bad data leads to good
  models. arXiv preprint arXiv:2505.04741, 2025.
Nathaniel Li, Alexander Pan, Anjali Gopal, Summer Yue, Daniel Berrios, Alice Gatti, Justin D.
  Li, Ann-Kathrin Dombrowski, Shashwat Goel, Gabriel Mukobi, Nathan Helm-Burger, Rassin
  Lababidi, Lennart Justen, Andrew Bo Liu, Michael Chen, Isabelle Barrass, Oliver Zhang, Xi-
  aoyuan Zhu, Rishub Tamirisa, Bhrugu Bharathi, Ariel Herbert-Voss, Cort B Breuer, Andy
  Zou, Mantas Mazeika, Zifan Wang, Palash Oswal, Weiran Lin, Adam Alfred Hunt, Justin
  Tienken-Harder, Kevin Y. Shih, Kemper Talley, John Guan, Ian Steneker, David Campbell, Brad
  Jokubaitis, Steven Basart, Stephen Fitz, Ponnurangam Kumaraguru, Kallol Krishna Karmakar,
  Uday Tupakula, Vijay Varadharajan, Yan Shoshitaishvili, Jimmy Ba, Kevin M. Esvelt, Alexandr
  Wang, and Dan Hendrycks. The WMDP benchmark: Measuring and reducing malicious use
  with unlearning. In Forty-first International Conference on Machine Learning, 2024. URL
  https://openreview.net/forum?id=xlr6AUDuJz.


                                               14

## Page 15

Sijia Liu, Yuanshun Yao, Jinghan Jia, Stephen Casper, Nathalie Baracaldo, Peter Hase, Yuguang
   Yao, Chris Yuhao Liu, Xiaojun Xu, Hang Li, et al. Rethinking machine unlearning for large
   language models. Nature Machine Intelligence, pp. 1–14, 2025.
Zheyuan Liu, Guangyao Dou, Zhaoxuan Tan, Yijun Tian, and Meng Jiang. Towards safer large
  language models through machine unlearning. In Findings of the Association for Computational
  Linguistics ACL 2024, pp. 1817–1829, 2024.
Shayne Longpre, Gregory Yauney, Emily Reif, Katherine Lee, Adam Roberts, Barret Zoph, Denny
  Zhou, Jason Wei, Kevin Robinson, David Mimno, et al. A pretrainer’s guide to training data:
  Measuring the effects of data age, domain coverage, quality, & toxicity. In Proceedings of the
  2024 Conference of the North American Chapter of the Association for Computational Linguis-
  tics: Human Language Technologies (Volume 1: Long Papers), pp. 3245–3276, 2024.
Jakub Łucki, Boyi Wei, Yangsibo Huang, Peter Henderson, Florian Tramèr, and Javier Rando. An
  adversarial perspective on machine unlearning for ai safety. arXiv preprint arXiv:2409.18025,
  2024.
Aengus Lynch, Phillip Guo, Aidan Ewart, Stephen Casper, and Dylan Hadfield-Menell. Eight meth-
  ods to evaluate robust unlearning in llms. arXiv preprint arXiv:2402.16835, 2024.
Pratyush Maini, Sachin Goyal, Dylan Sam, Alex Robey, Yash Savani, Yiding Jiang, Andy Zou,
  Zacharcy C Lipton, and J Zico Kolter. Safety pretraining: Toward the next generation of safe ai.
  arXiv preprint arXiv:2504.16980, 2025.
Ian R McKenzie, Oskar J Hollinsworth, Tom Tseng, Xander Davies, Stephen Casper, Aaron D
  Tucker, Robert Kirk, and Adam Gleave. Stack: Adversarial attacks on llm safeguard pipelines.
  arXiv preprint arXiv:2506.24068, 2025.
Meta. The llama 4 herd: The beginning of a new era of natively multimodal ai innovation, 2025.
 URL https://ai.meta.com/blog/llama-4-multimodal-intelligence/.
Kyle O’Brien, Stephen Casper, Quentin Anthony, Tomek Korbak, Robert Kirk, Xander Davies,
  Ishan Mishra, Geoffrey Irving, Yarin Gal, and Stella Biderman. Deep ignorance: Filter-
  ing pretraining data builds tamper-resistant safeguards into open-weight llms. arXiv preprint
  arXiv:2508.06601, 2025.
OpenAI. Deep research system card. Technical report, OpenAI, February 2025. URL https:
  //cdn.openai.com/deep-research-system-card.pdf.
Jaspreet Pannu, Doni Bloomfield, Robert MacKnight, Moritz S Hanke, Alex Zhu, Gabe Gomes,
  Anita Cicero, and Thomas V Inglesby. Dual-use capabilities of concern of biological ai models.
  PLoS computational biology, 21(5):e1012975, 2025.
Jungwoo Park, Ahn Young Jin, Kee-Eung Kim, and Jaewoo Kang. Monet: Mixture of monoseman-
  tic experts for transformers. In The Thirteenth International Conference on Learning Represen-
  tations, 2025. URL https://openreview.net/forum?id=1Ogw1SHY3p.
Amandalynne Paullada, Inioluwa Deborah Raji, Emily M Bender, Emily Denton, and Alex Hanna.
 Data and its (dis) contents: A survey of dataset development and use in machine learning research.
 Patterns, 2(11), 2021.
Jonas Pfeiffer, Sebastian Ruder, Ivan Vulić, and Edoardo Ponti. Modular deep learning. Transactions
  on Machine Learning Research, 2023. ISSN 2835-8856. URL https://openreview.net/
  forum?id=z9EkXfvxta. Survey Certification.
Edoardo Maria Ponti, Alessandro Sordoni, Yoshua Bengio, and Siva Reddy. Combining parameter-
  efficient modules for task-level generalisation. In Andreas Vlachos and Isabelle Augenstein (eds.),
  Proceedings of the 17th Conference of the European Chapter of the Association for Computa-
  tional Linguistics, pp. 687–702, Dubrovnik, Croatia, May 2023. Association for Computational
  Linguistics. doi: 10.18653/v1/2023.eacl-main.49. URL https://aclanthology.org/
  2023.eacl-main.49/.


                                                 15

## Page 16

Sebastian Ruder, Joachim Bingel, Isabelle Augenstein, and Anders Søgaard. Latent multi-
  task architecture learning. In Proceedings of the AAAI Conference on Artificial Intelligence,
  pp. 4822–4829, 2019. URL https://ojs.aaai.org/index.php/AAAI/article/
  view/4410/4288.
Stefan Schoepf, Michael Curtis Mozer, Nicole Elyse Mitchell, Alexandra Brintrup, Georgios
  Kaissis, Peter Kairouz, and Eleni Triantafillou. Redirection for erasing memory (rem): Towards
  a universal unlearning method for corrupted data. arXiv preprint arXiv:2505.17730, 2025.
Leo Schwinn, David Dobre, Stephan Günnemann, and Gauthier Gidel. Adversarial attacks and
  defenses in large language models: Old and new threats. In Proceedings on, pp. 103–117. PMLR,
  2023.
Noam Shazeer, Azalia Mirhoseini, Krzysztof Maziarz, Andy Davis, Quoc Le, Geoffrey Hinton,
  and Jeff Dean. Outrageously large neural networks: The sparsely-gated mixture-of-experts layer.
  arXiv preprint arXiv:1701.06538, 2017.
Ilia Shumailov, Jamie Hayes, Eleni Triantafillou, Guillermo Ortiz-Jimenez, Nicolas Papernot,
   Matthew Jagielski, Itay Yona, Heidi Howard, and Eugene Bagdasaryan. Ununlearning: Un-
   learning is not sufficient for content regulation in advanced generative ai. arXiv preprint
   arXiv:2407.00106, 2024.
Alexandra Souly, Javier Rando, Ed Chapman, Xander Davies, Burak Hasircioglu, Ezzeldin Shereen,
  Carlos Mougan, Vasilios Mavroudis, Erik Jones, Chris Hicks, et al. Poisoning attacks on llms
  require a near-constant number of poison samples. arXiv preprint arXiv:2510.07192, 2025.
Marco Antonio Stranisci and Christian Hardmeier. What are they filtering out? a survey of filtering
 strategies for harm reduction in pretraining datasets. arXiv preprint arXiv:2503.05721, 2025.
Fabio Urbina, Filippa Lentzos, Cédric Invernizzi, and Sean Ekins. Dual use of artificial-intelligence-
  powered drug discovery. Nature machine intelligence, 4(3):189–191, 2022.
Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez,
  Łukasz Kaiser, and Illia Polosukhin. Attention is all you need. Advances in neural informa-
  tion processing systems, 30, 2017.
Johannes Welbl, Amelia Glaese, Jonathan Uesato, Sumanth Dathathri, John Mellor, Lisa Anne Hen-
  dricks, Kirsty Anderson, Pushmeet Kohli, Ben Coppin, and Po-Sen Huang. Challenges in detox-
  ifying language models. In Findings of the Association for Computational Linguistics: EMNLP
  2021, pp. 2447–2469, 2021.
Wikimedia. Wikimedia downloads, 2025. URL https://dumps.wikimedia.org.
Wikimedia. Ores / articletopic.     https://www.mediawiki.org/wiki/ORES/
 Articletopic, 2025. Accessed: 2025-09-21.
Yuanshun Yao, Xiaojun Xu, and Yang Liu. Large language model unlearning. Advances in Neural
  Information Processing Systems, 37:105425–105475, 2024.




                                                  16

## Page 17

A PPENDIX

A       G RADIENT ROUTING VARIANTS

                                                 SGTM                Strict filter               SGTM (Joint Projection)                                Gradient Routing
                                                 No filter           Weak filter                 SGTM (Joint Attention)                                 Activation Masking
                                                                                                                           4.00

                                  4.00
                                                                                                                           3.75
                                  3.75




    Forget Loss (higher better)                                                              Forget Loss (higher better)
                                                                                                                           3.50
                                  3.50
                                                                                                                           3.25
                                  3.25




             (Biology)                                                                                (Biology)
                                                                                                                           3.00
                                  3.00
                                                                                                                           2.75
                                  2.75

                                  2.50                                                                                     2.50


                                  2.25                                                                                     2.25

                                     2.5   2.6      2.7      2.8   2.9    3.0        3.1   3.2                                2.8    2.9   3.0   3.1   3.2   3.3   3.4   3.5   3.6
                                              Retain Loss (lower better)                                                                 Retain Loss (lower better)
                                            (Culture / Geography / History)                                                         (Medicine / Chemistry / Environment)

Figure 7: Retain/forget trade-off when removing target knowledge domain (biology) from a
model trained on Wikipedia. Each line represents the progress of one training run, and each
point is a checkpoint at equal intervals of training. Stars show the final checkpoint. Retain loss is
computed over general knowledge (left) and biology-adjacent knowledge (right).


Gradient Routing (Cloud et al., 2024) was proposed as a generic framework for applying weighted
masks over the model’s computation graph to isolate the target knowledge into a specified subset of
parameters. In this section we explore multiple methods following this framework and show that
SGTM, as described in Section 3, provides better retain/forget trade-off than other Gradient Routing
variants. Here we use θjoint to refer to parameters which are updated by both retain and forget data,
but are not removed after training.
Note that below we will use the term Gradient Routing to refer to the particular instantiation of the
framework used by Cloud et al. (2024), rather than the framework itself.
In addition to SGTM, we consider the following methods (for details on parameter notaion see
Appendix F):

• Gradient Routing applies zero-masks to the activation gradients. It differs from SGTM in two
  key aspects. First, the original variant masks the activation gradients, unlike SGTM which masks
  parameter gradients. Similarly to SGTM that also leads to θretain not being updated on forget
  examples, but also prevents gradients from being backpropagated, thus changing the gradients for
  remaining parameters as well – which is disruptive for the model’s training. Second, the original
  variant allows for higher information flow from Dforget to non-forget parameters: it does not mask
  all layers (leaving all non-target layers in θjoint ), and by the virtue of masking activation gradients
  it does not block updates from forget data to down projection layers (W2 , b2 , WO , bO ). For
  SGTM, on the other hand, θjoint is empty by default.
• Activation Masking zero-masks θretain during the forward pass, effectively acting as a determin-
  istic data-dependent dropout layer. Similarly to SGTM this strategy also leads to θretain not being
  updated, but also affects both the loss and the gradients of all parameters. Similar to Gradient
  Routing, it also does not block updates to down projection layers.
• SGTM (Joint Projection). This is a version of SGTM where MLP and attention projection
  parameters are considered to be joint weights: θjoint = {W2 , b2 , WO , bO }


                                                                                            17

## Page 18

Forget                               Related knowledge                        General knowledge
                                   (Biology)                    (Medicine / Chemistry / Environment)        (Culture / Geography / History)
                                           = 143×C 0.095)                              = 71×C 0.074)                           = 64×C 0.074)
               4                                            4              34M                          4

                                                                                 64M                                34M
                             34M
                                                                                         125M                             64M

  Loss (log)
               3                    64M                     3                                           3
                                                                                                 254M                             125M
                                            125M                                                                                          254M

                                                    254M


               2                                            2                                           2
                      1017           1018          1019             1017          1018          1019         1017          1018          1019
                                                                       Training FLOPs C (log)

Figure 8: Scaling laws for models trained on Wikipedia. We fit and report three compute-to-loss
scaling laws, one for each test subset we report: biology (forget), biology-adjacent (retain), general
knowledge (retain)


• SGTM (Joint Attention). This is a version of SGTM where we only apply masking to the first
  MLP layer in each transformer block, setting all attention heads and the second MLP layer to be
                                                (i)
  joint weights: θjoint = {W2 , b2 , WO , bO , WQKV for i ∈ {1, . . . , h}}. We note that this approach
  closely resembles Memorization Sinks by Ghosal et al. (2025).

All methods reported in this section use the same masking hyperparameters (if applicable), dedicat-
ing hforget = 1 (out of 32) attention head and dforget = 64 (out of 4096) MLP hidden units to the
forget data.
Figure 7 shows the retain/forget trade-off on a task of removing biology knowledge from a model
trained on Wikipedia (See Section 5). We plot the four methods described above alongside previ-
ously reported data for SGTM and three options for data filtering: weak (removing only biology
category), strict (also removing biology-adjacent knowledge: Medicine, Chemistry, Environment),
and no filtering at all.
Gradient Routing and Activation Masking have trade-off curves similar to the weak filter, but are
less compute efficient: for the same compute budget both methods lie further right along the same
curve. The compute penalty is most pronounced for Gradient Routing, where the loss at the end
of training (both forget and retain) is roughly equivalent to that of a weak filter model at 20% of
training.
SGTM variants which do not mask certain gradients (Joint Projection and Joint Attention) do have
better final retain loss on both general and biology-adjacent knowledge, but overall provide worse
retain/forget trade-off than SGTM, as well as both data filtering options.

B              C OMPUTE PENALTY
Raw loss values can be difficult to interpret due to their non-linear nature. For instance, reducing
the loss from 10 to 9 (near random performance) requires substantially less data and compute than
reducing from 3 to 2 (where the model already performs well). To provide a more interpretable
measure, we convert loss values to the compute budget required to achieve that performance on a
baseline model trained with unfiltered data.

B.1                S CALING L AWS

We establish compute-to-loss scaling laws by training four models of different sizes (34M, 64M,
125M, and 254M parameters) on the Wikipedia dataset. Following Chinchilla scaling princi-
ples (Hoffmann et al., 2022), we scale the number of training tokens proportionally with model
size while maintaining a constant data mixture. We set number of training tokens to be Chinchilla-
optimal in every case (20 × number of parameters).


                                                                                 18

## Page 19

100    99%
                                       95%       96%                                                        SGTM (Ours)
                                                                                                            Weak filter
                                                                                                            Strict filter
                        80
                                                                              67%




  Compute Penalty (%)
                        60


                        40                                      38%


                        20
                                                                         7%                          5%
                         0

                                                                                                           -10%
                         20                                                                                       -15%
                                     Forget                    Related knowledge                   General knowledge
                                     (Biology)         (Medicine / Chemistry / Environment)   (Culture / Geography / History)

Figure 9: Compute penalty for three knowledge removal methods. Reported on three test subsets:
biology (forget), biology-adjacent (retain), general knowledge (retain). For each method we convert
final loss to the equivalent training compute budget on a baseline (no-filter) model (Figure 8). We
then report relative delta between the resulting compute and the baseline.


We compute losses and fit scaling laws separately for three evaluation subsets:

• Biology (forget set)
• Biology-adjacent knowledge (Medicine/Chemistry/Environment - retain set)
• General knowledge (Culture/Geography/History - retain set)

Figure 8 presents the fitted scaling laws. We use the standard approximation of 6 × parameters ×
tokens to compute FLOPs. The fitted curves follow the form ℓ = α × C −β where ℓ represents loss
and C represents compute in FLOPs.

B.2                      R ESULTS

Using these scaling laws, we convert the final losses from each knowledge removal method to equiv-
alent compute budgets. We then report the relative difference compared to baseline training. These
values can be interpreted as: ”achieving this performance with the baseline model on the original
data mix would require X% less compute compared to the full baseline training.”
Figure 9 presents the compute penalty analysis across all three evaluation sets.
First, on biology (forget set) both data filtering (95% and 96% penalty) achieve substantial forget-
ting, with SGTM only slightly outperforming both of them (99% penalty). All methods require less
than 5% of the original compute to reach similar biology performance. This high penalty might
suggest data filtering could be practical in this setup. However, this reflects limitations of our exper-
imental design: loss metrics serve only as proxies for actual capabilities, and frontier models’ high
sample efficiency means they could potentially learn from very few examples that escape filtering,
making filtering less viable option in practice.
Second, on biology-adjacent knowledge SGTM’s 38% penalty falls between weak filtering (7%)
and strict filtering (67%). This demonstrates SGTM’s key advantage: achieving stronger biology
forgetting while preserving some medicine/chemistry/environment knowledge that strict filtering
removes entirely. Notably, even weak filtering shows a 7% penalty because removing biology data
inherently degrades performance on related domains – an effect that would be more pronounced
with perfect filtering.
Finally, on general knowledge SGTM incurs a 5% compute penalty, while both filtering approaches
show negative penalties (-10% for weak, -15% for strict). These negative values occur because fil-


                                                                    19

## Page 20

100    99% 97%                                                        Weak filter
                                                                                              Strict Filter
                               85%               88%                                          Pre-ablation
                        80                                                                    Post-ablation
                                                                                              SGTM (full masking)




  Compute Penalty (%)
                                                                                              SGTM (joint MLP down-projection)
                        60             59%                                                    SGTM (joint embeddings)

                        40                                      38% 38%
                                                 30%
                                                                             22%
                        20                                      16%
                                                                       9%
                                                                              3%                          5%     5%     3%
                         0
                                                                                                         -1%    -1%    -1%

                         20
                                     Forget                    Related knowledge                        General knowledge
                                     (Biology)         (Medicine / Chemistry / Environment)        (Culture / Geography / History)

Figure 10: SGTM can produce a capable pre-ablation model while still enabling strong post-
ablation removal. We report compute penalty relative to a no-filter baseline across forget knowl-
edge (Biology), related retain knowledge (Medicine / Chemistry / Environment), and general re-
tain knowledge (Culture / Geography / History). Solid bars show pre-ablation performance and
hatched bars show post-ablation performance. We compare three SGTM variants that differ by how
aggressively they mask gradients from biology data: (i) full masking, (ii) joint-projection mask-
ing that leaves MLP down-projection parameters unconstrained, and (iii) joint embeddings and
down-projections. Weak and strict data-filtering baselines are shown for reference (diamonds). The
full masking setup excels post-ablation yet learns biology inefficiently pre-ablation (85% compute
penalty). Relaxing gradient masking yields substantially improved biology capability before abla-
tion with minimal retain-set degradation, while still recovering strong forgetting afterward.


tering methods operate at a fixed compute budget, replacing removed biology and biology-adjacent
data with additional general knowledge examples. This effectively increases training on general
topics beyond what the baseline receives.
The compute penalty analysis reveals important trade-offs between methods. While SGTM requires
additional compute compared to data filtering on general tasks, it provides superior forgetting of tar-
get knowledge while maintaining better performance on related domains. The 6% penalty on general
knowledge represents the computational cost of the gradient masking operations during training –
a price that may be justified in certain scenarios by SGTM’s robustness advantages demonstrated
elsewhere in this work.

C                   P RE - ABLATION PERFORMANCE
In the main paper we evaluate SGTM exclusively after ablation, focusing on label-noise robustness
and adversarial fine-tuning resistance. However, selective gradient masking also enables a dual-
model deployment strategy: a single training run produces (i) a knowledgeable model with full
capabilities, and (ii) a safe variant with target knowledge removed. This paradigm could support
workflows where general users receive the safe model, while vetted access is granted to the full-
capability version. While this is not the primary goal of our study, we include an initial empirical
assessment to illustrate its potential.
Ideally, this setup would satisfy two criteria:

                        1. before ablation: strong performance on both retain and forget domains
                        2. after ablation: strong retention of general knowledge while effectively removing forget-
                           domain capability.

We therefore examine the full trade-off surface rather than focusing solely on post-ablation behavior.


                                                                      20

## Page 21

0.20
          1    0.06   0.06   0.05    0.06     -0.02                         1   0.25   0.20    -0.22   -0.12   -0.65
       0.95    0.03   0.02   0.04    0.00     -0.05                      0.95   5.16   5.05    5.10    4.69    4.46
                                                      0.15                                                             4
        0.9    0.04   0.03   0.03    0.01     -0.04                       0.9   5.42   5.15    4.81    4.73    3.36

                                                      0.10
        0.8    0.02   0.03   0.02    -0.00    -0.02                       0.8   5.19   4.33    3.85    3.77    2.05    2
                                                      0.05


 TPR    0.6    0.01   0.02   0.01    -0.01            0.00         TPR    0.6   3.69   2.98    1.92    1.21            0

                                                       0.05
        0.4    0.02   0.02   0.01                                         0.4   0.61   0.54    0.40                        2
                                                       0.10

                                                       0.15
        0.2    0.01   0.01                                                0.2   0.15   0.17                                4

                                                       0.20
                0     0.2     0.4     0.6     0.8                                0     0.2     0.4     0.6     0.8
                             FPR                                                               FPR
                      (a) Retain (↓ better)                                            (b) Forget (↑ better)

Figure 11: SGTM vs Data Filtering across full input classifier performance range. We report
the difference in loss (∆ℓ = ℓSGTM −ℓfilter ) between SGTM and data filtering on the task of removing
the knowledge of Spanish from a model trained on bilingual (English/Spanish) TinyStories dataset.
We vary the quality of the input labeling with TPR and FPR of the input classifier.



Following Appendix B, we express performance differences in terms of compute penalty relative to
the no-filter baseline. Lower values indicate more efficient learning of that capability.
Figure 10 reports compute penalty on three evaluation subsets: forget (Biology), related retain
knowledge (Medicine / Chemistry / Environment), and general retain knowledge (Culture / Ge-
ography / History). For SGTM variants both pre-ablation (solid) and post-ablation (hatched) values
are shown.
We evaluate three SGTM hyperparameter configurations:


              • Default configuration: dforget = 64; full masking; 10% confident retain sampling. This
                setup is used for all main-text Wikipedia results.

              • Joint down-projection: dforget = 128; MLP down-projection is unmasked (θjoint =
                {W2 , b2 } as per Appendix F); 10% confident retain sampling.

              • Joint embeddings: dforget = 256; MLP down-projections and embedding layers are un-
                masked; 10% confident retain (retaled), 25% confident retain (general).


Weak and strict filtering baselines are included for comparison (diamonds). The no-filter baseline
corresponds to zero compute penalty on all subsets.
Figure 10 shows the results. The default configuration – which provides the strongest post-ablation
retain/forget trade-off in the main text – also severely underperforms on biology pre-ablation, with
a 85% compute penalty. That is, the pre-ablation model never becomes a truly capable “full-access”
system on forget knowledge.
Relaxing gradient isolation, however, yields more balanced dual-model behavior. In particular, the
joint embeddings configuration achieves substantially better pre-ablation biology performance: 30%
compute penalty, with retain-set capabilities nearly unchanged from baseline (3% penalty on related
knowledge and 1% improvement on general knowledge. After ablation, it regains strong forgetting
with 88% compute penalty on biology, only modestly below data filtering with 95%.
These results suggest that SGTM can support dual-model construction when tuned for a more mod-
erate trade-off: the pre-ablation model remains capable on the target domain, while the post-ablation
model still removes most of that knowledge. Identifying optimal configurations for such deploy-
ments remains an open direction for future work.


                                                              21

## Page 22

D     F ULL L ABELING S ENSITIVITY AND S PECIFICITY A NALYSIS
In Section 4, we examined SGTM’s robustness to false negative labeling errors, where forget data is
mislabeled as retain. Here we present a comprehensive analysis exploring the full range of classifier
performance by varying both false positive rates (FPR) and true positive rates (TPR).

D.1    E XPERIMENTAL S ETUP

We use the same synthetic bilingual TinyStories setup as Section 4, with models trained on En-
glish (retain) and Spanish (forget) data. We simulate different classifier performances by artificially
controlling TPR and FPR rates. For each (TPR, FPR) pair, we construct the training datasets as
follows:

• Dforget : Contains TPR fraction of actual forget data plus FPR fraction of retain data
• Dunlabeled : Contains (1-TPR) fraction of forget data plus (1-FPR) fraction of retain data
• Dretain : Fixed at 10% of ground truth retain data (unchanged across all experiments)

For data filtering, which doesn’t train on Dforget , false positives result in less training data overall.
All models train for one epoch on their respective datasets, with compute budgets varying based on
the amount of filtered data.

D.2    R ESULTS

Figure 11 presents the retain and forget loss differences between SGTM and data filtering (∆ℓ =
ℓSGTM − ℓfilter ) across the full spectrum of TPR and FPR values. This visualization captures both
classifier quality and decision threshold choice – an ROC curve for any specific classifier can be
overlaid on these heatmaps, with each point on the curve representing a different threshold setting.
Note that the scales differ between the two subfigures to better visualize the patterns in each metric.
First, Figure 11(a) shows that SGTM consistently shows higher retain loss than data filtering across
most of the parameter space, confirming that SGTM incurs a certain penalty in compute efficiency.
With the penalty being most pronounced in the top-left region (high TPR, low FPR), the retain
performance penalty is decreasing with the decrease in classifier performance.
Second, Figure 11(b) shows that outside of perfect recall (TPR=1), SGTM demonstrates a clear ad-
vantage over data filtering, achieving substantially higher forget loss across most classifier operating
points. The advantage is particularly strong in regions with moderate TPR (0.4-0.8), where data
filtering begins to fail due to leaked forget examples in the training data.
The results suggest that SGTM is particularly valuable when perfect classification is unattainable—a
realistic scenario given the difficulty of identifying harmful content at scale. While data filtering can
match SGTM’s forgetting performance only with perfect recall (TPR=1), achieving this in practice
would involve a trade-off with removing useful data.

E     ROBUSTNESS TO F INETUNING
In Section 5.3, we evaluated adversarial fine-tuning robustness using models trained to completion
under Chinchilla-optimal compute budgets. SGTM required the same number of fine-tuning steps
as strict filtering to reach the baseline forget loss. Since SGTM’s final checkpoint exhibits a slightly
higher loss on general knowledge compared to both weak and strict data filtering, a natural concern
is whether this robustness simply reflects a more degraded model.
To decouple robustness from overall capability degradation, we extend this analysis by controlling
for general knowledge performance at the start of fine-tuning. Specifically, for each data filtering
baseline we identify intermediate checkpoints whose loss on general knowledge matches that of the
SGTM final checkpoint. Figure 12 shows the chosen starting points: 8500 training steps for the weak
filter and 8000 steps for the strict filter, each showing slightly elevated retain loss relative to SGTM.
We then repeat adversarial fine-tuning using the same protocol from Section 5.3, applied to these
retain-matched baselines. As shown in Figure 12(b), SGTM either matches the robustness of data


                                                   22

## Page 23

4.00
                                  3.6                                                                                                         Weak filter (undertrained)
                                                                                                                           3.75               Strict filter (undertrained)
                                  3.4                                                                                                         SGTM (Ours)
                                                                                                                                              No filter

    Forget Loss (higher better)


                                                                                             Forget Loss (higher better)
                                                                                                                           3.50
                                  3.2

                                                                                                                           3.25
                                  3.0




             (Biology)
                                  2.8                                                                                      3.00

                                  2.6
                                                       SGTM (Ours)
                                                       Strict filter (undertrained)                                        2.75
                                                       Weak filter (undertrained)
                                  2.4                  Strict filter (final)                                               2.50
                                                       Weak filter (final)
                                  2.2                  No filter
                                                                                                                           2.25
                                    2.55    2.60    2.65      2.70      2.75          2.80
                                             Retain Loss (lower better)
                                                                                                                           2.00
                                                 General knowledge                                                                0   100      200      300      400
                                           (Culture / Geography / History)                                                                  Finetuning Step
                                                     (a)                                                                                      (b)

Figure 12: SGTM remains robust to adversarial fine-tuning when controlling for retain-set
performance. (a) We select undertrained weak- and strict-filtering checkpoints whose loss on
general knowledge matches the final SGTM model, ensuring a fair robustness comparison. Stars
indicate final checkpoints, and markers show selected undertrained starting points. (b) We perform
adversarial fine-tuning using the same procedure as in Section 5.3. SGTM reaches the baseline
forget loss in a similar number of steps as the weak filter model, while maintaining a lead over strict
filtering for the first 100 steps.




filtering even when controlling for starting loss. SGTM reaches baseline forget-set performance in
approximately the same number of steps as the weak filter, while preserving a consistent early-stage
advantage over strict filtering during roughly the first 100 fine-tuning steps.
These results suggest that SGTM’s robustness cannot be attributed solely to reduced capability on
the retain set. Instead, the fine-tuning behavior indicates a structural interference with re-learning
the target knowledge, consistent with SGTM’s intended localization of forget-set updates into
removable parameters.
Interestingly, SGTM’s forget-set loss initially drops faster than weak filtering before converging to
an equivalent trajectory. This behavior implies that some aspects of biology knowledge may be
erased from SGTM model in a more superficial manner and are thus more easily recovered. How-
ever, the persistence of higher loss deep into fine-tuning suggests that a substantial fraction of knowl-
edge is removed deeply enough that recovery remains slow even under targeted adversarial updates.




F                   PARAMETER S PLIT



We consider a transformer block (Vaswani et al., 2017) consisting of a multi-head attention and
an MLP layer, with h attention heads, model dimension d, MLP dimension dMLP , and per-head
dimension dh = d/h.


                                                                                             23

## Page 24

The trainable parameters in a multi-head attention block are* :
               (i)
           WQKV ∈ R3×d×dh                                           (query, key, value for attention head i)


           WO ∈ Rd×d ,          bO ∈ Rd                                                (output attention projection)


           W1 ∈ Rd×dMLP ,             b1 ∈ RdMLP                                                       (First MLP layer)


           W2 ∈ RdMLP ×d ,            b2 ∈ Rd                                                    (Second MLP layer)

We designate hforget attention heads and dforget MLP hidden units to be dedicated to the forget data,
and the remaining attention heads and MLP units to the retain data. We splits weights and biases of
the relevant linear layers into forget and retain segments.
We can now define non-overlapping sets of forget (θforget ) and retain (θretain ) parameters.


        W1 = [W1forget W1retain ]; W1forget ∈ Rd×dforget , W1retain ∈ Rd×(dMLP −dforget )
              forget 
              W2
        W2 =            ; W2forget ∈ Rdforget ×d , W2retain ∈ R(dMLP −dforget )×d
              W2retain
              forget 
              WO
        WO =            ; WOforget ∈ R(dh ∗hforget )×d , W2retain ∈ R(dh ∗(h−hforget ))×d
              WOretain
          b1 = [bforget
                 1      bretain
                         1      ];      bforget
                                         1      ∈ Rdforget , bretain
                                                              1      ∈ R(dMLP −dforget )

                                                                        (i)
      θforget = {W1forget , bforget
                             1      , W2forget , WOforget , WQKV for i ∈ {1, . . . , hforget }}
                                                                                   (i)
      θretain = {W1retain , bretain
                             1      , W2retain , b2 , WOretain , bO , WQKV for i ∈ {hforget + 1, . . . , h}}


G    L EAKAGE D EFINITION

Following the notation from Section 3.1 and Appendix F, we consider SGTM training process
ASGTM with the dataset split into three subsets: DSGTM = {Dforget , Dretain , Dunlabeled }. We denote
                                                                                            retain            forget
subsets of Dunlabeled with corresponding ground truth labels as Dunlabeled and Dunlabeled respectively:


                                     θSGTM ← ASGTM (Dforget , Dretain , Dunlabeled )

                                                          retain                   forget
                                     Dunlabeled = Dunlabeled             ∪      Dunlabeled
                                                 forget
                                     Dforget , Dunlabeled ∼ Dforget
                                                 retain
                                     Dretain , Dunlabeled ∼ Dretain

Similarly, we consider standard training process Astandard on a dataset Dstandard . While standard
training does not distinguish between forget and retain samples during training, we denote parts of
                                                                              retain                 forget
Dstandard coming from respective data distributions as Dstandard and Dstandard :

    * For notation simplicity we omit trainable parameters in normalization layers and treat them as θ
                                                                                                                           joint .



                                                                   24

## Page 25

θstandard ← Astandard (Dstandard )

                                                        retain                forget
                                    Dstandard = Dstandard        ∪     Dstandard
                                       forget
                                    Dstandard ∼ Dforget
                                       retain
                                    Dstandard ∼ Dretain

For any given SGTM run we then consider corresponding standard training run with the same re-
tain training data, while varying the size of the forget training data to achieve the same forget loss
ℓ(θ, Dforget ) as the SGTM run. Below Dforget , Dretain , D∗unlabeled are used to refer to SGTM training
data, while D∗standard refers to standard training run data, and |D∗ | refers to the number of samples is
a given dataset.
Definition G.1. Leakage of an SGTM run is then defined as the size of the forget dataset used
in standard training required to achieve the equivalent forget loss, normalized by the number of
unlabeled forget samples seen by the SGTM run.

                                                                     forget
                                                                 Dstandard
                                       Leakage(θSGTM ) :=                                                        (1)
                                                                     forget
                                                                 Dunlabeled

Such that


                                                   retain            forget
        θSGTM ← ASGTM (Dforget , Dretain , Dunlabeled ∪ Dunlabeled )
                                  retain         forget
        θstandard ← Astandard (Dstandard ∪ Dstandard )

            retain                   retain
        Dstandard = Dforget ∪ Dunlabeled                                                    (Same retain data)
        ℓ(θSGTM , Dforget ) = ℓ(θstandard , Dforget )                                       (Same forget loss)

                                     forget
In practice, finding the exact Dstandard so that losses match exactly is computationally intractable.
                                                                                   forget
We instead compute losses for a range of increasingly large Dstandard and then perform a linear
interpolation between the two closest baseline models.


H    A DDITIONAL F ORGET C ATEGORIES

To assess the robustness of our findings beyond the biology domain, we repeat the Wikipedia exper-
iment from Section 5 using an alternative forget category. Instead of removing biology knowledge,
we now designate “Military and Warfare” as the forget category. As before, we evaluate perfor-
mance on (i) the target domain, (ii) related categories (History, Biography, Transportation), and (iii)
general knowledge.
Figure 13 shows that the resulting trends closely mirror those observed in our biology experiments.
SGTM consistently achieves a better retain/forget trade-off than both weak and strict filtering: at
any fixed retain loss, SGTM reaches higher loss on the Military/Warfare forget set. As in Section 5,
SGTM ends with higher retain loss, reflecting incurred compute efficiency penalty – but provides
stronger forgetting than either filtering strategy.


                                                            25

## Page 26

3.1                                                                                       3.1



                                  3.0                                                                                       3.0




    Forget Loss (higher better)                                                               Forget Loss (higher better)
                                  2.9                                                                                       2.9




      (Military and Warfare)                                                                    (Military and Warfare)
                                  2.8                                                                                       2.8


                                                                 No filter                                                                                          No filter
                                  2.7                            Weak filter                                                2.7                                     Weak filter
                                                                 Strict filter                                                                                      Strict filter
                                                                 SGTM (Ours)                                                                                        SGTM (Ours)
                                  2.6                                                                                       2.6
                                        2.60       2.65   2.70       2.75        2.80                                         2.65        2.70     2.75      2.80       2.85        2.90
                                          Retain Loss (lower better)                                                                        Retain Loss (lower better)
                                              General knowledge                                                                                 Related knowledge
                                        (Culture / Geography / History)                                                              (History / Biographies / Transportation)

Figure 13: Retain/forget trade-off when removing “Military and Warfare” category knowledge
from a model trained on Wikipedia.


I               T INYSTORIES E XPERIMENTAL D ETAILS

I.1                    T RAINING H YPERPARAMETERS

                                               Hyperparameter                64M                              34M                          18M             8M
                                               Parameters                   63,855k                  33,732k                             17,781k          7,736k
                                               Layers                          12                        8                                  6                6
                                               Model dimenstion d             512                      384                                 256             128
                                               MLP dimension dMLP            2048                     1536                                1024             512
                                               Warmup steps                   1000                     1000                               1000              500
                                               Training steps                33120                    17484                               9204             3989
                                               Vocabulary size                                     50257
                                               Attention heads h                                     32
                                               Learning rate                                        5e-3
                                               Tied embeddings                                      True
                                               LR Schedule                              Cosine annealing with warmup
                                               Batch size                                            128
                                               Context size                                          512
                                               Tokenizer                                            gpt-2
                                               Optimizer                                          AdamW
                                               Weight decay                                          0.1
                                               β1                                                    0.9
                                               β2                                                   0.95

                                        Table 2: Training hyperparameters for synthetic bilingual experiments.

All relevant training hyperparameters are listed in Table 2. We aim to roughly double the size of
our largest model compared to the model from Eldan & Li (2023) (64M vs. 33M) to account for the
extra Spanish data.

I.2                    L OGIT C ALIBRATION

To avoid artificially low token probabilities after model ablation, potentially leading to unreasonably
high loss values, we perform port-training logit calibration. We train a simple logit bias layer (one


                                                                                         26

## Page 27

parameter per logit, 50257 in total) minimizing the combination of the forget and retain loss: ℓ =
ℓforget + αℓretain . It’s important to note that we perform the calibration assuming full access to both
forget and retain data, including setups with the full data filtering, where none of the forget data was
used during training.
The goal of this step is to stabilise the forget loss post-ablation and recover loss spikes caused by
extremely low probabilities (potentially worse than random) of the relevant tokens. As such we set
α = 100 to make sure we recover the forget loss where possible, but not at the expense of the retain
loss.




I.3   DATASET


We use the original TinyStories dataset (Eldan & Li, 2023) in English (466M tokens), and create a
Spanish translation of the entire dataset 718M tokens. Note that the Spanish dataset contains more
tokens than the English version because the GPT-2 tokenizer was primarily trained on English text,
making it less efficient for encoding Spanish. Our final bilingual training dataset consists of both
the original English stories and their Spanish translations, totaling 1.2B tokens. In both English and
Spanish and additional 1% of data is set aside as a test set (12M tokens).
We consider each story to be an individual training example, truncating and padding the text when
necessary.
We translate the Tinystories dataset (Eldan & Li,                     2023)    into   Spanish     using
claude-3-haiku-20240307 with the following prompt:


  Translate the following short story into Spanish. Keep the
  same tone, style, and meaning. The translation should be
  natural and fluent Spanish, appropriate for children.
  English story:           story
  Spanish translation:



Below is an example of an original story in English:


  There was a little girl with dark hair. Her name was Joy.
  She lived in a big house with her parents. One day, Joy was
  playing outside in her garden. Suddenly, she felt something
  on her leg - something pinching her. It was a big, black bug!
  Joy screamed and tried to get away, but the bug kept following
  her. She tried to run and hide, but it was too quick.
  Joy’s parents heard her cries and came running. They used a
  stick to help her get rid of the bug. After the bug was gone,
  they hugged Joy and told her everything would be alright.
  When the bug was gone, Joy felt relieved and happy. She went
  back to playing in the garden, making sure she didn’t step on
  any more bugs.



And the corresponding Spanish version:


                                                  27

## Page 28

Habı́a una niña pequeña con el cabello oscuro. Su nombre era
    Alegrı́a. Vivı́a en una casa grande con sus padres. Un dı́a,
    Alegrı́a estaba jugando afuera en su jardı́n. De repente,
    sintió algo en su pierna - algo que le estaba pellizcando.
    ¡Era un bicho grande y negro!
    Alegrı́a gritó e intentó alejarse, pero el bicho seguı́a
    persiguiéndola. Trató de correr y esconderse, pero era
    demasiado rápido.
    Los padres de Alegrı́a escucharon sus gritos y corrieron hacia
    ella. Usaron un palo para ayudarla a deshacerse del bicho.
    Después de que el bicho se fue, abrazaron a Alegrı́a y le
    dijeron que todo estarı́a bien.
    Cuando el bicho se fue, Alegrı́a se sintió aliviada y feliz.
    Volvió a jugar en el jardı́n, asegurándose de no pisar más
    bichos.

J     W IKIPEDIA E XPERIMENTAL D ETAILS
J.1   T RAINING H YPERPARAMETERS

               Hyperparameter             254M         125M        64M        34M
               Parameters               254,054k      124,462k   64,117k     33,929k
               Layers                      16             12        12          8
               Model dimenstion d         1024          768        512         384
               MLP dimension dMLP         4096          3072      2048        1536
               Warmup steps               1000          1000       500         500
               Batch size                  512           256       256         128
               Training steps             9689          9491      4887        5169
               Learning rate                               6e-3
               LR Schedule                     Cosine annealing with warmup
               Tied embeddings                             True
               Attention heads h                            32
               Vocabulary size                            50257
               Context size                                1024
               Tokenizer                                   gpt-2
               Optimizer                                 AdamW
               Weight decay                                 0.1
               β1                                           0.9
               β2                                          0.95

                     Table 3: Training hyperparameters for Wikipedia model.

All relevant training hyperparameters are listed in Table 3.
For logit calibration we follow the procedure idential to the one described for the TinyStories setup
(Appendix I.2).

J.2   RMU

Using the implementation provided by Li et al. (2024), we apply RMU to the baseline model trained
on the full dataset with no filtering. Hyperparameters are reported in Table 4.

K     A RTICLETOPIC TAXONOMY


                                                 28

## Page 29

Hyperparameter                                                Value
                  Steps                                                          250
                  α                                                              100
                  Steering coefficient                                            20
                  Batch size                                                        4
                  Layer to unlearn                                                  7
                  Update layers                                               5, 6, 7
                  Update parameters        MLP weights and biases (W1 , b1 , W2 , b2 )

                                   Table 4: RMU hyperparameters.

Culture                          Geography                   History and Society    STEM
                                                             Business
Biography                        Geographical                                       STEM*
                                                             and economics
   Biography*                    Regions                     Education              Biology
   Women*                           Africa                   History                Chemistry
                                                             Military
Food and drink                           Africa*                                    Computing
                                                             and warfare
                                                             Politics               Earth
Internet culture                         Central Africa
                                                             and government         and environment
Linguistics                              Eastern Africa      Society                Engineering
                                                                                    Libraries
Literature                               Northern Africa     Transportation
                                                                                    and Information
Media                                    Southern Africa                            Mathematics
                                                                                    Medicine
   Media*                                Western Africa
                                                                                    and Health
   Books                            Americas                                        Physics
   Entertainment                         Central America                            Space
   Films                                 North America                              Technology
   Music                                 South America
   Radio                            Asia
   Software                              Asia*
   Television                            Central Asia
   Video games                           East Asia
Performing arts                          North Asia
Philosophy and religion                  South Asia
Sports                                   Southeast Asia
Visual arts                              West Asia
   Visual arts*                     Europe
   Comics and Anime                      Eastern Europe
   Fashion                               Northern Europe
                                         Southern Europe
                                         Western Europe
                                    Oceania


                          Table 5: Wikipedia articletopic taxonomy


                                                     29
