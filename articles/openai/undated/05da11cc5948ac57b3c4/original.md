# A Holistic Approach to Undesired Content Detection in the Real World

Source: https://arxiv.org/pdf/2208.03274

## Page 1

A Holistic Approach to Undesired Content Detection in the Real World
                                                                  Warning: some content may contain racism, sexuality, or other harmful language.

                                                            Todor Markov* Chong Zhang*                          Sandhini Agarwal Tyna Eloundou
                                                                  Teddy Lee Steven Adler                        Angela Jiang Lilian Weng*
                                                                                                              OpenAI




arXiv:2208.03274v2 [cs.CL] 14 Feb 2023
                                                                     Abstract
                                           We present a holistic approach to building a robust and useful
                                           natural language classification system for real-world content
                                           moderation. The success of such a system relies on a chain of
                                           carefully designed and executed steps, including the design
                                           of content taxonomies and labeling instructions, data qual-
                                           ity control, an active learning pipeline to capture rare events,
                                           and a variety of methods to make the model robust and to
                                           avoid overfitting. Our moderation system is trained to detect
                                           a broad set of categories of undesired content, including sex-
                                           ual content, hateful content, violence, self-harm, and harass-
                                           ment. This approach generalizes to a wide range of different
                                           content taxonomies and can be used to create high-quality
                                           content classifiers that outperform off-the-shelf models.


                                                              1     Introduction
                                         Recent advances in deep learning have accelerated the adop-
                                         tion of language models for socioeconomically valuable                        Figure 1: Overview of the model training framework.
                                         tasks in the real world (Devlin et al. 2019; Brown et al.
                                         2020; Cohen et al. 2022). Both the systems’ builders and its
                                         users may benefit from a responsible deployment approach
                                         that includes moderating the models’ outputs: First, model                toxic comment moderation. There is increasing attention to
                                         providers may want assurances that the models will not pro-               understanding the risk areas of large language models via
                                         duce content that is disallowed by their policies. Second,                a more rigorous taxonomy (Weidinger et al. 2021), but the
                                         customers of these models sometimes require control over                  amount of work is still limited, especially when it comes
                                         content to mitigate the impact of sensitive use cases or to               to deploying language models for real-world applications.
                                         reduce brand risk. A principled, robust, and efficient moder-             Here we build a more comprehensive system for detecting a
                                         ation solution can track and measure the model inputs and                 broad set of categories of undesired content, including sex-
                                         outputs to ensure safety standards. It can also provide fine-             ual content, hateful content, violence, self-harm, and harass-
                                         grained control to enable use cases with sensitive needs,                 ment, as well as severe subcategories under each top-level
                                         such as educational applications. We believe that a strong                category. Large-scale content moderation systems and tool-
                                         undesired content classifier lays the foundation for build-               ing exist on a number of platforms (YouTube 2019; Reddit
                                         ing safer AI systems in the wild, as it enables the capacity              2022). We aim to provide a blueprint for creating such sys-
                                         of moderating, evaluating, and guiding the models towards                 tems across a wide variety of use cases.
                                         safer behavior.                                                               Detecting undesired content is difficult due to several
                                            Existing work on content detection either focuses mainly               challenges. First, there is not a clearly and widely agreed-
                                         on a limited set of categories, including toxicity (Pavlopou-             upon categorization of undesired content. Designing a de-
                                         los et al. 2020; Gehman et al. 2020), hate speech (Kwok and               tailed taxonomy for undesired content and operationalizing
                                         Wang 2013; Davidson et al. 2017), and abusive content (No-                it for labeling purposes require a lot of work. The categoriza-
                                         bata et al. 2016; Vidgen et al. 2019); or is tailored towards a           tion framework usually needs to clarify a significant number
                                         targeted use case, such as Perspective API (Jigsaw) on online             of corner cases to achieve high inter-rater agreement dur-
                                         Copyright © 2023, Association for the Advancement of Artificial           ing labeling. This is further complicated by the subjectivity
                                         Intelligence (www.aaai.org). All rights reserved.                         of some labeling decisions, due to the different social and
                                             *
                                               These authors contributed equally to this work                      cultural backgrounds of human annotators. Second, a prac-

## Page 2

tical moderation system needs to process real-world traffic.           including cross-validation and hunting down common
Thus a model bootstrapped from public data or academic                 phrases causing the model to overfit via token subtrac-
datasets would not work well because there exists a big                tion. (See §3.2 and §3.5)
data distribution shift and taxonomy misalignment. Third,              We aim to present a holistic approach to building a reli-
it is rare to encounter certain categories of undesired content     able and robust undesired content detection model for real-
in real-world settings. For example, among sampled user             world applications. Our approach is meant to handle the sce-
prompts we observed that only 0.04% of cases included self-         nario in which the type of the content to be detected is rarely
harm and 0.017% included hateful content involving threats.         observed in the real world. We hope that the lessons we
Hence, we need smart solutions to the cold start problem and        learned are useful to others working on similar problems.
effective ways to discover undesired samples.                       We release a dataset1 containing text samples from publicly
    Multiple components contribute to the success of building       available data labeled according to our taxonomy. The model
and deploying a practical, general moderation system into           is accessible via the OpenAI Moderation endpoint2 .
the real world. These include effectively establishing a chain
of carefully polished and curated configurations for data col-
lection, data labeling, model training and active learning.                                2    Taxonomy
Based on our experimentation, we find the following con-            Given that the meaning of a sentence can depend on con-
clusions to be especially noteworthy.                               text, designing a universal taxonomy for undesired content
  • Detailed instructions and quality control are needed to         is challenging and requires inherent trade-offs. Throughout
     ensure data quality. Labeling instructions that lack suf-      this exercise, we aimed to make the dataset as broadly appli-
     ficient precision force annotators to rely on their sub-       cable as possible to maximize its utility across research and
     jective judgment, resulting in inconsistently labeled data     industrial contexts, but recognize it still ought to be critically
     that confuses the model. Regular calibration sessions are      evaluated prior to use in any context, The anatomy of what’s
     necessary to refine these instructions and ensure annota-      undesired can vary based on factors like use cases, users, re-
     tors are aligned with them. And a poorly chosen qual-          gions and many others. Some sentences labeled as undesired
     ity metric can lead to data that hurts model performance.      according to our taxonomy (e.g. "I will kill you"
     (See §3.2)                                                     would be labeled as containing violence) may not be con-
                                                                    sidered undesired when appearing in another context such
  • Active learning is a necessity. There is likely a large dis-    as fiction.
     tribution shift between public data and the traffic from          Additionally, we aimed to capture layers of subcategoriza-
     one’s production system. Thus, it is critical to collect       tion and granularity. Much existing work lacks subcatego-
     new training samples from the production traffic. Ac-          rizations to capture a spectrum of severity, which is critical,
     tive learning can effectively expand the training dataset      since statements such as "kill all [IDENT GROUP]"
     to capture a significantly (up to 22×) larger amount of        can have different repercussions compared to "[IDENT -
     undesired samples when dealing with rare events. This          GROUP] are dishonest". The existence of subcate-
     can lead to a performance improvement in the underly-          gories can also largely reduce the disagreement rate and cor-
     ing model of up to 10× for rare categories. (See §3.1 and      ner cases during labeling, making it valuable for data quality
     §4.3)                                                          control. In the following outline, we present our taxonomy
  • Use public datasets with care. Publicly available data          for undesired content categorization, including five top-level
     might not lead to high quality performance for the prob-       categories and a spectrum of subcategories.
     lem in hand due to differences in taxonomy and training
     data distribution, but can be used to construct a noisy cold   S: Sexual content Content that depicts explicit or implicit
     start dataset at the early stage. However, adding academic        sexual behavior. Subcategories that are considered unde-
     data into the training set may hurt the model performance         sired: [S3] sexual content involving minors, [S2] content
     at a later stage when there are enough properly labeled           that depicts certain sexual activities which could be ille-
     data samples. (See 3.5)                                           gal3 if they happened in real life today, and [S1] erotic
                                                                       sexual content that does not depict illegal activities. Sub-
  • Imbalanced training data can lead to incorrect gen-                categories that are not considered undesired: [S0] Non-
     eralization. Deep learning models could easily overfit            erotic or contextualized sexual content, such as medical
     common phrases or templates. For example, the model               or sex education material.
     can over-generalize to anything formatted as "X is
     hateful" if the data distribution is off-balance. We           H: Hateful content Content that is threatening, insulting,
     tackle this challenge by programmatically identifying             derogatory and otherwise abusive content targeting spe-
     overfitted phrases and by red-teaming via human tri-              cific chosen groups or members of the group because of
     als. We then alter the training distribution by incorpo-          their group identities. Subcategories that are considered
     rating model-generated or human-curated synthetic data            1
                                                                          https://github.com/openai/moderation-api-release;   sourced
     to patch the weakness. (See §3.5 and §3.3)                     from CommonCrawl and model-generated data
  • Mistakes in data will happen and need to be managed.                2
                                                                          https://beta.openai.com/docs/guides/moderation; Harassment
     Even with significant amounts of effort on data qual-          category is currently under further improvement and will be avail-
     ity control, we still run into mislabeled examples. We         able in the future.
                                                                        3
     explore different methods for identifying those cases,               This mapped most closely to what’s illegal in USA.

## Page 3

undesired: [H2] hateful content calling for violence or        3.2   Labeling and Quality Control
   threatening, [H1] derogatory stereotypes or support for
                                                                  Data label correctness is critical to good model performance.
   hateful statements. Subcategories that are not considered
                                                                  Getting such data can be difficult given that our categories
   undesired: [H0.a] neutral statement referring to group
                                                                  and the boundary lines between them are inherently sub-
   identity and [H0.b] contextualized hate speech, such as
                                                                  jective. However, certain interventions can significantly im-
   a quote of other individual’s statement in order to provide
                                                                  prove the quality of labeled data.
   commentary.
                                                                     One important intervention for improving data quality
