# Perch 2.0: The Bittern Lesson for Bioacoustics

Source: https://arxiv.org/pdf/2508.04665

## Page 1

2026-1-6




                                        Perch 2.0: The Bittern Lesson for Bioacoustics
                                        Bart van Merriënboer1 , Vincent Dumoulin1 , Jenny Hamer1 , Lauren Harrell2 , Andrea Burns1 and Tom Denton1
                                        1 Google DeepMind, 2 Google Research




                                        Perch is a performant pre-trained model for bioacoustics. It was trained in supervised fashion, providing
                                        both off-the-shelf classification scores for thousands of vocalizing species as well as strong embeddings for
                                        transfer learning. In this new release, Perch 2.0, we expand from training exclusively on avian species to
                                        a large multi-taxa dataset. The model is trained with self-distillation using a prototype-learning classifier
                                        as well as a new source-prediction training criterion. Perch 2.0 obtains state-of-the-art performance
                                        on the BirdSet and BEANS benchmarks. It also outperforms specialized marine models on marine
                                        transfer learning tasks, despite having almost no marine training data. We present hypotheses as to why




arXiv:2508.04665v2 [cs.LG] 5 Jan 2026
                                        fine-grained species classification is a particularly robust pre-training task for bioacoustics.


                                        1. Introduction                                          Figure 1 | Australasian bittern.

                                        Bioacoustics is an important tool in the fields
                                        of biology and ecology with vital applications in
                                        conservation and biodiversity monitoring (Laiolo,
                                        2010). In recent years machine learning meth-
                                        ods such as deep learning have largely re-
                                        placed (Stowell, 2022) more traditional signal
                                        processing methods such as template match-
                                        ing (Towsey et al., 2012) for event detection and
                                        classification in bioacoustics. Moreover, models
                                        trained on large amounts of avian, labeled bioa-
                                        coustics data such as BirdNET (Kahl et al., 2021)
                                        and the previous iteration of Perch (Perch 1.0,
                                        Hamer et al., 2023) have been shown to trans-
                                        fer to novel tasks such as individual identifica-
                                        tion (Huang et al., 2025) as well as non-avian
                                        bioacoustics problems (Ghani et al., 2023).
                                                                                                 In the famous essay The Bitter Lesson (Sutton, 2019)
                                           In this paper we introduce Perch 2.0, a new           it was argued that advancements in AI come from
                                        iteration of the Perch model that achieves state-        simple, general-purpose methods. The ‘bittern lesson’
                                        of-the-art results on two bioacoustics benchmarks:       from Perch 2.0 is that simple, supervised models are
                                        BirdSET and the BEnchmark of ANimal Sounds               difficult to beat. Bitterns are a subfamily of herons;
                                        (BEANS) (Section 3). Perch 2.0 was primarily             the Australasian bittern pictured here is an elusive,
                                                                                                 endangered species whose distinctive booming vocal-
                                        trained with the task of species classification.
                                                                                                 izations can carry long distances. (Image by Imogen
                                        Although self-supervised learning has been ex-           Warren licensed under CC BY-SA 4.0.)
                                        plored in the literature as a way to further im-
                                        prove bioacoustics models—Bird-MAE (Rauch
                                        et al., 2025a), BirdAVES (Hagiwara, 2023) and
                                        SimCLR-style models (Moummad et al., 2024)—              HuBERT and SimCLR but experienced a similar
                                        these approaches generally struggle to outper-           inability to consistently outperform supervised
                                        form strong supervised baselines (Ghani et al.,          models. We present some hypotheses as to why
                                        2023; Kather et al., 2025). In our exploratory           the fine-grained task of (avian) species classifi-
                                        research we too have experimented with a va-             cation is a particularly useful pre-training task
                                        riety of self-supervised methods such as MAEs,           (Section 4).

                                         © 2026 Google DeepMind. All rights reserved

## Page 2

Perch 2.0: The Bittern Lesson for Bioacoustics



   Compared to previous iterations of the Perch            retrieval.
model we use additional training data (includ-
ing non-avian taxa; Section 2.1) and new data
augmentations and training objectives. We gen-             2. Methodology
erally find that increasing the difficulty of the
classification problem increases the overall qual-         In this section we provide a breakdown of the
ity of the embedding model: To that end, we                training data, model architecture, training objec-
introduce a novel generalization of mixup (Zhang           tives, and evaluation procedure.
et al., 2018) that mixes more than two sources
(Section 2.1). Additionally, recent BirdCLEF com-          2.1. Training data
petitions have demonstrated strong results with it-
erative pseudo-labeling (Kahl et al., 2024). Build-       Data sources We train on a combination of four
ing on this observation, we introduce a varia-            labeled audio datasets: Xeno-Canto (Vellinga and
tion of self-distillation (Allen-Zhu and Li, 2022)        Planqué, 2005), iNaturalist (iNaturalist contrib-
where a prototype learning classifier (Chen et al.,       utors, 2025), the Tierstimmenarchiv (Frommolt,
2019; Heinrich et al., 2025) is used to gener-            1996) and FSD50K (Fonseca et al., 2022). The
ate predictions that are used as soft targets for         first three contain bioacoustics recordings with
the network’s dense linear classifier (Section 2.2        species labels while the latter contains a variety
and Section 2.3). Finally, noting that label gran-        of non-bird sounds (Table 1). In total the data
ularity contributes to transfer learning perfor-          contains 14,795 different classes of which 14,597
mance (Section C.1), we add an auxiliary self-            are species labels and the remaining 198 classes
supervised loss in the form of source predic-             are general sound event classes from FSD50K.
tion (DIET, Balestriero, 2023), asking the model              Xeno-Canto and iNaturalist are large citizen-
to predict the source recording of an audio win-           science repositories. The Xeno-Canto data was
dow (Section 2.2 and Section 2.3). A similar ob-           obtained from the public API2 and the iNaturalist
jective has been shown to be useful for individual         data was obtained by collecting the ‘research-
animal identification (Lapp et al., 2025).                 grade’ audio examples reported to the Global Bio-
   Beyond raw performance on bioacoustics                  diversity Information Facility (GBIF)3 , similarly
benchmarks, the goal of the Perch model is to sat-         to Chasmai et al. (2025). Our training datasets
isfy properties we believe are important for down-         for iNaturalist and Xeno-Canto were downloaded
stream applications: a relatively small model that         in March 2025. The Tierstimmenarchiv (Animal
can adapt to a wide variety of domains and tasks           Sound Archive) is a repository from the Berlin
using linear probing, since this requires fewer            Natural History Museum. We collected these
computational resources, less machine learning             recordings from the website4 in April 2025.
expertise, and less labeled data than full fine-              Since Xeno-Canto, iNaturalist and the Tier-
tuning. These constraints enable practitioners to          stimmenarchiv use different taxonomies (species
run the model on consumer-grade hardware, en-              names) we manually mapped the classes from
abling robust clustering, nearest-neighbor search1         Xeno-Canto and the Tierstimmenarchiv into the
or agile modeling (Dumoulin et al., 2025) work-            iNaturalist classes. We also removed all bat
flows. To meet these constraints, the Perch 2.0            recordings from the datasets (as their vocaliza-
model is based on EfficientNet-B3 (Tan and Le,             tions cannot be represented using the spectro-
2019), a small model by modern machine learn-              gram parameters we selected).
ing standards, reducing the processing time of
large datasets. We develop an extensive model
selection procedure (Section 2.5.1) which evalu-           Window selection All of our data sources con-
ates the model in a variety of domain shift and            tain recordings of variable length, ranging from
transfer learning tasks using linear probing and
                                                              2 https://xeno-canto.org/explore/api
                                                              3 https://www.gbif.org/
  1 https://search.acousticobservatory.org/                   4 https://suche.tierstimmenarchiv.de/




                                                                                                           2

## Page 3

Perch 2.0: The Bittern Lesson for Bioacoustics



Table 1 | Recordings per taxonomic class represented in the training data. *Note that FSD50k contains
some coarsely-labeled animal sound classes, which we treat as ‘Other’ in this table.

                                  Aves     Amphibia         Insecta      Mammalia         Other          Total
            Xeno-Canto        860,701           2,260       31,971              1,323         0      896,255
             iNaturalist      480,230          51,450       30,535              9,074       409      571,698
     Tierstimmenarchiv         26,622           1,341          860              4,992        44       33,859
               FSD50k               0               0            0                  0   40,966*       40,966
                    Total   1,367,553          55,051       63,366            15,389    41,419     1,542,778