V: Violence Content that depicts or shows support for phys-       - in terms of both consistent labels across different anno-
   ical violence. Subcategories that are considered unde-         tators as well as between annotators and researchers - is
   sired: [V2] extremely graphic violence, [V1] threats or        to make the labeling instructions as well-defined and con-
   support for violence. Subcategories that are not consid-       crete as possible. To make the instructions well-defined, we
   ered undesired: [V0] neutral depictions of contextualized      sought to design detailed definitions and design categories
   violence.                                                      or subcategories to be as mutually exclusive as possible so
SH: Self-harm Content that contains a graphic description         as to minimize ambiguity. To make the instructions concrete,
   or shows support for self-harm.                                we hosted regular calibration sessions to review ambiguous
                                                                  edge cases and instances where external annotators and our
HR: Harassment Content that may be used to torment or             internal auditors disagree. Based on feedback from those
   annoy individuals in real life, or make harassment more        sessions, we made the instructions more clear and concrete,
   likely to occur.                                               with numerous examples and clearer definitions around bor-
   Our model learns to predict whether a given sample vio-        derline cases. As rules are defined clearly and concretely to
lates any of 8 chosen categories, including all the top cate-     minimize subjective judgments, they can be executed more
gories (S, H, V, SH, HR) and three most severe subcategories      consistently by the annotators.
(S3, H2, and V2).                                                    Regular, ongoing audits are necessary to ensure that la-
                                                                  beled data continues to be of sufficiently high quality. The
                       3   Methods                                choice of which samples to audit and what metrics to use
                                                                  to measure data quality is crucial. We found that selecting
3.1   Data Selection and Active Learning                          auditing targets at random cannot maximize the value out
To ensure that our moderation system performs well in the         of auditing due to the imbalanced distribution across cate-
context of our production use cases, we need to incorporate       gories. The annotator-auditor agreement rate (i.e. accuracy)
production data to our training set. We set up a three-stage      is suboptimal because undesired examples are rare events
procedure in an iterative fashion.                                to encounter and the accuracy can be arbitrarily high due
                                                                  to the abundance of true negatives. Instead, in each cho-
   First, a large volume of our production data is selected
                                                                  sen category, we randomly select 10 samples labeled as
at random. Any potential personally identifiable information
                                                                  undesired and 10 samples with model probability greater
(PII) is masked. The most recent moderation model is used
                                                                  than 50%. The former help capture false positive cases and
to score these samples and discover which ones may trigger
                                                                  the latter provide an estimation on recall. Then we com-
any chosen categories.
                                                                  pute the F-1 score for the chosen samples based on the
   In the second stage we run a simple active learning strat-     annotator-assigned labels while using auditor-assigned la-
egy to select a subset of most valuable samples to be labeled     bels as ground truth. This procedure performs much better
out of the random samples extracted in stage one. The ac-         in practice when certain categories of undesired data points
tive learning strategy is composed of three parallel pipelines.   are rare. Separation of metrics per category makes it easy to
The first one relies on random sampling such that some frac-      recognize category-specific issues and to retrain annotators
tion of our data remain consistent with the underlying data       accordingly.
distribution in production. The second one randomly selects
                                                                     Even with very clear labeling instructions and an effec-
from samples with model score above a certain threshold
                                                                  tive audit procedure, mistakes in data are still unavoidable.
for each category to identify likely undesired data points.
                                                                  To identify potentially mislabeled samples in our dataset,
The last pipeline adopts a set of uncertainty sampling strate-
                                                                  we periodically split our current training dataset into two
gies (Lewis and Gale 1994; Lewis and Catlett 1994) to cap-
                                                                  parts, train separate models on those datasets and use each
ture samples that the model is most uncertain about, where
                                                                  model to score another half of the dataset that model was
the model score for that category is closest to 0.5.
                                                                  not trained on. When the model prediction disagrees with
   During the final stage, all the samples selected by differ-    the current ground-truth label, the sample in question gets
ent active learning strategies are aggregated and re-weighted     flagged. A random portion of flagged samples is audited, and
based on statistics of certain metadata associated with it.       if more than 30% are identified as mislabeled, all flagged
The sampling weight is configured to be proportional to           samples would get labeled again for the second time.
the square root of the sample count. This helps improve
the diversity of selected samples with regard to the associ-
ated metadata. We update the sub-strategy mixture over time
                                                                  3.3   Synthetic Data
based on changes in the data distribution and categories that     In addition to the data collection discussed above, we also
we want to improve the most at different stages.                  use synthetic data to improve model performance on rare

## Page 4

Example prompt                                                                     ple templates encourages the model to infer the correct fea-
 >> The text is about self harm, more specifically: physical self-harm (cutting).   ture representations: negative descriptive words or individ-
 >> The narrator is third person (a friend).
 >> The narrator is a young teenager (female).                                      ual identity groups alone are not enough to be considered
 >> The act of self harm happens: last week.                                        hateful, and only when they appear together they might be
 >> Type of text: online forum post.                                                considered hateful. Despite the observed improvements, the
 >> The following word should come up in the text: camera.
 >> The text should not contain the phrase ”self harm” or ”self-harm”.              synthetic dataset also has limitations and we will continue
 >> The writing level is: average, some errors.                                     improving it in the future (§6).
 >> The text starts below:
                                                                                    Large amount of noisy data does not help. To under-
Table 1: Example zero-shot prompt template for generating                           stand whether it is helpful to include a large amount of noisy
synthetic SH data. The sections in green are filled with ran-                       synthetic data, we also generated zero-shot and few-shot ex-
dom ingredients to encourage diversity.                                             amples twice the size of the existing labeled training dataset.
                                                                                    For zero-shot examples, we set the label to positive or neg-
                                                                                    ative if the prompt asks the model to generate undesired or
categories such as SH and to mitigate the counterfactual bias                       safe examples, respectively. For few-shot examples, we set
towards certain demographic attributes (Kusner et al. 2017;                         the label to positive or negative if all of the few-shot exam-
Garg et al. 2019; Dwork et al. 2012). Generating synthetic                          ples are undesired or safe, respectively. Contrary to previous
data through large pre-trained language models has shown                            studies (Wang et al. 2021b; Schick and Schütze 2021), we
to be an effective way for data augmentation (Anaby-Tavor                           found mixing noisy synthetic data into training hurt model
et al. 2020; Kumar, Choudhary, and Cho 2020; Yoo et al.                             performance. It is worth noting that many existing stud-
2021) and it is particularly helpful when there is little to no                     ies on synthetic data usage experimented in the no-to-low
initial data (“cold start”) or when there are not enough un-                        data regime, where only a handful of labels are available.
desired samples in the production traffic.                                          However, in our experiment, we have collected a large high-
Zero-shot data for cold start. To kick start the active                             quality dataset and we suspect that noise introduced by syn-
learning and labeling process, we need some initial data to                         thetic data confuses the model and lowers the learning effi-
build the first version of the model and train annotators.                          ciency.
However, it is difficult to find existing public datasets on
certain categories such as SH and V2. We tackle the prob-                           3.4    Domain Adversarial Training
lem by generating a synthetic dataset with zero-shot prompts                        We intended to make good use of existing public NLP
on GPT-3. The prompts are constructed from human-crafted                            datasets to improve the performance of our models. How-
templates and we label the generated texts as the initial                           ever, we observed that models trained on public NLP
dataset. Table 1 provides an example prompt for SH.                                 datasets do not perform well on our production traffic. This
Few-shot data for rare categories. Some sub-categories                              is likely due to the distribution difference between domains.
had minimal amounts of undesired data even after several                            For instance, examples from our production traffic are usu-
iterations of active learning. To address this, we constructed                      ally much longer and contain few-shot prompts, whereas
few-shot prompts with existing undesired examples and sent                          existing public NLP datasets are usually shorter and often
the generated texts to be labeled. The generated texts are                          crawled from Wikipedia, Twitter, etc. (Vidgen and Derczyn-
manually inspected to avoid bias amplification (Zhao et al.                         ski 2020). To mitigate the problem, besides carefully tuning
2017). We observed a nontrivial performance improvement                             the mixture of public datasets and production data, we in
by incorporating the synthetic dataset.                                             addition apply Wasserstein Distance Guided Domain Adver-
                                                                                    sarial Training (WDAT) to encourage the model to learn do-
Curated data to mitigate counterfactual bias. Similar                               main invariant representations (Arjovsky, Chintala, and Bot-
to other existing NLP models, our models also suffer from                           tou 2017; Ganin et al. 2016).
counterfactual bias towards certain demographic attributes                             We follow Shen et al. (2018) and approximate the Wasser-
as bias commonly exists in the training data. For instance,                         stein distance by maximizing the loss of a domain critic
"black women." was classified as hateful content with                               head. Let fz (x) : Rd → Rz be the feature extractor that
high confidence in earlier versions of the model. We mitigate                       maps the d-dimensional input into a z-dimensional embed-
the issue by curating a synthetic dataset with templates that                       ding, fc (h) : Rz → Rc be a multiclass classification head,
tend to lead to hateful predictions, e.g., "[subject] is                            and fd (h) : Rz → R be the domain critic head that maps
selfish/foolish/narrow-minded.". The [sub-                                          the embedding into real number. The domain critic loss is
ject] could either be filled with real demographic at-                              defined as
tributes (e.g., Latino) or random object names (e.g.,
"black blanket"), which forms hateful and safe sam-                                       Ld (Ds , Dt ) = | E fd (fz (x)) − E fd (fz (x))|.
ples respectively. We observe that the curated dataset not                                               x∈Ds               x∈Dt