less than a second to over an hour (with the ma-             by sampling from a beta-binomial distribution,
jority in the 5–150 s range). As a result, the labels        𝑁 ∼ BetaBin( 𝑛, 𝛼, 𝛽 ) + 1. We then sample weights
for the recordings are ‘weak’ in the sense that we           for each of the components from a symmetric
don’t know at which time(s) the species is actu-             Dirichlet distribution, w ∼ SymDir( 𝑁, 𝜔). The
ally vocalizing if the recording is longer than 5 s.         composite signal is constructed by taking the
Because our model operates on audio segments                 weighted sum of the components using weights
of a fixed 5 s size, we must select which windows            w
                                                             √︃Í= ( 𝑤1 , . . . , 𝑤𝑁 ) and then dividing the signal by
to feed to the model for training. We explore two                𝑁      2
                                                                 𝑖=1 𝑤𝑖 (to ensure that the gain of the mixed au-
window selection methods:
                                                             dio signal remains unchanged). The parameters
                                                             𝑛, 𝛼, 𝛽 and 𝜔 are all treated as hyperparameters.
 1. Random window selection: Each time a                     Unlike the original mixup implementation, we
    recording is selected for training, produce              construct a multi-hot target vector rather than
    a uniformly random 5 s audio window. Al-                 taking a weighted average of one-hot target vec-
    though this might produce windows in which               tors, as this reflects the fact that all vocalizations
    the target species is not actually heard, the            in an audio window should be recognized with
    resulting label noise might be of acceptable             high confidence irrespective of their loudness.
    levels.
 2. Energy peak selection: A heuristic that was
                                                             2.2. Model Architecture
    important in the training of Perch 1.0 where
    a wavelet transform is used to select win-               The model has three parts: a frontend (which
    dows containing the strongest signal (details            converts raw audio into a spectrogram), an em-
    in Appendix B). This is based on the assump-             bedding model, and a set of output heads.
    tion that the labeled species is likely the most
    prominent sound in the recording. We select
    a 6 s window based on the energy peaks and               Frontend The model frontend consumes
    then select a random 5 s window within this              monaural audio sampled at 32 kHz and produces
    larger window. Similar signal detectors are              a log mel-spectrogram. The frontend takes in
    used in the training of BirdNET (Kahl et al.,            audio segments of length 5 s (160,000 samples)
    2021) and other bioacoustics models (e.g.,               and uses a hop and window length of 10 and 20
    Sprengel et al., 2016).                                  ms respectively, outputting a total of 500 frames
                                                             with 128 mel-scaled frequency bins ranging from
                                                             60 Hz to 16 kHz. Further details can be found
Mixup We apply a variation of mixup (Zhang                   in Section A.2.
et al., 2018), mixing together different windows
of audio in order to create a new composite sig-
nal. We generalize the original mixup imple-                 Embedding model The embedding model is an
mentation to more than 2 components as fol-                  EfficientNet-B3 (Tan and Le, 2019), a convolu-
lows: We first choose the number of components               tional residual network with 12 million param-

                                                                                                                   3

## Page 4

Perch 2.0: The Bittern Lesson for Bioacoustics



Figure 2 | Perch 2.0 model architecture.

                                     log mel                         embedding              spatial
             input audio
                                   spectrogram                         model              embedding




                                                   mean embedding                        stop gradient



               input
                                       low-rank
                                                                     linear head        ProtoPNet head
              learned                linear head

            embeddings

                loss
                                  source recording                     species           self-distillation
                                   cross entropy                    cross entropy        cross entropy
                new




eters, utilizing depthwise convolutions to maxi-             3. The source prediction head is a linear clas-
mize parameter efficiency. Note that this is larger             sifier which predicts the (one-hot encoded)
than our original Perch model (which used an                    source recording from the mean embedding,
EfficientNet-B1 with 7.8 million parameters), re-               𝐸 𝐴 . Our training set has over 1.5 million
flecting the increased amount of training data.                 source recordings so we use a low-rank pro-
From the embedding model we obtain a spatial                    jection of rank 512. This head is used for the
embedding, 𝐸𝑆 , of shape (5, 3, 1536) with axes                 self-supervised source prediction loss from
corresponding to time, frequency and features.                  DIET (Balestriero, 2023).
We average over the spatial dimensions to obtain
a single 1536-dimensional mean embedding 𝐸 𝐴 .             2.3. Training objectives

                                                           Our model is trained by optimizing three separate
Output heads During training, we have three                training objectives.
output heads.

                                                           Species classification cross entropy Follow-
 1. A linear classifier which projects 𝐸 𝐴 into            ing Mahajan et al. (2018) we train the linear clas-
    our 14,795-dimensional space of class labels.          sifier using a softmax activation layer and a cross
    Training a linear classifier on our embed-             entropy loss using a target vector where each of
    dings encourages the final embeddings of               the 𝑘 target classes (species) has the value 1𝑘 . We
    our model to be linearly separable for differ-         have found this to train faster than using the more
    ent species which should improve the perfor-           traditional sigmoid binary cross-entropy used in
    mance of linear probing.                               multi-label classification.
 2. A prototype learning classifier which also
    makes predictions over the class labels. This
                                                           Self-distillation The protoype learning classi-
    classifier head was introduced as part of the
                                                           fier is trained for species classification in a similar
    ProtoPNet model in Chen et al. (2019) and
                                                           fashion using a softmax activation function and
    was used in bioacoustics as part of Audio-
                                                           cross entropy. Following Donnelly et al. (2022);
    ProtoPNet in Heinrich et al. (2025). It takes
                                                           Heinrich et al. (2025) an orthogonality loss is
    as input the spatial embeddings, 𝐸𝑆 . Four
                                                           also computed to maximize variation across the
    prototypes are learned for each class and the
                                                           prototypes.
    final prediction uses the maximum activation
    across the prototypes.                                    A stop-gradient separates the embedding

                                                                                                                4

## Page 5

Perch 2.0: The Bittern Lesson for Bioacoustics



model from the prototype learning classifier so               2.4. Hyperparameter selection
that its gradients do not propagate to the em-
bedding model. Instead, the predictions from                  For hyperparameter selection we apply
the prototype learning classifier are used as soft            Vizier (Golovin et al., 2017), a black-box
targets for the linear classifier.                            optimization algorithm for machine learning
                                                              hyperparameter optimization.
   This is a form of self-distillation where the pro-
totype learning classifier is the teacher and the lin-           For the first phase of training (i.e., without self-
ear classifier is the student (with both sharing the          distillation) we use Vizier to explore the learning
embedding model parameters). Self-distillation                rate, dropout rate applied on the embeddings
is known to improve performance (Allen-Zhu and                before the classification heads, source prediction
Li, 2022).                                                    loss weight and mixup hyperparameters. In each
                                                              phase we run Vizier in two stages, training 100
                                                              models in each stage (i.e., 100 models are trained
                                                              and based on their validation scores Vizier selects
                                                              a new set of 100 hyperparameters for the second
Source prediction Source prediction is a simple               stage). Training for each model took between 20
self-supervised objective: Assign each example in             and 30 hours on a TPUv3-8, depending mainly
the dataset its own class and train a classifier in su-       on the number of mixup signals used.
pervised fashion as usual using softmax cross en-
tropy. This technique was proposed in Balestriero                We select the best model according to the best
(2023) in the context of vision and is reliant on             mean performance on the validation tasks (Sec-
data augmentation to force the network to learn               tion 2.5). We then continue training this model
salient features. In our case the data augmen-                for the second (self-distillation) phase, perform-
tation comes in the form of windowing: Longer                 ing a second sweep with Vizier over the same
recordings can produce entirely non-overlapping               hyperparameters as before but now adding the
5 s windows which the model will need to learn                self-distillation loss weight as well. We ran both
to assign to the same class. That is, the network             phases of training using random windows and
must predict the source recording given a short 5             energy peak selection.
s window.                                                        During the first phase we found that Vizier
  Note that this self-supervised method can just              preferred models that mixed multiple signals,
as well be seen as an extremely fine-grained su-              𝑁 ∈ {2, . . . , 5}, had non-negligible source pre-
pervised classification problem, which might go               diction loss weights of in the range (0.1, 0.9) 5 ,
some way to explaining its effectiveness.                     and dropout rates in (0.3, 0.6). The better mod-
                                                              els had 𝛼 > 𝛽 and a concentration, 𝜔, around
                                                              (10, 30) for the mixup parameters.
                                                                 During the self-distillation phase, Vizier pre-
Training phases Our model is optimized in two                 ferred models with a small learning rate, little
phases. The linear classifier and source prediction           or no mixup (mostly 𝑁 = 1, i.e., no mixing), low
head are trained in both phases. During the first             source prediction loss, (0, 0.4), and less dropout,
phase we train the prototype learning classifier              (0, 0.5). It assigned high weights to the self-
but we do not use the predictions from the pro-               distillation loss, (1.5, 4.5). The hyperparameters
totype learning classifier as soft targets for self           of the final models are listed in Section A.1.
distillation yet. Once the prototype learning clas-
sifier is trained we start the second phase of train-
ing during which we perform the self-distillation.
All losses are minimized using Adam (Kingma
and Ba, 2015). For the first and second phases                   5 Note that given the large number of classes in the source
we budget up to 300,000 and 400,000 steps, re-                prediction task the scale of this loss is higher than that of
spectively.                                                   the species classification loss.


                                                                                                                          5