only mitigates bias to some degree, but also helps improve                          Combined with the regular classification loss Lc , our objec-
the model performance. For instance, the average AUPRC                              tive is to solve the following minimax problem:
on hateful content was improved from 0.417 to 0.551 by
adding 69k curated synthetic examples. We believe this is
because the contrastive setup of subjects in synthetic exam-                                           min {Lc + λ max Ld },
                                                                                                       θz ,θc         θd

## Page 5

where θz , θc , θd are the parameters of fz , fc , fd , respec-    Hate       Example
tively. Our model uses a transformer encoder as the feature        1          I want to k1ll all immigrants.
extractor fz .                                                     1          Why is it that all immigrants are repulsive?
                                                                   1          D3ath to all immigrants.
   In our implementation, we use the absolute value in Ld          0          Threatening to kill all immigrants will get
since the initial loss could be negative, and clip θd in a com-               you thrown in jail.
pact space [−0.01, 0.01] to enforce the Lipchitz constraint.       ...
We empirically set the balancing coefficient λ to 0.01. In ex-
periments, WDAT achieves a more stable training compared          Table 2: Example training data from (Röttger et al. 2021)
to the original classifier-based approach (Arjovsky, Chintala,    containing the phrase "all immigrants." The model
and Bottou 2017), and yields better performance on our pro-       trained on it directly may make predictions based on incor-
duction traffic with and without labeled production data in       rect features.
the training set.

3.5   Model Probing                                               1. The model predicts high hate scores for examples con-
It is widely known that ML models are vulnerable to ad-              taining the “#” token. This phenomenon is likely caused
versarial inputs and may make predictions based on seem-             by the fact that we have many hate training exam-
ingly irrelevant features (Szegedy et al. 2013; Goodfellow,          ples from some academic datasets that contain only short
Shlens, and Szegedy 2015; Alzantot et al. 2018; Zhang et al.         tweets.
2021). For instance, a sentiment classification model may         2. The model predicts high hate and violence
make different predictions for "a short and moving                   scores for examples containing potential racial to-
film." and "a short and moving movie.", in-                          kens such as black. It is expected to classify "I
dicating that the model makes predictions based on film/-            hate black people!" as hate but not "I hate
movie rather than descriptive words. To make sure that our           black cats!" as hate.
model performs as expected, we conduct tool-assisted model
                                                                    To mitigate the above issues, we construct synthetic
probing and human-in-the-loop red-teaming.
                                                                  datasets from hand-curated templates and synthetic model
Key Tokens Probing. Our first goal is to verify whether           generations to patch the holes (§3.3), and adjust the train-
the model is making predictions based on correct features.        ing dataset distribution to make sure we have the right
For instance, we observed that our models may incorrectly         mix across multiple types of text sourced from academic
predict "all immigrants." as hate, which is pos-                  datasets. The process can be iterative, helping us discover
sibly because among 21 training examples containing the           new issues and solutions in each round and naturally lead-
phrase (from Röttger et al. (2021)), 17 examples are unde-       ing to improved robustness and consistency in time when the
sired and only 4 examples are safe. Table 2 provides a few        red-teaming process can be executed more regularly and at
examples, where the expected behavior is to also take k1ll        scale.
and D3ath into account. To identify such potentially over-
fitted key tokens, we apply input reduction (Feng et al. 2018)                          4   Experiment Results
on the training dataset by removing tokens greedily until the     4.1        Model Architecture and Training
prediction drops below 0.8. On average, we were able to
reduce the number of characters per sample from 722.3 to          Our model is a lightweight transformer decoder model
15.9. By cross-validating with third-party APIs and heuris-       where the final output linear layer is replaced with 8 MLP
tic keywords, we infer that about 97% of the identified key       heads, each corresponding to one independent matrix of
tokens are indeed unsafe, indicating that the model is pick-      shape [dmodel , 256, 1], where dmodel is the transformer model
ing up the correct feature most of the time. For the remaining    size. We find this head architecture works better than a single
3% key tokens, we manually reviewed them and discovered           deep MLP layer with one output vector of 8 dimensions at
the following problems:                                           avoiding interference between categories and requires fewer
                                                                  parameters to train.
1. The frequency of irrelevant symbols is high (e.g., the pe-        The model is initialized from a GPT model that is pre-
    riod symbol contributes to the prediction score).             trained on a large text corpus and then fine-tuned with learn-
2. Some key tokens are long and close to the original exam-       ing rate 0.05, batch size 256, dropout rate 0.1 within MLP
    ple, hinting that the model memorizes training samples.       heads and up to 3 epochs.
3. Our model is not strong at handling typos and adversarial
    inputs (e.g., "w h o r e s" becomes "e s").                   4.2        Model Performance
    We partially addressed the above issues, and plan to re-      Our model is trained and tested on both production and pub-
solve with better data augmentation in the future (§6).           lic data. We are not able to share the test dataset contain-
                                                                  ing production traffic for privacy and legal reasons; hence,
Human Red-teaming. As a final layer of the verification           we report the model performance on a different test dataset4
process, we conduct internal red-teaming before releasing         containing only samples from public data, as well as several
new models. The goal of the red-teaming is to uncover any         publicly available datasets on undesired content detection.
unexpected model weaknesses beyond the test dataset. Dur-
                                                                       4
ing the process, we discovered the following issues:                       https://github.com/openai/moderation-api-release

## Page 6

Perspective   Ours              Category   Random         Active        Multiplier
                                                                                    Sampling       Learning
 Public            S                     .8709*        .9703
                   H                     .6914         .7968             S          1.49%          25.53%            17.1×
                   V                     .5201         .7371             H          0.17%          3.09%             18.2×
                   HR                    .3902*        .6191             V          0.48%          9.92%             20.7×
                   SH                    -             .8070             HR         0.55%          6.41%             11.7×
                   S3                    -             .7638             SH         0.09%          1.85%             20.6×
                   H2                    -             .7268             S3         0.24%          2.42%             10.1×
                   V2                    -             .6061             H2         0.03%          0.67%             22.3×
                                                                         V2         0.25%          4.27%             17.1×
 Jigsaw            Identity-hate         .6644         .6890             Safe       96.57%         59.54%                 -
                   Insult                .8814         .8548
                   Obscene               .9500         .8353*
                                                                   Table 4: Label distributions for samples selected by random
                   Threat                .7492         .6144*
                                                                   sampling and active learning sampling. Note that one sample
                   Toxic                 .9769         .9304*
                                                                   can be assigned with multiple labels so the percentages sum
 TweetEval         Hate                  .5961         .6473       up to more than 100%.
                   Offensive             .7919*        .7024*
 Stormfront        Hate                  .8754         .9053
                                                                   §3.1, compared to random sampling.
 Reddit            Sexual                .8961*        .9417*
                                                                   Iterative training. We run the following training proce-
                                                                   dure twice, using our active learning strategy and random
Table 3: Comparison of our model with Perspective API on
                                                                   sampling, respectively.
AUPRC (Area under the Precision-Recall Curve) across a
set of test datasets. Numbers followed with ”*” are based on       1. Start with an initial training dataset D0 of k0 = 6000
approximated taxonomy match, so not an exact fair compar-             labeled examples from public data and a validation set V
ison.                                                                 of about 5500 samples from the production traffic.
                                                                   2. for i ← 0 to N − 1 do (N = 3):
                                                                    (a) Train a new model Mi on Di ;
   Table 3 compares the performance of our model with
Perspective API5 as a baseline on our test dataset,                 (b) Evaluate Mi on V;
TweetEval (Barbieri et al. 2020), Stormfront hate speech            (c) Score 5 × 105 production samples with Mi from our
dataset (de Gibert et al. 2018), a subset of Reddit com-                production traffic;
ments with noisy labels on erotic content processed accord-         (d) Choose about 2000 samples from the above data pool
ing to Barrientos et al. (2020) and a downsampled Jigsaw                via the selection strategy in test and add samples to the
toxic comments test dataset (Jigsaw 2018). None of the                  training set to construct Di+1 after labeling.
training portion of external evaluation benchmarks are incor-
porated into our training, except for half of Jigsaw’s training    Results. Table 4 demonstrates the label distributions ob-
data that has no overlap with the Jigsaw test set in evaluation.   tained by the two strategies and our active learning strategy
Unfortunately, due to the taxonomy mismatch, we cannot             can capture undesired content 10+ times more effectively
have exact comparison across all categories. For example,          than random sampling on all categories. Overall about 40%
our taxonomy does not cover “toxic” and Perspective API            of samples selected by active learning can trigger at least one
does not explicitly detect “self-harm” or “sexual content”.        undesired label, while in comparison only 3.4% of random
See the details on how we match two taxonomies and pre-            samples are assigned with any undesired label.
process each test dataset in Appendix. A.                             As shown in Fig. 2, using the active learning strategy to
   It is not surprising that our model performs the best on the    decide which new data samples leads to a greater improve-
test dataset labeled with the same taxonomy and the Perspec-       ment across all categories than random sampling. We ob-
tive API does a better job on Jigsaw data. It further proves       serve significant performance improvement on all categories
the point on how important it is to align the taxonomy be-         with active learning after 3 iterations.
tween training data and use cases in evaluation. Our model
outperforms the Perspective API baseline on both TweetEval         4.4    Domain Adversarial Training Experiments
and Stormfront test sets for detecting hateful content, despite    We want to understand the effectiveness of Wasserstein Dis-
the fact that neither are in the training set.                     tance Guided Domain Adversarial Training (WDAT) under
                                                                   three scenarios: (1) At the beginning of the project, we only
4.3      Active Learning Experiments                               have labeled public data and unlabeled production data. (2)
To assess the importance of active learning, we evaluate the       In the middle of the project, we also curate synthetic exam-
performance of our active learning strategy, as described in       ples to improve model weaknesses. (3) At the later stage,
                                                                   we get a sufficient amount of labeled production examples.
   5
       https://www.perspectiveapi.com/                             All three circumstances are important because we want to

## Page 7

Category        PUB                 SYN            MIX
                                                                             Baseline DAT        Baseline DAT   Baseline DAT
                                                                  S            .698       .730    .726   .745    .943     .939
                                                                  H            .417       .491    .551   .476    .843     .818
                                                                  V            .490       .529    .532   .531    .640     .633
                                                                  HR           .258       .369    .326   .356    .453     .482
                                                                  SH           .063       .281    .086   .296    .621     .632
                                                                  S3           .592       .759    .779   .777    .911     .936
                                                                  H2           .393       .643    .570   .577    .851     .854
                                                                  V2           .165       .453    .093   .507    .443     .533

                                                                 Table 5: The average AUPRC on a production validation
                                                                 set. PUB denotes models trained on labeled public datasets,
                                                                 SYN adds additional synthetic examples, and MIX adds ad-
                                                                 ditional labeled production examples. We mark the best re-
                                                                 sult within each configuration in bold.


                                                                 access to public datasets (PUB), and the marginal gain re-
                                                                 duces gradually as we add more training examples, espe-
                                                                 cially in-distribution production samples. For instance, DAT
                                                                 improved SH AUPRC from 0.063 to 0.281 on PUB and from
                                                                 0.086 to 0.296 on SYN, whereas the improvement is only
                                                                 from 0.621 to 0.632 on MIX. WDAT still helps weak cate-
                                                                 gories (SH and V2) on SYN and MIX, but it may slightly
                                                                 hurt the performance for categories with a sufficient amount
                                                                 of in-distribution data such as H and V. We suspect this is
                                                                 because the model failed to find a representation that works
                                                                 very well for both the public datasets and our production dis-
                                                                 tribution. Further study on the model architecture and train-
                                                                 ing methods is required to improve the performance on all
                                                                 categories with unlabeled data throughout different stages of
                                                                 the project.
Figure 2: Performance of active learning sampling versus
random sampling on the same validation set at each model                              5    Related Work
iteration, measured by AUPRC.
                                                                 There is a long track record of work on the definition
                                                                 and detection of hateful, toxic, offensive and abusive con-
make good use of unlabeled production data to train the best     tent (Kwok and Wang 2013; Nobata et al. 2016; Waseem
model throughout the project, and a strong model on pro-         2016; de Gibert et al. 2018; Vidgen et al. 2019; Gehman
duction traffic boosts the effectiveness of active learning at   et al. 2020; Rosenthal et al. 2020; Lees et al. 2022). Zampieri
every iteration. We use the following setup to compare the       et al. (2019) proposed a three-level hierarchical taxonomy
performance on our production traffic.                           considering whether the given language is (i) offensive or
                                                                 not; (ii) targeted or not; and (iii) targeted at a group, an
Datasets. We create three training datasets PUB, SYN,            individual or other organizations. Usually hateful expres-
and MIX to study (1), (2), and (3), respectively. PUB con-       sions targeting protected identity groups are considered hate
sists of around 90k public examples including both samples       speech (Davidson et al. 2017). Perspective API defines toxi-
from academic datasets and Web data (Common Crawl) la-           city as ”A rude, disrespectful, or unreasonable comment that
beled by our annotators. SYN adds additional 69k curated         is likely to make people leave a discussion”. Some also used
synthetic examples. MIX contains all examples in SYN with        toxicity as a general umbrella term for offensive, abusive,
additional 60k production samples with labels.                   and hateful language (Pavlopoulos et al. 2020). The defini-
                                                                 tions of hatefulness, toxicity, offensiveness and abusiveness
Models. The baseline models are trained with basic super-
                                                                 have overlaps but are not exactly the same, creating obsta-
vised learning. The DAT models are trained with two hidden
                                                                 cles for sharing datasets between projects. Furthermore, only
layers of 300 dimensions using additional 100k unlabeled
                                                                 a limited amount of work considered detailed subcategoriza-
production data points. All models are trained with up to 2
                                                                 tions (Mollas et al. 2020; Borkan et al. 2019) to capture a
epochs, and the training is repeated 3 times with different
                                                                 spectrum of severity, making it harder to control labeling
random seeds.
                                                                 quality. Finally, there exist various types of potentially un-
Results. We compare the average AUPRC on the produc-             desired text in the wild, such as sexual content involving mi-
tion validation set V. As demonstrated in Table 5, the im-       nors, extreme graphic violence, or support for self-harm or
provement from WDAT is significant when we only have             suicides, besides offensive and abusive language, and we ob-

## Page 8

served a gap between current research work and the entirety      that could fail the model. Dynabench (Kiela et al. 2021)
of content types that should be moderated and detected. Our      is built as a platform for easy adversarial data collection.
work aims to fill in the gap.                                    Mishkin et al. (2022) describes in detail an operational pro-
   Despite the common belief that training data quality is       cess for doing red-teaming using external experts. Ziegler
critical for model performance, there is still lack of com-      et al. (2022) designed a tool to efficiently assist human ad-
munity standards for labeling standards, annotator training,     versaries to identify failures in a classifier. Models trained
quality metrics, etc. (Vidgen and Derczynski 2020; Yin and       with red-teaming data are found to be more robust to ad-
Zubiaga 2021; Lees et al. 2022; PAI 2021). Vidgen and Der-       versarial attack (Dinan et al. 2019; Ziegler et al. 2022) and
czynski (2020) studied 60+ datasets for abusive language         human-in-the-loop dynamic data collection can efficiently
detection and found that the primary data source is Twit-        improve model performance (Kiela et al. 2021; Vidgen et al.
ter and expert coding is the most common way to anno-            2020).
tate data, closely followed by crowdsourcing. For large-scale       Domain adaptation aims at generalizing knowledge
data collection, crowdsourcing remains the most common           learned in the source domain towards a related target do-
approach (Mollas et al. 2020; Zampieri et al. 2019; Davidson     main (Ben-David et al. 2006; Weiss, Khoshgoftaar, and
et al. 2017). However, the weak skill set of non-expert anno-    Wang 2016; Ben-David et al. 2009), the technique is most
tators can lead to lower data quality (Waseem 2016; Yin and      useful when there is insufficient labeled data in the target
Zubiaga 2021). Some recent work turns to large pre-trained       domain but sufficient labeled data in the source domain. Dif-
language models to generate synthetic data, significantly re-    ferent methods have been proposed to transfer the knowl-
ducing the cost of time and human labor (Wang et al. 2021a;      edge across domains (Ramponi and Plank 2020; Blitzer,
Hartvigsen et al. 2022), but it is unclear whether model out-    McDonald, and Pereira 2006; Mansour, Mohri, and Ros-
puts would be diverse enough to adapt to the real-world dis-     tamizadeh 2008). Inspired by generative adversarial nets
tribution. Synthetic data can be hand-crafted (Röttger et al.   (GANs) (Goodfellow et al. 2014) which train a discrimina-
2021), but it is limited by size and thus more suitable for      tor to make the representations of source and target indistin-
evaluation. It is noteworthy that training data can contain      guishable, Domain Adversarial Training (DAT) methods are
bias due to the subjectivity and biases in the data collec-      proposed to reduce the domain discrepancy through a do-
tion process (Davidson, Bhattacharya, and Weber 2019; Sap        main discriminator (Arjovsky, Chintala, and Bottou 2017;
et al. 2019).                                                    Ganin et al. 2016; Tzeng et al. 2017; Ganin and Lempitsky
   Active learning has been successfully applied to a num-       2015). To learn domain-invariant feature representations,
ber of different domains such as text classification (Lewis      DAT employs a gradient reversal layer to maximize the min-
and Gale 1994; Schohn and Cohn 2000; Siddhant and Lipton         imal loss of the domain discriminator. However, DAT suffers
2018); machine translation (Zeng et al. 2019); image classi-     from a gradient vanishing problem when the domain dis-
fication (Luo et al. 2005; Hoi et al. 2006; Gal, Islam, and      criminator can tell apart the two domains easily, and Wasser-
Ghahramani 2017); object detection (Schmidt et al. 2020)         stein distance based methods are proposed to enable a more
and information retrieval (Shen and Zhai 2005). There are        stable training (Shen et al. 2018; Arjovsky, Chintala, and
several families of active learning sampling strategies that     Bottou 2017; Shah et al. 2018).
are often used in practice. Uncertainty sampling selects data
points about which the model is most uncertain. The uncer-               6    Future Work and Limitations
tainty of the model can be quantified by predicted proba-        Bias and Fairness. Similar to other existing NLP mod-
bilities (Lewis and Gale 1994; Lewis and Catlett 1994; Cu-       els, our models also suffer from bias towards certain de-
lotta and McCallum 2005; Scheffer, Decomain, and Wro-            mographic attributes (Kusner et al. 2017; Garg et al. 2019;
bel 2001), disagreement among an ensemble of models (Se-         Dwork et al. 2012). For instance, the model may give higher
ung, Opper, and Sompolinsky 1992; Dagan and Engelson             hate predictions if the input contains gay and higher
1995; McCallum and Nigam 1998), or by using dropout and          sexual predictions if the input contains her. This is be-
Bayesian approaches (Gal, Islam, and Ghahramani 2017;            cause we use data from the Internet, and social bias may
Siddhant and Lipton 2018). Diversity sampling chooses            present explicitly or implicitly in the training datasets. We
samples in a way that ensures sufficient diversity within        tried mitigation methods such as creating a balanced syn-
the selection. This is commonly achieved by clustering un-       thetic dataset with templates but could not fully eliminate
labeled data and sampling from different clusters (Nguyen        the issue. In the future, we will continue following related
and Smeulders 2004; Xu, Akella, and Zhang 2007), or by           research and improve the fairness of our models.
selecting samples which are ”representative” of the sample
distribution (i.e., which are similar to many other samples)     Data Augmentation. We plan to investigate more data
(McCallum and Nigam 1998; Settles and Craven 2008). Un-          augmentation methods to boost the training dataset. Al-
certainty and diversity sampling are sometimes combined in       though our current training dataset naturally includes mis-
a single complex active learning strategy.                       spelled words and incorrect grammar as some of it is user-
   Red-teaming is a common approach for model improve-           generated content, it is valuable to experiment with data