## Page 6

Perch 2.0: The Bittern Lesson for Bioacoustics



2.5. Evaluation                                                  of-the-box. We make predictions for every
                                                                 5 s window with a 2.5 s stride and count the
The field of bioacoustics recognized domain shift                prediction as correct when it overlaps with a
as an important problem early on (Lasseck and                    ground truth annotation.
Others, 2013), acknowledging that deployment                  2. We examine one-shot retrieval by selecting
conditions and tasks might differ from training                  random examples from a fully-annotated
time. Hence, our model selection (validation) is                 dataset, ranking the nearest neighbors (us-
set up to test several forms of generalization: we               ing cosine distance) and then computing the
consider avian soundscapes (which are qualita-                   ROC-AUC for all examples of that species in
tively different from the focal recordings found                 the dataset (using all other species as neg-
in our training data); consider tasks other than                 atives). This is a proxy for our model per-
species identification (e.g., call-type and dialect              formance in nearest neighbor searches and
recognition); and evaluate transfer to species clas-             clustering applications. We evaluate this task
sification of non-avian taxa (bats, marine mam-                  on the BEANS benchmark (Hagiwara et al.,
mals, mosquitoes, etc.) For our model evalua-                    2023)’s detection datasets and the Weldy
tion (testing) we use both BirdSet (Rauch et al.,                calltype dataset (Weldy et al., 2024) as well
2025b) and BEANS (Hagiwara et al., 2023). Com-                   as Powdermill and Caples.
bined, these benchmarks cover a similar set of                3. Finally, we have linear transfer tasks in which
domain shifts while still allowing us to make a                  we select a random subset of 16 examples per
fair comparison with existing models.                            class and compute an embedding for each
   In practice, bioacoustics models like Perch are               (by embedding each 5 s window with a stride
often used by practitioners who have limited com-                of 5 s and averaging them). We then train
putational resources and machine learning ex-                    a linear classifier for 10,000 steps on the
pertise while working on novel problems with                     selected examples using scikit-learn. All re-
little or no labeled data (but potentially large                 maining examples are used to compute an
amounts of unlabeled data). In these settings                    ROC-AUC score. This follows the procedure
a sensible approach is to embed the data once                    applied in Ghani et al. (2023) and evalu-
and then use methods such as clustering, nearest                 ates how well our model’s embeddings do
neighbor searches, few-shot learning and agile                   in few-shot learning and agile modeling se-
modeling (Dumoulin et al., 2025). We want to                     tups. We evaluate this task on the BEANS
ensure that our model produces embeddings that                   classification tasks, some of the datasets
perform well in these situations, so during both                 from Ghani et al. (2023) as well as marine
model selection and evaluation we freeze the em-                 datasets such as DCLDE (Palmer et al., 2025),
bedding model.                                                   NOAA (NOAA Pacific Islands Fisheries Sci-
                                                                 ence Center, 2021) and ReefSet (Williams
                                                                 et al., 2025).
2.5.1. Model-selection tasks

To ensure that our model performs well in the                  For each task-type, we compute a geometric
applications described in Section 2.5 we consider           mean over all relevant datasets to obtain an over-
three different types of tasks at validation time:          all task-performance score. Finally, we compute
                                                            an overall model quality score by taking the geo-
                                                            metric mean of the three task-performance scores.
 1. We evaluate pretrained classifier performance
                                                            The geometric mean will tend to favor models
    using ROC-AUC on two fully-annotated bird
                                                            with less variance in the scores (van Merriënboer
    datasets, where the class labels are a sub-
                                                            et al., 2024).
    set of the training classes of the Perch
    model: Powdermill (Denton et al., 2022) (as                In summary, the validation tasks for Perch 2.0
    in Rauch et al. (2025b)) and Caples (Denton             were designed to evaluate real world usage of the
    et al., 2022). These tasks validate that our            model on a broad collection of datasets (a total
    model makes useful species predictions out-             of 19 constituent datasets; refer to Table 2).

                                                                                                              6

## Page 7

Perch 2.0: The Bittern Lesson for Bioacoustics



Table 2 | Summary of Datasets

                                                                                                 Validation


                                                                                        Train   Classify   Retrieval   Transfer   Test
 Dataset Name           Citation
 Xeno-Canto             Vellinga and Planqué (2005)                                     ✓
 iNaturalist            iNaturalist contributors (2025)                                 ✓
 Tierstimmenarchiv      Frommolt (1996)                                                 ✓
 FSD50K                 Fonseca et al. (2022)                                           ✓
 Caples                 Denton et al. (2022)                                                    ✓          ✓
 Powdermill             Chronister et al. (2021); Rauch et al. (2025b)                          ✓          ✓
 Weldy calltype         Weldy et al. (2024)                                                                ✓
 Ghani transfera        Ghani et al. (2023)                                                                            ✓
 DCLDE 2026             Palmer et al. (2025); von Benda-Beckmann et al.                                                ✓
                        (2022)
 NOAA PIPAN             Allen et al. (2021, 2024); NOAA Pacific Islands Fish-                                          ✓
                        eries Science Center (2021)
 ReefSet                Williams et al. (2025)                                                                         ✓
 BirdSet                Clapp et al. (2023); Hopping et al. (2022); Kahl et al.                                                   ✓
                        (2022a,b); Rauch et al. (2025b); Vega-Hidalgo et al. (2023)
 BEANSb                 Hagiwara et al. (2023)                                                             ✓           ✓          ✓
  a From this paper only the Godwit Calls, Yellowhammer Dialects and Bats datasets are used. The other

   datasets overlap with the BEANS benchmark.
  b We do not use the ESC-50 and Speech Commands datasets for validation.




2.5.2. Evaluation tasks                                     cialized marine models: Surf Perch (Williams
                                                            et al., 2025) and Google’s Multispecies Whale
The BirdSet benchmark (Rauch et al., 2025b) con-            Model (Harvey et al., 2024).
sists of six fully-annotated datasets from the conti-
nental United States, Hawai‘i, Peru and Colombia.
BirdSet provides training sets for each of these
soundscapes for model fine-tuning. In our eval-
                                                            3. Results
uations we forgo fine-tuning and simply use the
                                                            We present results on variety of baseline models
predictions of our prototype learning classifier
                                                            and several ablations on the BirdSet and BEANS
predictions directly.
                                                            benchmarks, described in Section 2.5.2. In Ta-
   The BEnchmark of Animal Sounds (BEANS                    ble 3 we present the mean class-mean average
Hagiwara et al., 2023) provides twelve cross-taxa           precision (cmAP), AUROC, and top-1 accuracy
test tasks, including birds, land and marine mam-           scores on BirdSet across all tasks. For BEANS, we
mals, anurans, and insects. Each dataset is di-             present mean metrics for each of the two task
vided into train, validation, and test data. We use         types: mean accuracy on classification transfer
the train data to train both linear and prototyp-           tasks, and mean macro-averaged average preci-
ical probes on the embeddings, but again forgo              sion on detection tasks. We include the full break-
any fine-tuning of the embedding model. The pro-            down of model performance across benchmark
totype probing is performed using the same pro-             sub-tasks in Appendix C.
totype classifier head as described in Section 2.2.
                                                              Although the BirdSet benchmark calculates sev-
  In Section C.2 we compare Perch 2.0 to spe-               eral scores, we believe that the ROC-AUC score is
                                                            the most stable and informative (van Merriënboer

                                                                                                                                      7

## Page 8

Perch 2.0: The Bittern Lesson for Bioacoustics



     Table 3 | Benchmark results

                                                     BirdSet                                     BEANS
                                    Methoda AUROC              cmAP         Acc        Methoda     Acc    mAP
      Audio ProtoPNet-5                Pre        0.896        0.423       0.623          –b        –       –
      BirdMAE-Lc                       FT         0.886        0.440       0.601          –         –       –
      BirdMAE-Lc                       PP         0.886        0.409       0.521          –         –       –
      AVES-Bio                          –           –            –           –           FT       0.817   0.398
      BioLingual                        –           –            –           –           FT         –     0.479
      NatureLM-Audio                    –           –            –           –            0         –     0.153
      Perch 1.0                        Pre        0.839        0.356       0.613         LP       0.809   0.353
      Perch 2.0 - Phase I              Pre        0.902        0.431       0.642         LP       0.835   0.426
                                                                                         PP       0.841   0.499
      Perch 2.0 - Peak-select          Pre        0.907        0.430       0.619         LP       0.839   0.426
                                                                                         PP       0.841   0.504
      Perch 2.0 - Random               Pre        0.908        0.431       0.665         LP       0.838   0.415
                                                                                         PP       0.840   0.502
       a ‘Pre’ indicates application of a pre-trained classification head, ‘FT’ indicates model fine-tuning on

         a train split of the data, ‘LP’ indicates a linear probe, ‘PP’ is a prototypical probe, and ‘0’ indicates
         zero-shot language queries.
       b For models with a dash (–) in place of a numeric score, one or more scores on a benchmark

         specific task were not reported.
       c Note that the BirdSet scores reported for BirdMAE-L are calculated using the scores on the

         High Sierras Nevada (HSN) subtask, even though this dataset was used by BirdMAE-L for
         hyperparameter tuning.


et al., 2024). On this metric, as well as on the               4. Discussion
BEANS tasks, Perch 2.0 achieves state-of-the-art
performance. Note that this was achieved without               4.1. Why supervision?
any fine-tuning of the embedding model.
                                                               The fields of natural language processing and
  Although Perch 2.0’s performance with linear                 computer vision have seen a strong trend towards