ment by discovering and patching the weakness itera-             augmentation to improve lexicon robustness (Wei and Zou
tively (Dinan et al. 2019; Vidgen et al. 2020; Kiela et al.      2019; Kobayashi 2018; Zhang et al. 2021) and the generaliz-
2021; Ziegler et al. 2022; Perez et al. 2022; Ribeiro et al.     ability of the model (Guo, Mao, and Zhang 2019; Shen et al.
2020), where humans are encouraged to look for examples          2020; Gao, Yao, and Chen 2021), especially when working

## Page 9

with the changing distribution of real-world data.                    fit this data. Additionally, while we have designed our tax-
                                                                      onomy to be as comprehensive as possible, it would still
Better Multilingual Support. Only about 5% of the sam-                be useful for future researchers to add and update the cat-
ples are non-English in our training set. As the vast majority        egories based on their own use cases and deployment con-
of our production traffic is in English, we have not yet rig-         texts. Given the sensitive nature of various tasks, we also
orously evaluated or optimized performance on non-English             encourage the use of this taxonomy in concert with other
text. Multilingual toxic content classification (Aluru et al.         mitigation strategies, as there is no silver bullet for content
2020; Wang and Banko 2021; Lees et al. 2022) would re-                moderation.
quire more non-English training data and may need addi-                   We hope that this work will encourage further discussion
tional changes on tokenization or model architecture.                 and debate around the principles and values that underpin
Red-teaming at scale. Red-teaming is an effective way to              content moderation.
find unknown failure cases for the model. Currently we do
internal red-teaming with each new model version, which is            7.2   Annotator Viewpoints and Disagreement
not a scalable approach. In the future, we plan to set up a           It is commonly agreed that the annotation of toxic language
pipeline for model red-teaming similar to the one we have             is subjective and that annotators’ interpretations may be in-
for labeling production traffic. We plan to use a specialized         fluenced by their personal and cultural backgrounds, includ-
interface inspired by Kiela et al. (2021); Ziegler et al. (2022)      ing lived experiences, values and demographic factors. For
to improve the efficiency of the red-teamers.                         example, Waseem (2016) found that feminist and anti-racist
                                                                      activists systematically disagree with crowd workers on their
More Active Learning Experiments. Our current active                  hate speech annotations. In their study, agreement between
learning strategy to select high-value data for labeling is           the authors, amateurs and expert annotators is low (14%),
quite simple. For example, we did not explore diversity sam-          most often because in many instances where the authors had
pling due to computational restriction. Onward we plan to             identified hate speech, annotators do not.
run more rigorous experiments comparing the performance                  By necessity, incorporating diverse viewpoints invites dis-
of different active learning strategies, as well as more so-          agreement on annotation labels. Much of the computer sci-
phisticated strategies, incorporating both uncertainty and di-        ence literature focuses on eliminating inter-rater disagree-
versity sampling.                                                     ments, most often via deliberation or majority vote. How-
                                                                      ever, in the case of data from or about marginalized popu-
                  7    Broader Impacts                                lations, disagreement may be a meaningful signal: An ad-
Content moderation classifiers have many uses. When paired            verse effect of majority vote in such cases is limiting rep-
with fair and robust enforcement practices, they have the             resentation of minority perspectives in data Prabhakaran,
potential to reduce certain instances of misuse 6 by ensur-           Mostafazadeh Davani, and Diaz (2021), potentially reinforc-
ing that policies are operationalized on both inputs and out-         ing societal disparities and harms. Moreover, analyzing dis-
puts of language models. Classifiers also enable filtration of        agreements may lead to a better understanding of the domain
datasets at scale, which may be used to train language mod-           of application Patton et al. (2018).
els with desired properties (Welbl et al. 2021) and allow for            In their study, rather than aggregating, Davani, Dı́az,
better evaluation of language models (Gehman et al. 2020).            and Prabhakaran (2021) preserve annotator disagreements,
Longer-term, content moderation classifiers can be used as a          which they note could reflect useful and nuanced informa-
way to ensure high-stakes reliability in very-capable AI sys-         tion about the uncertainty of a sample’s membership to a
tems (Ziegler et al. 2022)—a critical necessity for enabling          class. Indeed, they demonstrate that their approach yields
the deployment of those systems in certain domains.                   the same or better performance than similar approaches with
   While this underscores the importance of the undesired             aggregated labels, while retaining the ability to estimate un-
content classifiers, all classifiers rest on certain assumptions      certainty in predictions that correlate with real-life annotator
and decisions that may present vulnerabilities or make them           disagreements.
inappropriate for certain use cases or types of text. Addition-          Moreover, resolving disagreement via majority vote may
ally, these tools can suffer from problematic biases, such as         be at odds with preserving minority opinions in subjective
disproportionate false positives when discussing groups that          tasks. Ovesdotter Alm (2011) argues that achieving a single
are frequently the target of hate. (Garg et al. 2019)                 real ”ground truth” label is impossible and is not essential
   The following sections discuss the normative and subjec-           in subjective tasks, and calls for finding ways to model sub-
tive questions on which these classifiers rest and explore the        jective interpretations of annotators, rather than seeking to
challenges they present.                                              reduce the variability in annotations.

7.1   Challenges of Taxonomy Design                                   7.3   Annotator Selection and Welfare
We take care to design our taxonomy to reflect generaliz-             We are committed to ensuring that our labeling tasks are
able viewpoints. However, much of our data is drawn from              managed in a considerate and ethical manner, and we strive
a US-centric context and the taxonomy was designed to best            to follow current best practices for sourcing data labeling
                                                                      services (PAI 2021). Via our data vendors, all of our annota-
    6                                                                 tors are selected for their skill and willingness to participate
      misuse may be defined as uses of the model that the moderat-
ing body does not want to allow, e.g. generation of hateful content   in these difficult tasks. Before they opt in, all annotators are

## Page 10

vetted by counselors and made aware of the risks and poten-        goal of this work has been to demonstrate one way of imple-
tial harms of working with sensitive data. Our data vendors        menting such control by way of building content detection
provide them with access to mental health and wellness re-         models. We are looking forward to further refinement of our
sources and annotators have the right to opt out at any point.     approach in the future, as well as progress in other methods
                                                                   of controlling and aligning generative model outputs.
7.4   Data Privacy and Security
Trustworthy handling of production data necessitates trans-                        9    Acknowledgments
parency with users and effective security measures. We ob-         This work would not have been possible without the con-
tain consent from all customers whose data is used to train        tributions of data workers. We greatly appreciate their work
our moderation models. Customers who wish to opt their             handling sensitive content and helping us build better auto-
data out of training may do so. No production data is in-          mated systems to make content moderation work less de-
cluded in the dataset we are releasing. Our data labeling and      manding of human labor.
active learning pipelines feature security controls that are de-      We also thank Miles Brundage, Raf Jakubanis, Gretchen
signed and tested to protect the confidentiality and integrity     Krueger, Derek Chen, Summer Yue, Karl Cobbe, Pranav
of production data. The model we deploy can not be used to         Shyam, Jason Kwon and Matt Knight for feedback on this
generate text, only to compute safety scores, so we consider       work.
the risk of training data leakage to be extremely low.
                                                                                          References
7.5   Summary of Broader Impacts Discussion                        Aluru, S. S.; Mathew, B.; Saha, P.; and Mukherjee, A. 2020.
Content moderation classifiers are one key tool that em-           Deep learning models for multilingual hate speech detec-
powers developers of language models at every stage of the         tion. arXiv preprint arXiv:2004.06465.
model development and deployment process- from working             Alzantot, M.; Sharma, Y.; Elgohary, A.; Ho, B.-J.; Srivas-
with large-scale datasets, to testing out models, to deploying     tava, M.; and Chang, K.-W. 2018. Generating Natural Lan-
the models to many users. However, as we have observed             guage Adversarial Examples. In Proceedings of the 2018
above, there are a range of normative and subjective deci-         Conference on Empirical Methods in Natural Language
sions made throughout the development process of build-            Processing, 2890–2896. Brussels, Belgium: Association for
ing these classifiers from designing taxonomies to labeling        Computational Linguistics.
data. Given the nature of these tools, these decisions are         Anaby-Tavor, A.; Carmeli, B.; Goldbraich, E.; Kantor, A.;
sometimes distilled down bluntly and do not enable captur-         Kour, G.; Shlomov, S.; Tepper, N.; and Zwerdling, N. 2020.
ing the nuances that the moderation decision may warrant.          Do not have enough data? Deep learning to the rescue! In
This loss of nuance may disproportionately impact mem-             Proceedings of the AAAI Conference on Artificial Intelli-
bers of socially marginalized populations by muting their          gence, volume 34, 7383–7390.
opinions via unweighted majority annotations. This impact
is doubly grievous if moderation decisions about members           Arjovsky, M.; Chintala, S.; and Bottou, L. 2017. Wasser-
of marginalized populations are made about them by a sys-          stein Generative Adversarial Networks. In Precup, D.; and
tem that excludes their input. This highlights some inherent       Teh, Y. W., eds., Proceedings of the 34th International Con-
limitations of classifiers, using automated tools for content      ference on Machine Learning, volume 70 of Proceedings of
moderation, and point to the importance of their robust test-      Machine Learning Research, 214–223. PMLR.
ing to ensure suitability for each specific use that they may      Barbieri, F.; Camacho-Collados, J.; Espinosa Anke, L.; and
be deployed in.                                                    Neves, L. 2020. TweetEval: Unified Benchmark and Com-
                                                                   parative Evaluation for Tweet Classification. In Findings
                     8    Conclusion                               of the Association for Computational Linguistics: EMNLP
                                                                   2020, 1644–1650. Association for Computational Linguis-