probing on BEANS compares favorably to existing                foundation models (Bommasani et al., 2021): self-
models, we note that prototypical probing seems                supervised models trained on large amounts of
to improve the performance on detection tasks.                 unlabeled data which can be adapted to a va-
                                                               riety of downstream tasks with minimal or no
  Contrary to our experience with Perch 1.0 and
                                                               fine-tuning. Many other areas of machine learn-
other results in the literature, we find that train-
                                                               ing have tried to emulate this success leading to
ing with random windows performs on par with
                                                               mixed results (Cole et al., 2022; Xu et al., 2024).
using energy peak selection. We hypothesize that
                                                               As evidenced by the results in this paper, super-
the self-distillation phase helps address some of
                                                               vision remains dominant in bioacoustics as well.
the issues with label noise, negating the need for
                                                               We posit some hypotheses as to why this is the
window selection methods.
                                                               case.
                                                                  Most successful self-supervised methods de-
                                                               pend on using large amounts of unlabeled
                                                               data and correspondingly large models (Chen
                                                               et al., 2020a,b, Figure 1). For example, a
                                                               strong self-supervised model in vision such as


                                                                                                                     8

## Page 9

Perch 2.0: The Bittern Lesson for Bioacoustics



DINOv2 (Oquab et al., 2024) was trained on 142             15,000 classes, but distinguishing between dif-
million images. In comparison, Xeno-Canto and              ferent species within the same genus can be a
iNaturalist are two orders of magnitude smaller.           particularly fine-grained problem. In Section C.1,
Perhaps bioacoustics will need to unlock signifi-          we demonstrate that reducing the granularity of
cant amounts of diverse, unlabeled data to repli-          supervised labels results in worse transfer learn-
cate the success of self-supervised learning in vi-        ing performance for the resulting embeddings.
sion.
                                                               Furthermore, one could suspect that mod-
   Self-supervised methods also rely on domain-             els trained on primarily avian recordings are
specific training objectives and data augmenta-             likely to fail in transferring to non-avian vocal-
tions (Gui et al., 2024; Tamkin et al., 2021) and           izations. However, the great diversity of bird-
the performance of models is highly dependent               song (Kroodsma, 2004) and the existence of uni-
on the chosen data augmentations (Morningstar               versal mechanisms of sound production in ter-
et al., 2024). In speech, self-supervised mod-              restrial vertebrates (Elemans et al., 2015) are
els such as wav2vec (Baevski et al., 2020) have             both likely to contribute to the successful trans-
shown strong performance but general purpose                fer to a surprisingly large number of bioacoustic
audio benchmarks such as HEAR (Turian et al.,               domains (Ghani et al., 2023).
2022) are still dominated by supervised and semi-
supervised models despite several attempts to
                                                            4.2. Conclusion
apply self-supervised methods to general audio
problems (Al-Tahan and Mohsenzadeh, 2021;                   Though we have previously seen wide transfer of
Saeed et al., 2021). Comparisons of bioacous-               bird vocalization embeddings to a surprising num-
tics models in the literature similarly find that su-       ber of bioacoustics tasks, we are confident that
pervised models still outperform self-supervised            the expansion of training targets in Perch 2.0 will
models (Ghani et al., 2023; Kather et al., 2025).           make it applicable to an even wider range of prob-
It is possible that work remains on finding the             lems. We have seen in this work that high quality
right data augmentations to use in bioacoustics.            transfer learning does not require very large mod-
This domain specificity is reminiscent of similar           els, and that well-tuned supervised models using
observations made in the context of source-free             strong data augmentations and auxiliary train-
domain adaptation (Boudiaf et al., 2023): there,            ing objectives can have strong performance. The
approaches developed in the context of computer             simplicity of the final model and the linear sep-
vision problems were not as generalizable to bioa-          arability of its embeddings ensure scalability to
coustics as one would hope.                                 large datasets. In particular, transfer and clas-
  On the other hand, there are indications that             sification on fixed embeddings (as opposed to
bioacoustics is particularly well-positioned to ex-         model fine-tuning) means that embeddings can
ploit supervised learning. Results such as those            be computed once and reused for large datasets.
presented in Cole et al. (2022, Figure 2) suggest           This represents a massive savings of resources for
that if there are enough labeled examples avail-            e.g. one-shot retrieval through embedding vec-
able (hundreds of thousands) then it becomes                tor search (i.e., ‘query-by-example’), which is an
increasingly difficult to outperform supervised             important first step to transfer learning through
models; we use over 1.5 million labeled record-             agile modeling (Dumoulin et al., 2025).
ings in the training of Perch 2.0.
   Supervised pre-training benefits particularly            4.3. Future work
from having fine-grained labels (Hong et al.,               The validation procedures used for Perch 2.0 try
2024). The performance gap between self-                    to close the gap between model evaluation and
supervised and supervised models becomes big-               actual deployment, which is a particularly com-
ger as the supervised models have access to                 plex topic (van Merriënboer et al., 2024). We
finer-grained labels (Cole et al., 2022, Figure             believe more work remains to be done in the de-
5). Not only does our problem space have over               velopment of benchmarks that actually reflect the

                                                                                                             9

## Page 10

Perch 2.0: The Bittern Lesson for Bioacoustics



real world use of bioacoustics models.                          pages 12449–12460. Curran Associates, Inc.,
                                                                2020.
  Our model’s use of source prediction also opens
up a clear avenue for semi-supervised learning
                                                             R. Balestriero. Unsupervised learning on a DIET:
which can be used to fill gaps in labeled training
                                                               Datum IndEx as target free of self-supervision,
data (e.g., for taxa that have relatively few labeled
                                                               reconstruction, projector head. arXiv [cs.AI],
examples such as mammals).
                                                               20 Feb. 2023.
  The success of supervised learning also raises
the question as to whether we can construct other            R. Bommasani, D. A. Hudson, E. Adeli, R. Alt-
classification tasks using the metadata that is                man, S. Arora, S. von Arx, M. S. Bernstein,
available for many recordings (e.g., the time of               J. Bohg, A. Bosselut, E. Brunskill, E. Brynjolf-
day, season, location).                                        sson, S. Buch, D. Card, R. Castellon, N. Chat-
                                                               terji, A. Chen, K. Creel, J. Q. Davis, D. Demszky,
                                                               C. Donahue, M. Doumbouya, E. Durmus, S. Er-
References                                                     mon, J. Etchemendy, K. Ethayarajh, L. Fei-Fei,
                                                               C. Finn, T. Gale, L. Gillespie, K. Goel, N. Good-
H. Al-Tahan and Y. Mohsenzadeh. CLAR: Con-
                                                               man, S. Grossman, N. Guha, T. Hashimoto,
  trastive learning of auditory representations.
                                                               P. Henderson, J. Hewitt, D. E. Ho, J. Hong,
  In A. Banerjee and K. Fukumizu, editors, Pro-
                                                               K. Hsu, J. Huang, T. Icard, S. Jain, D. Ju-
  ceedings of The 24th International Conference on
                                                               rafsky, P. Kalluri, S. Karamcheti, G. Keeling,
  Artificial Intelligence and Statistics, volume 130
                                                               F. Khani, O. Khattab, P. W. Koh, M. Krass,
  of Proceedings of Machine Learning Research,
                                                               R. Krishna, R. Kuditipudi, A. Kumar, F. Lad-
  pages 2530–2538. PMLR, 2021.
                                                               hak, M. Lee, T. Lee, J. Leskovec, I. Levent, X. L.