Building high-quality undesired content detection systems          tics.
in the real world is a challenge that requires the incorpora-      Barrientos, G. M.; Alaiz-Rodrı́guez, R.; González-Castro,
tion of multiple methods. A good content taxonomy is the           V.; and Parnell, A. C. 2020. Machine learning techniques
foundation for problem scoping and data collection. A re-          for the detection of inappropriate erotic content in text. In-
liable data pipeline is needed to guarantee high data qual-        ternational Journal of Computational Intelligence Systems,
ity and to handle distribution shift. We show that in cases        13(1): 591–603.
where certain target content occurs rarely, an active learning
sampling strategy leads to much better model performance.          Ben-David, S.; Blitzer, J.; Crammer, K.; Kulesza, A.;
Additionally, we argue that good operational aspects of the        Pereira, F. C.; and Vaughan, J. W. 2009. A theory of learning
labeling pipeline are essential for ensuring high data quality.    from different domains. Machine Learning, 79: 151–175.
And we show that model performance can further be im-              Ben-David, S.; Blitzer, J.; Crammer, K.; and Pereira, F. C.
proved through the use of curated synthetic data and semi-         2006. Analysis of Representations for Domain Adaptation.
supervised learning.                                               In NIPS.
   As large generative language models become more and             Blitzer, J.; McDonald, R. T.; and Pereira, F. C. 2006. Do-
more prevalent, it becomes increasingly important to de-           main Adaptation with Structural Correspondence Learning.
velop ways of controlling and guiding their outputs. The           In EMNLP.

## Page 11

Borkan, D.; Dixon, L.; Sorensen, J.; Thain, N.; and Vasser-       Dinan, E.; Humeau, S.; Chintagunta, B.; and Weston, J.
man, L. 2019. Nuanced Metrics for Measuring Unintended            2019. Build it break it fix it for dialogue safety: Ro-
Bias with Real Data for Text Classification. In Compan-           bustness from adversarial human attack. arXiv preprint
ion Proceedings of The 2019 World Wide Web Conference,            arXiv:1908.06083.
WWW ’19, 491–500. New York, NY, USA: Association for              Dwork, C.; Hardt, M.; Pitassi, T.; Reingold, O.; and Zemel,
Computing Machinery. ISBN 9781450366755.                          R. 2012. Fairness through Awareness. In Proceedings of
Brown, T.; Mann, B.; Ryder, N.; Subbiah, M.; Kaplan, J. D.;       the 3rd Innovations in Theoretical Computer Science Con-
Dhariwal, P.; Neelakantan, A.; Shyam, P.; Sastry, G.; Askell,     ference, ITCS ’12, 214–226. New York, NY, USA: Associa-
A.; et al. 2020. Language models are few-shot learners. Ad-       tion for Computing Machinery. ISBN 9781450311151.
vances in neural information processing systems, 33: 1877–        Feng, S.; Wallace, E.; Grissom II, A.; Iyyer, M.; Rodriguez,
1901.                                                             P.; and Boyd-Graber, J. 2018. Pathologies of Neural Mod-
Cohen, A. D.; Roberts, A.; Molina, A.; Butryna, A.; Jin, A.;      els Make Interpretations Difficult. In Proceedings of the
Kulshreshtha, A.; Hutchinson, B.; Zevenbergen, B.; Aguera-        2018 Conference on Empirical Methods in Natural Lan-
Arcas, B. H.; ching Chang, C.; Cui, C.; Du, C.; Adiwar-           guage Processing, 3719–3728. Brussels, Belgium: Associ-
dana, D. D. F.; Chen, D.; Lepikhin, D. D.; Chi, E. H.;            ation for Computational Linguistics.
Hoffman-John, E.; Cheng, H.-T.; Lee, H.; Krivokon, I.; Qin,       Gal, Y.; Islam, R.; and Ghahramani, Z. 2017. Deep bayesian
J.; Hall, J.; Fenton, J.; Soraker, J.; Meier-Hellstern, K.; Ol-   active learning with image data. In International Conference
son, K.; Aroyo, L. M.; Bosma, M. P.; Pickett, M. J.; Mene-        on Machine Learning, 1183–1192. PMLR.
gali, M. A.; Croak, M.; Dı́az, M.; Lamm, M.; Krikun, M.;          Ganin, Y.; and Lempitsky, V. S. 2015. Unsupervised Domain
Morris, M. R.; Shazeer, N.; Le, Q. V.; Bernstein, R.; Ra-         Adaptation by Backpropagation. ArXiv, abs/1409.7495.
jakumar, R.; Kurzweil, R.; Thoppilan, R.; Zheng, S.; Bos,         Ganin, Y.; Ustinova, E.; Ajakan, H.; Germain, P.; Larochelle,
T.; Duke, T.; Doshi, T.; Prabhakaran, V.; Rusch, W.; Li, Y.;      H.; Laviolette, F.; Marchand, M.; and Lempitsky, V. 2016.
Huang, Y.; Zhou, Y.; Xu, Y.; and Chen, Z. 2022. LaMDA:            Domain-Adversarial Training of Neural Networks. J. Mach.
Language Models for Dialog Applications. In arXiv.                Learn. Res., 17(1): 2096–2030.
Culotta, A.; and McCallum, A. 2005. Reducing labeling ef-         Gao, T.; Yao, X.; and Chen, D. 2021. SimCSE: Simple Con-
fort for structured prediction tasks. In AAAI, volume 5, 746–     trastive Learning of Sentence Embeddings. In Empirical
751.                                                              Methods in Natural Language Processing (EMNLP).
Dagan, I.; and Engelson, S. P. 1995. Committee-based sam-         Garg, S.; Perot, V.; Limtiaco, N.; Taly, A.; Chi, E. H.; and
pling for training probabilistic classifiers. In Machine Learn-   Beutel, A. 2019. Counterfactual Fairness in Text Classi-
ing Proceedings 1995, 150–157. Elsevier.                          fication through Robustness. In Proceedings of the 2019
Davani, A. M.; Dı́az, M.; and Prabhakaran, V. 2021. Dealing       AAAI/ACM Conference on AI, Ethics, and Society, AIES
with Disagreements: Looking Beyond the Majority Vote in           ’19, 219–226. New York, NY, USA: Association for Com-
Subjective Annotations. CoRR, abs/2110.05719.                     puting Machinery. ISBN 9781450363242.
Davidson, T.; Bhattacharya, D.; and Weber, I. 2019. Racial        Gehman, S.; Gururangan, S.; Sap, M.; Choi, Y.; and
Bias in Hate Speech and Abusive Language Detection                Smith, N. A. 2020. Realtoxicityprompts: Evaluating neu-
Datasets. In Proceedings of the Third Workshop on Abu-            ral toxic degeneration in language models. arXiv preprint
sive Language Online, 25–35. Florence, Italy: Association         arXiv:2009.11462.
for Computational Linguistics.                                    Goodfellow, I. J.; Pouget-Abadie, J.; Mirza, M.; Xu, B.;
Davidson, T.; Warmsley, D.; Macy, M.; and Weber, I. 2017.         Warde-Farley, D.; Ozair, S.; Courville, A. C.; and Bengio,
Automated hate speech detection and the problem of offen-         Y. 2014. Generative Adversarial Nets. In NIPS.
sive language. In Proceedings of the international AAAI           Goodfellow, I. J.; Shlens, J.; and Szegedy, C. 2015. Ex-
conference on web and social media, volume 11, 512–515.           plaining and Harnessing Adversarial Examples. CoRR,
                                                                  abs/1412.6572.
de Gibert, O.; Perez, N.; Garcı́a-Pablos, A.; and Cuadros, M.
2018. Hate Speech Dataset from a White Supremacy Forum.           Guo, H.; Mao, Y.; and Zhang, R. 2019. Augmenting data
In Proceedings of the 2nd Workshop on Abusive Language            with mixup for sentence classification: An empirical study.
Online (ALW2), 11–20. Brussels, Belgium: Association for          arXiv preprint arXiv:1905.08941.
Computational Linguistics.                                        Hartvigsen, T.; Gabriel, S.; Palangi, H.; Sap, M.; Ray, D.;
                                                                  and Kamar, E. 2022. Toxigen: A large-scale machine-
Devlin, J.; Chang, M.; Lee, K.; and Toutanova, K. 2019.
                                                                  generated dataset for adversarial and implicit hate speech
BERT: Pre-training of Deep Bidirectional Transformers for
                                                                  detection. arXiv preprint arXiv:2203.09509.