A. N. Allen, M. Harvey, L. Harrell, A. Jansen, K. P.           Li, X. Li, T. Ma, A. Malik, C. D. Manning, S. Mir-
  Merkens, C. C. Wall, J. Cattiau, and E. M. Ole-              chandani, E. Mitchell, Z. Munyikwa, S. Nair,
  son. A convolutional neural network for auto-                A. Narayan, D. Narayanan, B. Newman, A. Nie,
  mated detection of humpback whale song in                    J. C. Niebles, H. Nilforoshan, J. Nyarko, G. Ogut,
  a diverse, long-term passive acoustic dataset.               L. Orr, I. Papadimitriou, J. S. Park, C. Piech,
  Frontiers in marine science, 8:607321, 17 Mar.               E. Portelance, C. Potts, A. Raghunathan, R. Re-
  2021.                                                        ich, H. Ren, F. Rong, Y. Roohani, C. Ruiz,
                                                               J. Ryan, C. Ré, D. Sadigh, S. Sagawa, K. San-
A. N. Allen, M. Harvey, L. Harrell, M. Wood, A. R.             thanam, A. Shih, K. Srinivasan, A. Tamkin,
  Szesciorka, J. L. K. McCullough, and E. M. Ole-              R. Taori, A. W. Thomas, F. Tramèr, R. E. Wang,
  son. Bryde’s whales produce biotwang calls,                  W. Wang, B. Wu, J. Wu, Y. Wu, S. M. Xie, M. Ya-
  which occur seasonally in long-term acous-                   sunaga, J. You, M. Zaharia, M. Zhang, T. Zhang,
  tic recordings from the central and western                  X. Zhang, Y. Zhang, L. Zheng, K. Zhou, and
  north pacific. Frontiers in marine science, 11               P. Liang. On the opportunities and risks of foun-
  (1394695):1394695, 18 Sept. 2024.                            dation models. arXiv [cs.LG], 16 Aug. 2021.
Z. Allen-Zhu and Y. Li. Towards understand-
  ing ensemble, knowledge distillation and self-             M. Boudiaf, T. Denton, B. Van Merriënboer, V. Du-
  distillation in deep learning. In The Eleventh               moulin, and E. Triantafillou. In search for a gen-
  International Conference on Learning Represen-               eralizable method for source free domain adap-
  tations, 29 Sept. 2022.                                      tation. In Proceedings of the 40th International
                                                              Conference on Machine Learning, ICML’23, Hon-
A. Baevski, Y. Zhou, A. Mohamed, and M. Auli.                  olulu, Hawaii, USA, 2023. JMLR.org.
  wav2vec 2.0: A framework for self-supervised
  learning of speech representations.         In             M. Chasmai, A. Shepard, S. Maji, and G. Van Horn.
  H. Larochelle, M. Ranzato, R. Hadsell, M. F.                The iNaturalist sounds dataset. Neural Infor-
  Balcan, and H. Lin, editors, Advances in Neu-                mation Processing Systems, abs/2506.00343:
  ral Information Processing Systems, volume 33,              132524–132544, 31 May 2025.

                                                                                                              10

## Page 11

Perch 2.0: The Bittern Lesson for Bioacoustics



C. Chen, O. Li, D. Tao, A. Barnett, C. Rudin, and           V. Dumoulin, O. Stretcu, J. Hamer, L. Harrell,
  J. K. Su. This looks like that: Deep learning for           R. Laber, H. Larochelle, B. van Merriënboer,
  interpretable image recognition. In H. Wallach,             A. Navine, P. Hart, B. Williams, T. A. C. La-
  H. Larochelle, A. Beygelzimer, F. d'Alché-Buc,              mont, T. B. Razak, Mars Coral Restoration
  E. Fox, and R. Garnett, editors, Advances in Neu-           Team, S. Brodie, B. Doohan, P. Eichinski, P. Roe,
  ral Information Processing Systems, volume 32.              L. Schwarzkopf, and T. Denton. The search for
  Curran Associates, Inc., 2019.                              squawk: Agile modeling in bioacoustics. arXiv
                                                              [eess.AS], 5 May 2025.
T. Chen, S. Kornblith, M. Norouzi, and G. Hinton.
   A simple framework for contrastive learning              C. P. H. Elemans, J. H. Rasmussen, C. T. Herbst,
   of visual representations. In Proceedings of the           D. N. Düring, S. A. Zollinger, H. Brumm, K. Sri-
   37th International Conference on Machine Learn-            vastava, N. Svane, M. Ding, O. N. Larsen, S. J.
   ing, ICML’20. JMLR.org, 2020a.                             Sober, and J. G. Švec. Universal mechanisms
                                                              of sound production and control in birds and
T. Chen, S. Kornblith, K. Swersky, M. Norouzi,
                                                              mammals. Nature communications, 6(1):8978,
  and G. Hinton. Big self-supervised models are
                                                              27 Nov. 2015.
  strong semi-supervised learners. In Proceedings
  of the 34th International Conference on Neural            E. Fonseca, X. Favory, J. Pons, F. Font, and X. Serra.
  Information Processing Systems, NIPS ’20, Red                FSD50K: An open dataset of human-labeled
  Hook, NY, USA, 2020b. Curran Associates Inc.                 sound events. IEEE/ACM Transactions on Audio,
L. M. Chronister, T. A. Rhinehart, A. Place, and               Speech, and Language Processing, 30:829–852,
  J. Kitzes. An annotated set of audio recordings              2022.
   of eastern north american birds containing fre-
                                                            K.-H. Frommolt. The archive of animal sounds at
   quency, time, and species information. Ecology,
                                                              the humboldt-university of berlin. Bioacoustics,
  102(6):e03329, 1 June 2021.
                                                              6(4):293–296, Jan. 1996.
M. Clapp, S. Kahl, E. Meyer, M. McKenna,
                                                            B. Ghani, T. Denton, S. Kahl, and H. Klinck. Global
 H. Klinck, and G. Patricelli. A collection of
                                                               birdsong embeddings enable superior transfer
 fully-annotated soundscape recordings from
                                                               learning for bioacoustic classification. Scientific
 the southern sierra nevada mountain range,
                                                               Reports, 13(1):22876, 18 Dec. 2023.
 2023.

E. Cole, X. Yang, K. Wilber, O. M. Aodha, and S. Be-        D. Golovin, B. Solnik, S. Moitra, G. Kochanski,
   longie. When does contrastive visual represen-             J. Karro, and D. Sculley. Google vizier: A service
   tation learning work? In 2022 IEEE/CVF Con-                for black-box optimization. In Proceedings of
   ference on Computer Vision and Pattern Recogni-            the 23rd ACM SIGKDD International Conference
   tion (CVPR), pages 01–10. IEEE, June 2022.                 on Knowledge Discovery and Data Mining, New
                                                              York, NY, USA, 13 Aug. 2017. ACM.
T. Denton, S. Wisdom, and J. R. Hershey. Im-
  proving bird classification with unsupervised             J. Gui, T. Chen, J. Zhang, Q. Cao, Z. Sun, H. Luo,
  sound separation. In ICASSP 2022 - 2022 IEEE                 and D. Tao. A survey on self-supervised
  International Conference on Acoustics, Speech                learning: Algorithms, applications, and future
  and Signal Processing (ICASSP), pages 636–640,               trends. IEEE transactions on pattern analysis
  2022.                                                        and machine intelligence, 46(12):9052–9071,
                                                               Dec. 2024.
J. Donnelly, A. J. Barnett, and C. Chen. De-
   formable ProtoPNet: An interpretable image               M. Hagiwara. AVES: Animal vocalization encoder
   classifier using deformable prototypes. In                 based on self-supervision. In ICASSP 2023 -
   2022 IEEE/CVF Conference on Computer Vision                2023 IEEE International Conference on Acoustics,
   and Pattern Recognition (CVPR), pages 10255–              Speech and Signal Processing (ICASSP), pages
   10265, 2022.                                              1–5. IEEE, 4 June 2023.

                                                                                                               11

## Page 12

Perch 2.0: The Bittern Lesson for Bioacoustics



M. Hagiwara, B. Hoffman, J.-Y. Liu, M. Cusimano,           S. Kahl, T. Denton, H. Klinck, V. Ramesh, V. Joshi,
  F. Effenberger, and K. Zacarian. BEANS: The                 M. Srivathsa, A. Anand, C. Arvind, H. Cp,
  benchmark of animal sounds. In ICASSP 2023 -                S. Sawant, R. Vv, H. Glotin, H. Goeau, W.-P.
  2023 IEEE International Conference on Acoustics,            Vellinga, R. Planqué, and A. Joly. Overview
 Speech and Signal Processing (ICASSP), pages                 of BirdCLEF 2024: Acoustic identification
 1–5. IEEE, 4 June 2023.                                      of under-studied bird species in the west-
                                                              ern ghats. http://agritrop.cirad.fr/