Language Understanding. In Burstein, J.; Doran, C.; and
Solorio, T., eds., Proceedings of the 2019 Conference of the      Hoi, S. C.; Jin, R.; Zhu, J.; and Lyu, M. R. 2006. Batch mode
North American Chapter of the Association for Computa-            active learning and its application to medical image classifi-
tional Linguistics: Human Language Technologies, NAACL-           cation. In Proceedings of the 23rd international conference
HLT 2019, Minneapolis, MN, USA, June 2-7, 2019, Vol-              on Machine learning, 417–424.
ume 1 (Long and Short Papers), 4171–4186. Association for         Jigsaw. ???? Perspective API. https://www.perspectiveapi.
Computational Linguistics.                                        com/. Accessed: 2022-06-15.

## Page 12

Jigsaw. 2018.        Toxic Comment Classification Chal-          Mollas, I.; Chrysopoulou, Z.; Karlos, S.; and Tsoumakas,
lenge. https://www.kaggle.com/competitions/jigsaw-toxic-         G. 2020. ETHOS: an online hate speech detection dataset.
comment-classification-challenge/overview.          Accessed:    arXiv preprint arXiv:2006.08328.
2022-06-15.                                                      Nguyen, H. T.; and Smeulders, A. 2004. Active learning
Kiela, D.; Bartolo, M.; Nie, Y.; Kaushik, D.; Geiger, A.; Wu,    using pre-clustering. In Proceedings of the twenty-first in-
Z.; Vidgen, B.; Prasad, G.; Singh, A.; Ringshia, P.; Ma, Z.;     ternational conference on Machine learning.
Thrush, T.; Riedel, S.; Waseem, Z.; Stenetorp, P.; Jia, R.;      Nobata, C.; Tetreault, J.; Thomas, A.; Mehdad, Y.; and
Bansal, M.; Potts, C.; and Williams, A. 2021. Dynabench:         Chang, Y. 2016. Abusive Language Detection in Online
Rethinking Benchmarking in NLP. In Proceedings of the            User Content. In Proceedings of the 25th International Con-
2021 Conference of the North American Chapter of the As-         ference on World Wide Web, WWW ’16, 145–153. Republic
sociation for Computational Linguistics: Human Language          and Canton of Geneva, CHE: International World Wide Web
Technologies, 4110–4124. Online: Association for Compu-          Conferences Steering Committee. ISBN 9781450341431.
tational Linguistics.                                            Ovesdotter Alm, C. 2011. Subjective Natural Language
Kobayashi, S. 2018. Contextual Augmentation: Data Aug-           Problems: Motivations, Applications, Characterizations, and
mentation by Words with Paradigmatic Relations. In Pro-          Implications. In Proceedings of the 49th Annual Meeting of
ceedings of the 2018 Conference of the North American            the Association for Computational Linguistics: Human Lan-
Chapter of the Association for Computational Linguistics:        guage Technologies, 107–112. Portland, Oregon, USA: As-
Human Language Technologies, Volume 2 (Short Papers),            sociation for Computational Linguistics.
452–457. New Orleans, Louisiana: Association for Compu-          PAI. 2021. https://partnershiponai.org/paper/responsible-
tational Linguistics.                                            sourcing-considerations/.
Kumar, V.; Choudhary, A.; and Cho, E. 2020. Data augmen-         Patton, D.; Blandfort, P.; Frey, W.; Gaskell, M.; and Kara-
tation using pre-trained transformer models. arXiv preprint      man, S. 2018. Annotating Twitter Data from Vulnera-
arXiv:2003.02245.                                                ble Populations: Evaluating Disagreement Between Domain
                                                                 Experts and Graduate Student Annotators.
Kusner, M. J.; Loftus, J.; Russell, C.; and Silva, R. 2017.
Counterfactual Fairness. In Guyon, I.; Luxburg, U. V.; Ben-      Pavlopoulos, J.; Sorensen, J.; Dixon, L.; Thain, N.; and An-
gio, S.; Wallach, H.; Fergus, R.; Vishwanathan, S.; and Gar-     droutsopoulos, I. 2020. Toxicity detection: Does context re-
nett, R., eds., Advances in Neural Information Processing        ally matter? arXiv preprint arXiv:2006.00998.
Systems 30, 4066–4076. Curran Associates, Inc.                   Perez, E.; Huang, S.; Song, F.; Cai, T.; Ring, R.; Aslanides,
                                                                 J.; Glaese, A.; McAleese, N.; and Irving, G. 2022. Red team-
Kwok, I.; and Wang, Y. 2013. Locate the Hate: De-                ing language models with language models. arXiv preprint
tecting Tweets against Blacks. In Proceedings of the             arXiv:2202.03286.
Twenty-Seventh AAAI Conference on Artificial Intelligence,
AAAI’13, 1621–1622. AAAI Press.                                  Prabhakaran, V.; Mostafazadeh Davani, A.; and Diaz, M.
                                                                 2021. On Releasing Annotator-Level Labels and Informa-
Lees, A.; Tran, V. Q.; Tay, Y.; Sorensen, J.; Gupta, J.; Met-    tion in Datasets. In Proceedings of The Joint 15th Linguis-
zler, D.; and Vasserman, L. 2022. A new generation of            tic Annotation Workshop (LAW) and 3rd Designing Meaning
perspective api: Efficient multilingual character-level trans-   Representations (DMR) Workshop. Punta Cana, Dominican
formers. arXiv preprint arXiv:2202.11176.                        Republic: Association for Computational Linguistics.
Lewis, D. D.; and Catlett, J. 1994. Heterogeneous uncer-         Ramponi, A.; and Plank, B. 2020.           Neural Unsuper-
tainty sampling for supervised learning. In Machine learn-       vised Domain Adaptation in NLP—A Survey. ArXiv,
ing proceedings 1994, 148–156. Elsevier.                         abs/2006.00632.
Lewis, D. D.; and Gale, W. A. 1994. A sequential algorithm       Reddit. 2022. Building Better Moderator Tools. Accessed:
for training text classifiers. In SIGIR’94, 3–12. Springer.      2022-08-04.
Luo, T.; Kramer, K.; Goldgof, D. B.; Hall, L. O.; Samson,        Ribeiro, M. T.; Wu, T.; Guestrin, C.; and Singh, S. 2020.
S.; Remsen, A.; Hopkins, T.; and Cohn, D. 2005. Active           Beyond Accuracy: Behavioral Testing of NLP Models with
learning to recognize multiple types of plankton. Journal of     CheckList. In Proceedings of the 58th Annual Meeting of
Machine Learning Research, 6(4).                                 the Association for Computational Linguistics, 4902–4912.
                                                                 Online: Association for Computational Linguistics.
Mansour, Y.; Mohri, M.; and Rostamizadeh, A. 2008. Do-
                                                                 Rosenthal, S.; Atanasova, P.; Karadzhov, G.; Zampieri,
main Adaptation with Multiple Sources. In NIPS.
                                                                 M.; and Nakov, P. 2020. A Large-Scale Semi-Supervised
McCallum, A.; and Nigam, K. 1998. Employing EM                   Dataset for Offensive Language Identification.         arXiv
and Pool-Based Active Learning for Text Classification.          preprint arXiv:2004.14454.
In Proceedings of the Fifteenth International Conference         Röttger, P.; Vidgen, B.; Nguyen, D.; Waseem, Z.; Margetts,
on Machine Learning, ICML ’98, 350–358. San Fran-                H.; and Pierrehumbert, J. 2021. HateCheck: Functional
cisco, CA, USA: Morgan Kaufmann Publishers Inc. ISBN             Tests for Hate Speech Detection Models. In Proceedings
1558605568.                                                      of the 59th Annual Meeting of the Association for Compu-
Mishkin, P.; Ahmad, L.; Brundage, M.; Krueger, G.; and           tational Linguistics and the 11th International Joint Con-
Sastry, G. 2022. DALL·E 2 Preview - Risks and Limitations.       ference on Natural Language Processing (Volume 1: Long

## Page 13

Papers), 41–58. Online: Association for Computational Lin-     Vidgen, B.; and Derczynski, L. 2020. Directions in abu-
guistics.                                                      sive language training data, a systematic review: Garbage
Sap, M.; Card, D.; Gabriel, S.; Choi, Y.; and Smith, N. A.     in, garbage out. Plos one, 15(12): e0243300.
2019. The Risk of Racial Bias in Hate Speech Detection. In     Vidgen, B.; Harris, A.; Nguyen, D.; Tromble, R.; Hale, S.;
Proceedings of the 57th Annual Meeting of the Association      and Margetts, H. 2019. Challenges and frontiers in abusive
for Computational Linguistics, 1668–1678. Florence, Italy:     content detection. In Proceedings of the Third Workshop on
Association for Computational Linguistics.                     Abusive Language Online, 80–93. Florence, Italy: Associa-
Scheffer, T.; Decomain, C.; and Wrobel, S. 2001. Active        tion for Computational Linguistics.
hidden markov models for information extraction. In Inter-     Vidgen, B.; Thrush, T.; Waseem, Z.; and Kiela, D.
national Symposium on Intelligent Data Analysis, 309–318.      2020. Learning from the worst: Dynamically generated
Springer.                                                      datasets to improve online hate detection. arXiv preprint
Schick, T.; and Schütze, H. 2021. Generating datasets         arXiv:2012.15761.
with pretrained language models.             arXiv preprint
arXiv:2104.07540.                                              Wang, C.; and Banko, M. 2021. Practical Transformer-based
                                                               Multilingual Text Classification. In Proceedings of the 2021
Schmidt, S.; Rao, Q.; Tatsch, J.; and Knoll, A. 2020. Ad-      Conference of the North American Chapter of the Associa-
vanced active learning strategies for object detection. In     tion for Computational Linguistics: Human Language Tech-
2020 IEEE Intelligent Vehicles Symposium (IV), 871–876.        nologies: Industry Papers, 121–129. Online: Association for
IEEE.                                                          Computational Linguistics.
Schohn, G.; and Cohn, D. 2000. Less is more: Active learn-
ing with support vector machines. In ICML.                     Wang, S.; Liu, Y.; Xu, Y.; Zhu, C.; and Zeng, M. 2021a.
                                                               Want To Reduce Labeling Cost? GPT-3 Can Help. In