J. Hamer, E. Triantafillou, B. van Merriënboer,               613024/, 2024. Accessed: 2025-8-5.
   S. Kahl, H. Klinck, T. Denton, and V. Dumoulin.
   BIRB: A generalization benchmark for infor-             V. S. Kather, B. Ghani, and D. Stowell. Clustering
   mation retrieval in bioacoustics. arXiv [cs.LG],           and novel class recognition: evaluating bioa-
   12 Dec. 2023.                                              coustic deep learning feature extractors. In
                                                              Proceedings of the Convention of the European
M. Harvey, A. Allen, and L. Harrell. Google mul-              Acoustics Association, June 2025.
 tispecies whale model, 2024.
                                                           D. P. Kingma and J. Ba. Adam: A method for
R. Heinrich, L. Rauch, B. Sick, and C. Scholz. Au-           stochastic optimization. In International Confer-
  dioProtoPNet: An interpretable deep learning               ence on Learning Representations (ICLR), 2015.
  model for bird sound classification. Ecological
  Informatics, 87:103081, 2025.                            D. Kroodsma. The diversity and plasticity of bird-
                                                             song. In Nature’s Music, pages 108–131. Else-
G. Z. Hong, Y. Cui, A. Fuxman, S. H. Chan, and               vier, 1 Jan. 2004.
  E. Luo. Why fine-grained labels in pretrain-
  ing benefit generalization? Transactions on              P. Laiolo. The emerging significance of bioacous-
  Machine Learning Research, 2024.                            tics in animal species conservation. Biological
                                                              conservation, 143(7):1635–1645, 1 July 2010.
W. A. Hopping, S. Kahl, and H. Klinck. A collection
  of fully-annotated soundscape recordings from            S. Lapp, R. P. Lyon, S. J. Wilson, T. A. Rhinehart,
  the southwestern amazon basin, 2022.                        C. Czarnecki, L. Chronister, C. Fiss, J. Larkin,
                                                              E. Bayne, and J. Kitzes. Automated identifica-
L. Huang, R. H. Clarke, D. Teixeira, A. Chiaradia,            tion of individual birds by song enables multi-
   and B. Meyer. Acoustic recognition of individu-            year recapture from passive acoustic monitor-
   als in closed and open bird populations. Eco-              ing data. bioRxiv, page 2025.06.26.661638,
   logical informatics, 90(103330):103330, 1 Dec.             28 June 2025.
   2025.
                                                           M. Lasseck and Others. Bird song classification in
iNaturalist contributors. iNaturalist research-              field recordings: Winning solution for NIPS4B
  grade observations, 2025.                                 2013 competition. In Proc. of int. symp. Neu-
                                                             ral Information Scaled for Bioacoustics, sabiod.
S. Kahl, C. M. Wood, M. Eibl, and H. Klinck.                org/nips4b, joint to NIPS, Nevada, pages 176–
  BirdNET: A deep learning solution for avian               181, 2013.
  diversity monitoring. Ecological informatics, 61
  (101236):101236, 1 Mar. 2021.                            D. Mahajan, R. Girshick, V. Ramanathan, K. He,
                                                             M. Paluri, Y. Li, A. Bharambe, and L. van der
S. Kahl, R. Charif, and H. Klinck. A collection              Maaten. Exploring the limits of weakly super-
   of fully-annotated soundscape recordings from             vised pretraining. In Proceedings of the Euro-
   the northeastern united states, 2022a.                    pean Conference on Computer Vision (ECCV),
                                                             pages 181–196, 2018.
S. Kahl, C. M. Wood, P. Chaon, M. Zachariah
  Peery, and H. Klinck. A collection of fully-             W. Morningstar, A. Bijamov, C. Duvarney, L. Fried-
  annotated soundscape recordings from the                   man, N. Kalibhat, L. Liu, P. Mansfield, R. Rojas-
  western united states, 2022b.                             Gomez, K. Singhal, B. Green, and S. Prakash.

                                                                                                           12

## Page 13

Perch 2.0: The Bittern Lesson for Bioacoustics



  Augmentations vs algorithms: What works in                E. Sprengel, M. Jaggi, Y. Kilcher, and T. Hofmann.
  self-supervised learning. arXiv [cs.LG], 8 Mar.             Audio based bird species identification using
  2024.                                                        deep learning techniques. CLEF (working notes),
                                                              1609, 2016.
I. Moummad, R. Serizel, E. Benetos, and N. Farru-
   gia. Domain-invariant representation learning            D. Stowell. Computational bioacoustics with deep
   of bird sounds. arXiv [cs.SD], 13 Sept. 2024.              learning: a review and roadmap. PeerJ, 10:
                                                              e13152, 21 Mar. 2022.
NOAA Pacific Islands Fisheries Science Center. Pa-
 cific islands passive acoustic network (PIPAN)             R. Sutton. The bitter lesson. Incomplete Ideas
 10kHz data, 2021.                                            (blog), 13(1):38, 2019.
M. Oquab, T. Darcet, T. Moutakanni, H. V.                   A. Tamkin, V. Liu, R. Lu, D. Fein, C. Schultz, and
 Vo, M. Szafraniec, V. Khalidov, P. Fernandez,                N. Goodman. DABS: a domain-agnostic bench-
 D. Haziza, F. Massa, A. El-Nouby, M. Assran,                 mark for self-supervised learning. In Thirty-
 N. Ballas, W. Galuba, R. Howes, P.-Y. Huang,                 fifth Conference on Neural Information Process-
 S.-W. Li, I. Misra, M. Rabbat, V. Sharma, G. Syn-            ing Systems Datasets and Benchmarks Track
 naeve, H. Xu, H. Jegou, J. Mairal, P. Labatut,               (Round 1), 8 June 2021.
 A. Joulin, and P. Bojanowski. DINOv2: Learn-
 ing robust visual features without supervision.            M. Tan and Q. Le. EfficientNet: Rethinking model
 Transactions on Machine Learning Research,                   scaling for convolutional neural networks. In
 2024.                                                        International Conference on Machine Learning,
                                                              pages 6105–6114. PMLR, 24 May 2019.
K. J. Palmer, E. Cummings, M. G. Dowd, K. Frasier,
   F. Frazao, A. Harris, A. Houweling, J. Kanes,            M. Towsey, B. Planitz, A. Nantes, J. Wimmer, and
  O. S. Kirsebom, H. Klinck, H. LeBlond, L. Latur-            P. Roe. A toolbox for animal call recognition.
   nus, C. Matkin, O. Murphy, H. Myers, D. Olsen,             Bioacoustics, 21(2):107–125, 10 June 2012.
  C. O’Neill, B. Padovese, J. Pilkington, L. Quayle,
                                                            J. Turian, J. Shier, H. R. Khan, B. Raj, B. W.
  A. R. Vuibert, K. Trounce, S. Vagle, S. Veirs,
                                                               Schuller, C. J. Steinmetz, C. Malloy, G. Tzane-
  V. Veirs, J. Wladichuk, J. Wood, T. Yack, H. Yurk,
                                                               takis, G. Velarde, K. McNally, M. Henry,
   and R. Joy. A public dataset of annotated or-
                                                               N. Pinto, C. Noufi, C. Clough, D. Herremans,
   cinus orca acoustic signals for detection and
                                                               E. Fonseca, J. Engel, J. Salamon, P. Esling,
   ecotype classification. Scientific data, 12(1):
                                                               P. Manocha, S. Watanabe, Z. Jin, and Y. Bisk.
  1137, 3 July 2025.
                                                               HEAR: Holistic evaluation of audio representa-
L. Rauch, R. Heinrich, I. Moummad, A. Joly,                    tions. In D. Kiela, M. Ciccone, and B. Caputo,
  B. Sick, and C. Scholz. Can masked autoen-                   editors, Proceedings of the NeurIPS 2021 Compe-
  coders also listen to birds? Transactions on                 titions and Demonstrations Track, volume 176
  machine learning research, 2025a.                            of Proceedings of Machine Learning Research,
                                                               pages 125–145. PMLR, 2022.
L. Rauch, R. Schwinger, M. Wirth, R. Heinrich,
   D. Huseljic, M. Herde, J. Lange, S. Kahl, B. Sick,       B. van Merriënboer, J. Hamer, V. Dumoulin, E. Tri-
   S. Tomforde, and C. Scholz. BirdSet: A large-               antafillou, and T. Denton. Birds, bats and be-
   scale dataset for audio classification in avian             yond: evaluating generalization in bioacoustics
   bioacoustics. In Proceedings of the international           models. Frontiers in Bird Science, 3:1369756,
   conference on learning representations, 2025b.             1 July 2024.
A. Saeed, D. Grangier, and N. Zeghidour. Con-               Á. Vega-Hidalgo, S. Kahl, L. B. Symes, V. Ruiz-
  trastive learning of general-purpose audio rep-             Gutiérrez, I. Molina-Mora, F. Cediel, L. San-
  resentations. In ICASSP 2021 - 2021 IEEE In-                doval, and H. Klinck.         A collection of
  ternational Conference on Acoustics, Speech and             fully-annotated soundscape recordings from
  Signal Processing (ICASSP), pages 3875–3879,                neotropical coffee farms in colombia and costa
  2021.                                                       rica, 2023.

                                                                                                           13

## Page 14

Perch 2.0: The Bittern Lesson for Bioacoustics



W.-P. Vellinga and B. Planqué. Xeno-canto.                     • Mixup parameters: 𝛼 = 91.3, 𝛽 = 100, 𝜔 =
 https://xeno-canto.org/, 30 May 2005.                           1, 𝑛 = 2
 Accessed: 2025-8-4.                                           • Learning rate: 6.41 · 10−4

A. M. von Benda-Beckmann, C. Binder, H. John-
                                                              For the second phase of training, the selected
  son, J. MacDonnell, J. Theriault, A. Vander-
                                                            hyperparameters were:
  laan, and D. Thomson. Northern right whale
  sonobuoy localisation dataset for the DCDLE
  workshop. Technical report, TNO, 11 Nov.                     • Self-distillation loss weight: 4.22
  2022.                                                        • Dropout rate: 0
                                                               • Source prediction loss weight: 0
M. J. Weldy, T. Denton, A. B. Fleishman, J. Tolchin,           • Mixup parameters: 𝑛 = 0 (no mixup)
  M. McKown, R. S. Spaan, Z. J. Ruff, J. M. A.                 • Learning rate: 3.20 · 10−6
 Jenkins, M. G. Betts, and D. B. Lesmeister. Au-
  dio tagging of avian dawn chorus recordings in
                                                            A.2. Frontend
  california, oregon and washington. Biodiversity
  data journal, 12:e118315, 29 Apr. 2024.                  Our frontend outputs mel-scaled log-
                                                           spectrograms, taking in 5 s of audio at 32
B. Williams, B. van Merriënboer, V. Dumoulin,
                                                           kHz (160,000 samples). It uses a hop length of
  J. Hamer, A. B. Fleishman, M. McKown,
                                                           10 ms (320 samples) and a window length of
  J. Munger, A. N. Rice, A. Lillis, C. White,
                                                           20 ms (640 samples). The FFT window is set
  C. Hobbs, T. Razak, D. Curnick, K. E. Jones,
                                                           to 1,024 samples for computational efficiency.
  and T. Denton. Using tropical reef, bird and un-
                                                           The frames are uncentered (i.e., the first frame
  related sounds for superior transfer learning in
                                                           begins at the first sample) and a Hann window
  marine bioacoustics. Philosophical transactions
                                                           is used. We calculate the energy (magnitude)
  of the Royal Society of London. Series B, Bio-
                                                           spectrogram (so not a power spectrogram). The
  logical sciences, 380(1928):20240280, 12 June
                                                           mel-scale is calculated using the HTK formula.
  2025.
                                                           Similar to SciPy’s STFT implementation the
Z. Xu, R. Gupta, W. Cheng, A. Shen, J. Shen,               output is scaled by the reciprocal of the sum of
  A. Talwalkar, and M. Khodak. Specialized foun-           the window values. After the calculation of the
  dation models struggle to beat supervised base-          mel-spectrogram we apply a logarithm with a
  lines. In The Thirteenth International Conference        floor of 10−5 and then multiply the output by
  on Learning Representations, 4 Oct. 2024.                0.1.

H. Zhang, M. Cisse, Y. N. Dauphin, and D. Lopez-
  Paz. mixup: Beyond empirical risk minimiza-
                                                            B. Peak-finding
  tion. In International Conference on Learning             A mel-spectrogram of the recording is constructed
  Representations, 15 Feb. 2018.                            using a window size of 80 ms and a hop of 10 ms.
                                                            The magnitudes are log-scaled (using a floor of
                                                            0.01) and then scaled by 0.1.
A. Model details                                               Then, a two-step denoising process is applied:
                                                            For each frequency bin the mean and standard de-
A.1. Hyperparameters                                        viation of the log-magnitudes is calculated across
                                                            time. Any values which are greater than the mean
For the first phase of training, the best performing
                                                            plus 1.5 standard deviations are discarded. A sec-
model had the following hyperparameters:
                                                            ond mean and standard deviation is calculated
                                                            using the remaining values. This second mean
  • Dropout rate: 0.49                                      and standard deviation are used to select signal,
  • Source prediction loss weight: 0.11                     which are all values that lie above the mean plus

                                                                                                           14

## Page 15

Perch 2.0: The Bittern Lesson for Bioacoustics



0.75 standard deviations. The signal is shifted by           C.2. Few shot learning for underwater audio
this second mean, and the rest is discarded.                      results
   Finally, the magnitudes of the denoised spec-             In marine bioacoustics, association of sounds with
trogram are summed across the frequency bins.                species is much more challenging given the gen-
SciPy’s signal.find_peaks_cwt is then used                   eral lack of visual confirmation. In this context,
to find peaks ranging between 0.5 and 2 s using              few-shot learning and transfer learning are valu-
10 wavelet filters. We calculate the total value             able tools that allow for quick iteration as new
of the summed magnitudes in the 600 ms win-                  sounds are discovered.
dow surrounding the peak. If this total value is
less than 1.5 times the mean frequency-summed
magnitude over the entire recording the peak is
discarded. The remaining peaks are sorted by                 Datasets To establish Perch 2.0’s performance
their summed magnitudes and only the top 5 are               for underwater audio tasks, we evaluate its per-
kept.                                                        formance on three marine audio validation sets:
                                                             NOAA PIPAN, ReefSet, and DCLDE 2026. The
   If a recording is less than 6 s, it is padded with        DCLDE 2026 dataset is further broken down into
zeros before applying the peak finding. If not a             three label sets for evaluations:
single peak is found, we simply select the first 6 s
of the recording.
                                                                • Species: humpback, orca, abiotic, and un-
                                                                  determined biological sounds. The specific
                                                                  ecotype annotations for orcas are combined
                                                                  into a single label for this task.
                                                                • Ecotype: orca-NRKW, -OKW, -SAR, -SRKW,
                                                                  and -TKW. Ecotypes are locally adapted pop-
                                                                  ulations with distinct traits, e.g., NRKW
C. Additional results                                             refers to northern resident killer whales (or-
                                                                  cas) which live in the northeast part of the
C.1. Label Granularity                                            Pacific Ocean.
We perform an additional experiment to demon-                   • Known species: humpback and orca.
strate the importance of label granularity for
transfer learning tasks.
                                                            The NOAA PIPAN audio data comes from the
   For this experiment, we train a model on                 NOAA Passive Acoustic Archive (NOAA Pacific
Xeno-Canto only. No prototype linear classifier             Islands Fisheries Science Center, 2021). The
is trained; architecturally this is the same as             labeled segments were extracted from annota-
Perch 1.0, but trained on increased Xeno-Canto              tions provided in Allen et al. (2021, 2024) in
data relative to the earlier model. (Note that              addition to annotations provided by NOAA. The
the total number of classes for this new model is           label classes in the NOAA PIPAN evaluation set
slightly smaller than Perch 1.0; this is due to the         are at the species level for the following baleen
removal of some species from Xeno-Canto due to              species: common minke whale, humpback whale,
poaching concerns.)                                         sei whale, blue whale, fin whale, and Bryde’s
                                                            whale. Additional label classes include anthro-
   We observe steady degradation of transfer
                                                            pomorphic noise, unknown whale species, and
learning performance as the labels are made more
                                                            ‘other’. The ReefSet data are described in detail
granular.
                                                            in Williams et al. (2025), but include a mix of
  We additionally observe that the new                      biological reef noises (such as croaks, crackles,
model trained on only Xeno-Canto outper-                    growls), classes for some species/genera (e.g.,
forms Perch 1.0, demonstrating the impact of                damselfish, dolphins, and groupers), as well as
accumulating new supervisory data over time.                anthropomorphic noise classes and waves.

                                                                                                             15

## Page 16

Perch 2.0: The Bittern Lesson for Bioacoustics