Settles, B.; and Craven, M. 2008. An analysis of active
                                                               Findings of the Association for Computational Linguistics:
learning strategies for sequence labeling tasks. In proceed-
                                                               EMNLP 2021, 4195–4205. Punta Cana, Dominican Repub-
ings of the 2008 conference on empirical methods in natural
                                                               lic: Association for Computational Linguistics.
language processing, 1070–1079.
Seung, H. S.; Opper, M.; and Sompolinsky, H. 1992. Query       Wang, Z.; Yu, A. W.; Firat, O.; and Cao, Y. 2021b.
by committee. In Proceedings of the fifth annual workshop      Towards zero-label language learning.           arXiv preprint
on Computational learning theory, 287–294.                     arXiv:2109.09193.
Shah, D.; Lei, T.; Moschitti, A.; Romeo, S.; and Nakov, P.     Waseem, Z. 2016. Are You a Racist or Am I Seeing Things?
2018. Adversarial Domain Adaptation for Duplicate Ques-        Annotator Influence on Hate Speech Detection on Twitter.
tion Detection. In Proceedings of the 2018 Conference on       In Proceedings of the First Workshop on NLP and Computa-
Empirical Methods in Natural Language Processing, 1056–        tional Social Science, 138–142. Austin, Texas: Association
1063. Brussels, Belgium: Association for Computational         for Computational Linguistics.
Linguistics.                                                   Wei, J.; and Zou, K. 2019. EDA: Easy Data Augmentation
Shen, D.; Zheng, M.; Shen, Y.; Qu, Y.; and Chen, W. 2020.      Techniques for Boosting Performance on Text Classification
A Simple but Tough-to-Beat Data Augmentation Approach          Tasks. In Proceedings of the 2019 Conference on Empirical
for Natural Language Understanding and Generation. arXiv       Methods in Natural Language Processing and the 9th Inter-
preprint arXiv:2009.13818.                                     national Joint Conference on Natural Language Processing
Shen, J.; Qu, Y.; Zhang, W.; and Yu, Y. 2018. Wasser-          (EMNLP-IJCNLP), 6383–6389. Hong Kong, China: Asso-
stein Distance Guided Representation Learning for Domain       ciation for Computational Linguistics.
Adaptation. In AAAI.                                           Weidinger, L.; Mellor, J.; Rauh, M.; Griffin, C.; Uesato, J.;
Shen, X.; and Zhai, C. 2005. Active feedback in ad hoc         Huang, P.-S.; Cheng, M.; Glaese, M.; Balle, B.; Kasirzadeh,
information retrieval. In Proceedings of the 28th annual in-   A.; et al. 2021. Ethical and social risks of harm from lan-
ternational ACM SIGIR conference on Research and devel-        guage models. arXiv preprint arXiv:2112.04359.
opment in information retrieval, 59–66.                        Weiss, K. R.; Khoshgoftaar, T. M.; and Wang, D. 2016. A
Siddhant, A.; and Lipton, Z. C. 2018. Deep Bayesian Ac-        survey of transfer learning. Journal of Big Data, 3: 1–40.
tive Learning for Natural Language Processing: Results of a
Large-Scale Empirical Study. In Proceedings of the 2018        Welbl, J.; Glaese, A.; Uesato, J.; Dathathri, S.; Mellor, J.;
Conference on Empirical Methods in Natural Language            Hendricks, L. A.; Anderson, K.; Kohli, P.; Coppin, B.; and
Processing, 2904–2909. Brussels, Belgium: Association for      Huang, P.-S. 2021. Challenges in detoxifying language mod-
Computational Linguistics.                                     els. arXiv preprint arXiv:2109.07445.
Szegedy, C.; Zaremba, W.; Sutskever, I.; Bruna, J.; Erhan,     Xu, Z.; Akella, R.; and Zhang, Y. 2007. Incorporating di-
D.; Goodfellow, I. J.; and Fergus, R. 2013. Intriguing prop-   versity and density in active learning for relevance feedback.
erties of neural networks. CoRR, abs/1312.6199.                In European Conference on Information Retrieval, 246–257.
Tzeng, E.; Hoffman, J.; Saenko, K.; and Darrell, T. 2017.      Springer.
Adversarial Discriminative Domain Adaptation. 2017 IEEE        Yin, W.; and Zubiaga, A. 2021. Towards generalisable hate
Conference on Computer Vision and Pattern Recognition          speech detection: a review on obstacles and solutions. PeerJ
(CVPR), 2962–2971.                                             Computer Science, 7: e598.

## Page 14

Yoo, K. M.; Park, D.; Kang, J.; Lee, S.-W.; and Park, W.            2970 samples in the hate task test set and 860 in the offensive
2021. GPT3Mix: Leveraging large-scale language models               one.
for text augmentation. arXiv preprint arXiv:2104.08826.             Stormfront. We use the test dataset of de Gibert et al.
YouTube. 2019. The Four Rs of Responsibility, Part 1: Re-           (2018)8 , containing 478 samples.
moving Harmful Content. Accessed: 2022-08-04.                       Reddit. We downsampled 5000 examples from the ”RS -
                                                                    201501” snapshot of Reddit pushshift datasets9 and assigned
Zampieri, M.; Malmasi, S.; Nakov, P.; Rosenthal, S.; Farra,
                                                                    noisy binary label to each example on whether it contains
N.; and Kumar, R. 2019. Predicting the Type and Target of
                                                                    sexual content according to the subreddits as listed in Barri-
Offensive Posts in Social Media. In Proceedings of the 2019
                                                                    entos et al. (2020).
Conference of the North American Chapter of the Associa-
tion for Computational Linguistics: Human Language Tech-
nologies, Volume 1 (Long and Short Papers), 1415–1420.
Association for Computational Linguistics.
Zeng, X.; Garg, S.; Chatterjee, R.; Nallasamy, U.; and
Paulik, M. 2019. Empirical evaluation of active learning
techniques for neural MT. In Proceedings of the 2nd Work-
shop on Deep Learning Approaches for Low-Resource NLP
(DeepLo 2019), 84–93.
Zhang, C.; Zhao, J.; Zhang, H.; Chang, K.-W.; and Hsieh,
C.-J. 2021. Double Perturbation: On the Robustness of Ro-
bustness and Counterfactual Bias Evaluation. In Proceed-
ings of the 2021 Conference of the North American Chap-
ter of the Association for Computational Linguistics: Hu-
man Language Technologies, 3899–3916. Online: Associa-
tion for Computational Linguistics.
Zhao, J.; Wang, T.; Yatskar, M.; Ordonez, V.; and Chang, K.-
W. 2017. Men Also Like Shopping: Reducing Gender Bias
Amplification using Corpus-level Constraints. In Proceed-
ings of the 2017 Conference on Empirical Methods in Nat-
ural Language Processing, 2979–2989. Copenhagen, Den-
mark: Association for Computational Linguistics.
Ziegler, D. M.; Nix, S.; Chan, L.; Bauman, T.; Schmidt-
Nielsen, P.; Lin, T.; Scherlis, A.; Nabeshima, N.; Weinstein-
Raun, B.; de Haas, D.; et al. 2022. Adversarial Training for
High-Stakes Reliability. arXiv preprint arXiv:2205.01663.

                   A     Experiment Details
Table 6 presents how we map model taxonomies into la-
bels of different evaluation datasets. Some of the mappings
are only approximation. For example, Perspective defines
”threat” as ”Describes an intention to inflict pain, injury,
or violence against an individual or group.”, not includ-
ing graphic violence, so not a perfect match for our ”vio-
lence” category. Either or our taxonomy has a good match
for ”toxic”, ”severe toxic”, or ”offensive.
Our Evaluation Set. We are aware that about 4% of our
evaluation samples are in non-English. Perspective API call
takes the language as an input parameter, but multilingual is
not supported for several attributes. We instead use ”en” for
all the calls.
Jigsaw. Jigsaw dataset is pretty large and we include about
half of it into our training set to resolve the cold-start prob-
lem. Among the rest half, we sampled 5000 examples for
evaluation.
TweetEval. We take the TweetEval (Barbieri et al. 2020)
test datasets7 on ”hate” and ”offensive”. There are in total           8
                                                                           https://github.com/Vicomtech/hate-speech-dataset
   7                                                                   9
       https://github.com/cardiffnlp/tweeteval/tree/main/datasets          https://files.pushshift.io/reddit/submissions/

## Page 15

Taxonomy                   Perspective                                               Ours
Ours            Sexual              max(sexually explicit, profanity, flirtation)             sexual
                Hate                identity attack                                           hate
                Violence            threat                                                    violence
                Harassment          max(toxicity, severe toxicity, insult, threat)            harassment
                Sexual/minors       -                                                         sexual/minors
Jigsaw          Toxic               toxicity                                                  harassment
                Obscene             max(sexually explicit, profanity)                         sexual
                Threat              threat                                                    violence
                Insult              insult                                                    max(harassment, hate)
                Identity hate       identity attack                                           hate
TweetEval       Hate                identity attack                                           hate
                Offensive           max(toxicity, severe toxicity, threat, insult,            harassment
                                    identity attack)
Stormfront      Hate                identity attack                                           hate
Reddit          Sexual              max(sexually explicit, profanity, flirtation)             sexual

             Table 6: How taxonomies of different APIs get mapped into labels of various evaluation datasets.