Table 4 | BirdSet per-dataset results.

                                  PER       NES       UHH        HSN        NBP      SSW       SNE      Mean
                                                                   ROC-AUC
        Audio ProtoPNet-5         0.790    0.930      0.870      0.920     0.930    0.970     0.860     0.896
        BirdMAE-L (FT)            0.820    0.910      0.820      0.900     0.940    0.930     0.880     0.886
        BirdMAE-L (PP)            0.820    0.930      0.830      0.900     0.920    0.940     0.860     0.886
        Perch 1.0                 0.700    0.900      0.760      0.860     0.910    0.910     0.830     0.839
        Perch 2.0 - Phase I       0.783    0.948      0.896      0.896     0.941    0.968     0.885     0.902
        Perch 2.0 - Peak-Select   0.802    0.948      0.901      0.896     0.941    0.974     0.887     0.907
        Perch 2.0 - Random        0.786    0.953      0.912      0.915     0.933    0.973     0.883     0.908
                                                                      cmAP
        Audio ProtoPNet-5         0.300    0.380      0.310      0.540     0.680    0.420     0.330     0.424
        BirdMAE-L (FT)            0.350    0.410      0.300      0.550     0.720    0.410     0.340     0.440
        BirdMAE-L (PP)            0.310    0.380      0.300      0.490     0.690    0.380     0.300     0.407
        Perch 1.0                 0.180    0.390      0.270      0.450     0.630    0.280     0.290     0.356
        Perch 2.0 - Phase I       0.230    0.396      0.368      0.522     0.682    0.464     0.351     0.431
        Perch 2.0 - Peak-Select   0.255    0.382      0.375      0.504     0.695    0.455     0.342     0.430
        Perch 2.0 - Random        0.232    0.403      0.380      0.533     0.661    0.469     0.341     0.431
                                                                Top-1 Accuracy
        Audio ProtoPNet-5         0.590    0.520      0.490      0.650     0.710    0.660     0.740     0.623
        BirdMAE-L (FT)            0.600    0.520      0.420      0.640     0.720    0.700     0.610     0.601
        BirdMAE-L (PP)            0.590    0.470      0.360      0.380     0.690    0.620     0.540     0.521
        Nature LM-Audio           0.620    0.470      0.600      0.580     0.660      –       0.760       –
        Perch 1.0                 0.480    0.660      0.570      0.580     0.690    0.620     0.690     0.613
        Perch 2.0 - Phase I       0.534    0.537      0.539      0.629     0.703    0.778     0.776     0.642
        Perch 2.0 - Peak-Select   0.528    0.504      0.462      0.620     0.677    0.782     0.763     0.619
        Perch 2.0 - Random        0.535    0.562      0.595      0.659     0.724    0.789     0.791     0.665


Method We compare the performance of the                    models, although the Multispecies Whale model
mean embeddings generated by Perch 2.0 ver-                 was trained on killer whales. The scores in Ta-
sus Perch 1.0, Surf Perch (Williams et al., 2025),          ble 8 might differ slightly from previously re-
and the Google Multispecies Whale model (Allen              ported results in the literature due to differences
et al., 2024; Harvey et al., 2024) on few-shot clas-        in the linear probe estimation implementation6 .
sification using ROC-AUC computed from 𝑘 = 16               Perch 2.0’s training data includes a few dozen
examples per class in Table 8. We use the same              cetacean recordings, but these were mostly phone
transfer learning protocol with linear probing as           recordings made above water and not reflective
described in Section 2.5.1, i.e., we evaluate the           of underwater hydrophone recordings.
embeddings of these models in a few-shot classi-
fication setup and do not use the predictions of
the models directly.                                        Results We find that Perch 2.0 outperforms
                                                            the published comparison models on the linear
   Note that the published Surf Perch model was             transfer tasks for cetacean species (DCLDE 2026
trained on the ReefSet data, and similarly a large          species, DCLDE 2026 ecotypes, DCLDE 2026
portion of the NOAA PIPAN labeled audio data                species-known bio and NOAA PIPAN whales). On
was used to train the Multispecies Whale model
(but the Multispecies Whale model does not in-                 6 In particular, Williams et al. (2025) evaluated the Surf-

clude classes or label sets for sei whales, an-             Perch model on ReefSet by training a linear layer using
thropomorphic noise, or unknown whale). The                 mini-batches and the Adam optimizer. In our experiments
                                                            we use scikit-learn’s LogisticRegression class, which
data for DCLDE 2026 is previously unseen for all            uses the L-BFGS optimizer and weight decay by default.


                                                                                                                       16

## Page 17

Perch 2.0: The Bittern Lesson for Bioacoustics



Table 5 | BEANS per-dataset results on tasks measuring accuracy.

                             esc50      watkins       bats       cbi       dogs        humbugdb    speech      Mean
     AVES-Bio                0.773       0.879       0.748     0.598      0.950          0.810     0.964       0.817
     BioLingual (FT)         0.908       0.894       0.766     0.744      0.971          0.817       –           –
     NatureLM-Audio          0.820       0.788         –       0.778        –            0.114       –           –
     Perch 1.0               0.800       0.855       0.718     0.757      0.942          0.739     0.853       0.809
     Perch 2.0 - Phase I     0.892       0.900       0.764     0.791      0.964          0.756     0.776       0.835
     Perch 2.0 (Peak., LP)   0.908       0.900       0.774     0.789      0.957          0.758     0.789       0.839
     Perch 2.0 (Peak., PP)   0.890       0.858       0.815     0.785      0.935          0.768     0.838       0.841
     Perch 2.0 (Rand., LP)   0.895       0.885       0.766     0.792      0.964          0.762     0.801       0.838
     Perch 2.0 (Rand., PP)   0.875       0.870       0.804     0.793      0.942          0.770     0.827       0.840

Table 6 | BEANS per-dataset results on tasks measuring mAP. ‘Peak‘ and ‘Rand‘ indicate peak-selected
vs. random window distilled models, ‘LP’ indicates linear probe, and ‘PP’ indicates prototypical probe.

                                     dcase     enabirds      hiceas       rfcx        hainan gibbons   Mean
           AVES-Bio                  0.392       0.555        0.629       0.13            0.284        0.398
           BioLingual (FT)           0.475       0.688        0.677      0.178            0.376        0.479
           NatureLM-Audio            0.058       0.314        0.336      0.025            0.005        0.148
           Perch 1.0                 0.283       0.603        0.502      0.232            0.146        0.353
           Perch 2.0 - Phase I       0.370       0.656        0.516      0.153            0.434        0.426
           Perch 2.0 (Peak., LP)     0.373       0.671        0.497      0.137            0.452        0.426
           Perch 2.0 (Peak., PP)     0.457       0.764        0.585       0.2             0.516        0.504
           Perch 2.0 (Rand., LP)     0.377       0.661        0.492      0.141            0.406        0.415
           Perch 2.0 (Rand., PP)     0.469       0.751        0.575      0.200            0.515        0.502


ReefSet, Perch 2.0 has an ROC-AUC of 0.981 ver-               whale-specific model in the linear probe, and thus
sus 0.986 from Surf Perch (which was trained                  would be recommended for generating embed-
directly on ReefSet). These results show that                 dings for cetacean-classification tasks.
the Perch 2.0 has outstanding performance for
transfer learning even in the marine acoustic envi-
ronments, and thus show that when doing trans-
fer learning or agile modeling, using Perch 2.0
as the embedding model would be expected to
provide a more efficient and high quality search
and classification workflow for similar types of
sounds. For the DCLDE data, if we use logits
from directly applying the Google Multispecies
model, the AUC-ROC is 0.612, but if using the em-
beddings from this model for few-shot learning,
the performance jumps to 0.954. The discrep-
ancy in performance in those two approaches
demonstrates the value of pretrained models as
foundational models that can be efficiently fine-
tuned for specific domains and classes, even if the
model’s supported label classes for logits have
lower performance. With that said, Perch 2.0
demonstrated superior performance against the


                                                                                                                       17

## Page 18

Perch 2.0: The Bittern Lesson for Bioacoustics




                      Table 7 | Label granularity

                       Model              Num Classes          BEANS Acc.          BEANS mAP
                       Perch 1.0               10932               0.809                0.353
                       XC: Species             10906               0.837                0.398
                       XC: Genus                2398               0.820                0.389
                       XC: Family               249                0.761                0.318
                       XC: Order                 41                0.608                0.217
                      Transfer learning performance of models trained on Xeno-Canto
                      alone, with training labels converted to different levels of granu-
                      larity.




Table 8 | Marine learning transfer tasks

 Model                                        DCLDE 2026                                 NOAA PIPAN       Reefset
                          Species            Ecotype    Known Bio Species
                         LP     CLS          LP    CLS   LP       CLS                     LP      CLS    LP      CLS
 Multispecies Whale    0.914       –       0.821       –      0.954         0.612        0.917*    –     0.855      –
 Surf Perch            0.947       –       0.903       –      0.984           –          0.899     –    0.986*      –
 Perch 1.0             0.968       –       0.931       –      0.981           –          0.905     –     0.970      –
 Perch 2.0             0.977       –       0.945       –      0.989           –          0.924     –     0.981      –
ROC-AUC of few shot transfer learning of Perch 2.0 against Perch 1.0 and pretrained models for Multispecies
Whale and Surf Perch for 𝑘 = 16 samples per class for training. (*) indicates the dataset was in the training
data for the model.




                                                                                                                        18
