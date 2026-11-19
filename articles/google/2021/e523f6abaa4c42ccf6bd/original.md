# Measuring and Improving Model-Moderator Collaboration using Uncertainty Estimation

Source: https://aclanthology.org/2021.woah-1.5.pdf

## Page 1

Measuring and Improving Model-Moderator Collaboration using
                           Uncertainty Estimation

    Ian D. Kivlichan∗               Zi Lin∗†                      Jeremiah Liu∗               Lucy Vasserman
         Jigsaw                  Google Research                 Google Research                  Jigsaw
kivlichan@google.com              lzi@google.com               jereliu@google.com lucyvasserman@google.com




                       Abstract                                based on their toxicity, with the goal of flagging a
                                                               collection of likely policy-violating content for hu-
     Content moderation is often performed by a                man experts to review (Etim, 2017). However, mod-
     collaboration between humans and machine
                                                               ern deep learning models have been shown to suffer
     learning models. However, it is not well
     understood how to design the collaborative
                                                               from reliability and robustness issues, especially
     process so as to maximize the combined                    in the face of the rich and complex sociolinguis-
     moderator-model system performance. This                  tic phenomena in real-world online conversations.
     work presents a rigorous study of this prob-              Examples include possibly generating confidently
     lem, focusing on an approach that incorpo-                wrong predictions based on spurious lexical fea-
     rates model uncertainty into the collaborative            tures (Wang and Culotta, 2020), or exhibiting un-
     process. First, we introduce principled met-              desired biases toward particular social subgroups
     rics to describe the performance of the col-
                                                               (Dixon et al., 2018). This has raised questions
     laborative system under capacity constraints
     on the human moderator, quantifying how ef-               about how current toxicity detection models will
     ficiently the combined system utilizes human              perform in realistic online environments, as well as
     decisions. Using these metrics, we conduct a              the potential consequences for moderation systems
     large benchmark study evaluating the perfor-              (Rainie et al., 2017).
     mance of state-of-the-art uncertainty models                 In this work, we study an approach to address
     under different collaborative review strategies.          these questions by incorporating model uncertainty
     We find that an uncertainty-based strategy con-
                                                               into the collaborative model-moderator system’s
     sistently outperforms the widely used strat-
     egy based on toxicity scores, and moreover                decision-making process. The intuition is that by
     that the choice of review strategy drastically            using uncertainty as a signal for the likelihood of
     changes the overall system performance. Our               model error, we can improve the efficiency and per-
     results demonstrate the importance of rigorous            formance of the collaborative moderation system
     metrics for understanding and developing ef-              by prioritizing the least confident examples from
     fective moderator-model systems for content               the model for human review. Despite a plethora
     moderation, as well as the utility of uncertainty         of uncertainty methods in the literature, there has
     estimation in this domain.1
                                                               been limited work studying their effectiveness in
                                                               improving the performance of human-AI collabo-
1    Introduction
                                                               rative systems with respect to application-specific
Maintaining civil discussions online is a persistent           metrics and criteria (Awaysheh et al., 2019; Dusen-
challenge for online platforms. Due to the sheer               berry et al., 2020; Jesson et al., 2020). This is es-
scale of user-generated text, modern content mod-              pecially important for the content moderation task:
eration systems often employ machine learning al-              real-world practice has unique challenges and con-
gorithms to automatically classify user comments               straints, including label imbalance, distributional
     ∗                                                         shift, and limited resources of human experts; how
      Equal contribution; authors listed alphabetically.
     †
      This work was done while Zi Lin was an AI resident at    these factors impact the collaborative system’s ef-
Google Research.                                               fectiveness is not well understood.
   1
     Complete code including metric implementations               In this work, we lay the foundation for the study
and experiments is available at http://github.
com/google/uncertainty-baselines/tree/                         of the uncertainty-aware collaborative content mod-
master/baselines/toxic_comments.                               eration problem. We first (1) propose rigorous met-

                                                          36
                       Proceedings of the Fifth Workshop on Online Abuse and Harms, pages 36–53
                           August 6, 2021. ©2021 Association for Computational Linguistics

## Page 2

rics Oracle-Model Collaborative Accuracy (OC-                 in collaboration with a human (Bansal et al., 2021).
Acc) and AUC (OC-AUC) to measure the perfor-                  Our work demonstrates this for a case where the
mance of the overall collaborative system under               collaboration procedure is decided over the full
capacity constraints on a simulated human modera-             dataset rather than per example: because of this,
tor. We also propose Review Efficiency, a intrinsic           Bansal et al. (2021)’s expected team utility does not
metric to measure a model’s ability to improve the            easily generalize to our setting. In particular, the
collaboration efficiency by selecting examples that           user chooses which classifier predictions to accept
need further review. Then, (2) we introduce a chal-           after receiving all of them rather than per example.
lenging data benchmark, Collaborative Toxicity                   Robustness to distribution shift has been applied
Moderation in the Wild (CoToMoD), for evaluating              to toxicity classification in other works (Adragna
the effectiveness of a collaborative toxic comment            et al., 2020; Koh et al., 2020), emphasizing the con-
moderation system. CoToMoD emulates the real-                 nection between fairness and robustness. Our work
istic train-deployment environment of a modera-               focuses on how these methods connect to the hu-
tion system, in which the deployment environment              man review process, and how uncertainty can lead
contains richer linguistic phenomena and a more               to better decision-making for a model collaborating
diverse range of topics than the training data, such          with a human. Along these lines, Dusenberry et al.
that effective collaboration is crucial for good sys-         (2020) analyzed how uncertainty affects optimal
tem performance (Amodei et al., 2016). Finally, (3)           decisions in a medical context, though again at the
we present a large benchmark study to evaluate the            level of individual examples rather than over the
performance of five classic and state-of-the-art un-          dataset.
certainty approaches on CoToMoD under two dif-
ferent moderation review approaches (based on the             3   Background: Uncertainty
uncertainty score and on the toxicity score, respec-              Quantification for Deep Toxicity
tively). We find that both the model’s predictive and             Classification
uncertainty quality contribute to the performance
of the final system, and that the uncertainty-based           Types of Uncertainty Consider modeling a tox-
review strategy outperforms the toxicity strategy             icity dataset D = {yi , xi }N
                                                                                          i=1 using a deep classi-
across a variety of models and range of human                 fier fW (x). Here the xi are example comments,
review capacities.                                            yi ∼ p∗ (y|xi ) are toxicity labels drawn from a
                                                              data generating process p∗ (e.g., the human anno-
2   Related Work                                              tation process), and W are the parameters of the
                                                              deep neural network. There are two distinct types
Our collaborative metrics draw on the idea of clas-           of uncertainty in this modeling process: data un-
sification with a reject option, or learning with ab-         certainty and model uncertainty (Sullivan, 2015;
stention (Bartlett and Wegkamp, 2008; Cortes et al.,          Liu et al., 2019). Data uncertainty arises from the
2016, 2018; Kompa et al., 2021). In this classifi-            stochastic variability inherent in the data generat-
cation scenario, the model has the option to reject           ing process p∗ . For example, the toxicity label yi
an example instead of predicting its label. The               for a comment can vary between 0 and 1 depending
challenge in connecting learning with abstention to           on raters’ different understandings of the comment
OC-Acc or OC-AUC is to account for how many                   or of the annotation guidelines. On the other hand,
examples have already been rejected. Specifically,            model uncertainty arises from the model’s lack of
the difficulty is that the metrics we present are all         knowledge about the world, commonly caused by
dataset-level metrics, i.e. the “reject” option is not        insufficient coverage of the training data. For exam-
at the level of individual examples, but rather a             ple, at evaluation time, the toxicity classifier may
set capacity over the entire dataset. Moreover, this          encounter neologisms or misspellings that did not
means OC-Acc and OC-AUC can be compared di-                   appear in the training data, making it more likely
rectly with traditional accuracy or AUC measures.             to make a mistake (van Aken et al., 2018). While
This difference in focus enables us to consider hu-           the model uncertainty can be reduced by training
man time as the limiting resource in the overall              on more data, the data uncertainty is inherent to
model-moderator system’s performance.                         the data generating process and is irreducible.
   One key point for our work is that the best model          Estimating Uncertainty A model that quantifies
(in isolation) may not yield the best performance             its uncertainty well should properly capture both

                                                         37

## Page 3

the data and the model uncertainties. To this end,           reason is that the collaborative systems use uncer-
a learned deep classifier fW (x) describes the data          tainty as a ranking score (to identify possibly wrong
uncertainty via its predictive probability, e.g.:            predictions), while metrics like Brier score only
                                                             measure the uncertainty’s ranking performance in-
         p(y|x, W ) = sigmoid(fW (x)),                       directly.

which is conditioned on the model parameter
W , and is commonly learned by minimizing the                                                 Uncertainty
Kullback-Leibler (KL) divergence between the                                                Uncertain Certain
model distribution p(y|x, W ) and the empirical                              Inaccurate       TP       FN
                                                               Accuracy
distribution of the data (e.g. by minimizing the                              Accurate        FP       TN
cross-entropy loss (Goodfellow et al., 2016)). On
the other hand, a deep classifier can quantify model         Figure 1: Confusion matrix for evaluating uncertainty
uncertainty by using probabilistic methods to learn          calibration. We describe the correspondence in the text.
the posterior distribution of the model parameters:
                                                                This motivates us to consider Calibration AUC,
                   W ∼ p(W ).                                a new class of calibration metrics that focus on the
                                                             uncertainty score uunc (x)’s ranking performance.
This distribution over W leads to a distribution over        This metric evaluates uncertainty estimation by re-
the predictive probabilities p(y|x, W ). As a result,        casting it as a binary prediction problem, where
at inference time, the model can sample model                the binary label is the model’s prediction error
weights {Wm }M  m=1 from the posterior distribution          I(f (xi ) 6= yi ), and the predictive score is the model
p(W ), and then compute the posterior sample of              uncertainty. This formulation leads to a confusion
predictive probabilities {p(y|x, Wm )}M   m=1 . This         matrix as shown in Figure 1 (Krishnan and Tickoo,
allows the model to express its model uncertainty            2020). Here, the four confusion matrix variables
through the variance
                      of the posterior distribution         take on new meanings: (1) True Positive (TP) cor-
Var p(y|x, W ) . Section 5 surveys popular proba-            responds to the case where the prediction is inaccu-
bilistic deep learning methods.                              rate and the model is uncertain, (2) True Negative
   In practice, it is convenient to compute a sin-           (TN) to the accurate and certain case, (3) False
gle uncertainty score capturing both types of un-            Negative (FN) to the inaccurate and certain case
certainty. To this end, we can first compute the             (i.e., over-confidence), and finally (4) False Positive
marginalized predictive probability:                         (FP) to the accurate and uncertain case (i.e., under-
                    Z                                        confidence). Now, consider having the model pre-
          p(y|x) = p(y|x, W )p(W ) dW                        dict its testing error using model uncertainty. The
                                                             precision (TP/(TP+FP)) measures the fraction of
which captures both types of uncertainty by                  inaccurate examples where the model is uncertain,
marginalizing the data uncertainty p(y|x, W ) over           recall (TP/(TP+FN)) measures the fraction of un-
the model uncertainty p(W ). We can thus quantify            certain examples where the model is inaccurate,
the overall uncertainty of the model by computing            and the false positive rate (FP/(FP+TN)) measures
the predictive variance of this binary distribution:         the fraction of under-confident examples among the
                                                             correct predictions. Thus, the model’s calibration
        uunc (x) = p(y|x) × (1 − p(y|x)).        (1)         performance can be measured by the area under the
                                                             precision-recall curve (Calibration AUPRC) and
Evaluating Uncertainty Quality A common ap-                  under the receiver operating characteristic curve
proach to evaluate a model’s uncertainty quality             (Calibration AUROC) for this problem. It is worth
is to measure its calibration performance, i.e.,             noting that the calibration AUPRC is closely re-
whether the model’s predictive uncertainty is in-            lated to the intrinsic metrics for the model’s col-
dicative of the predictive error (Guo et al., 2017).         laborative effectiveness: we discuss this in greater
As we shall see in experiments, traditional cali-            detail for the Review Efficiency in Section 4.1 and
bration metrics like the Brier score (Ovadia et al.,         Appendix A.2). This renders it especially suitable
2019) do not correlate well with the model per-              for evaluating model uncertainty in the context of
formance in collaborative prediction. One notable            collaborative content moderation.

                                                        38

## Page 4

4     The Collaborative Content Moderation                    OC-Acc measures the combined accuracy of this
      Task                                                    collaborative process, subject to a limited review
                                                              capacity α for the human oracle (i.e., the oracle can
Online content moderation is a collaborative pro-
                                                              process at most α × 100% of the total examples).
cess, performed by humans working in conjunction
                                                              Formally, given a dataset D = {(xi , yi )}ni=1 , for a
with machine learning models. For example, the
                                                              predictive model f (xi ) generating a review score
model can select a set of likely policy-violating
                                                              u(xi ), the Oracle-Model Collaborative Accuracy
posts for further review by human moderators. In
                                                              for example xi is
this work, we consider a setting where a neural                               (
model interacts with an “oracle” human moderator                               1                  if u(xi ) > q1−α
                                                              OC-Acc(xi |α) =                                      ,
with limited capacity in moderating online com-                                I(f (xi ) = yi )   otherwise
ments. Given a large number of examples {xi }ni=1 ,
the model first generates the predictive probability          Thus,    over the whole dataset, OC-Acc(α) =
                                                               1 Pn                                              th
p(y|xi ) and review score u(xi ) for each example.            n     i=1 OC-Acc(xi |α). Here q1−α is the (1 − α)
                                                              quantile of the model’s review scores {u(xi )}i=1n
Then, the model sends a pre-specified number of
these examples to human moderators according to               over the entire dataset. OC-Acc thus describes
the rankings of the review score u(xi ), and relies on        the performance of a collaborative system which
its prediction p(y|xi ) for the rest of the examples.         defers to a human oracle when the review score
In this work, we make the simplifying assumption              u(xi ) is high, and relies on the model prediction
that the human experts act like an oracle, correctly          otherwise, capturing the real-world usage and
labeling all comments sent by the model.                      performance of the underlying model in a way that
                                                              traditional metrics fail to.
4.1    Measuring the Performance of the                          However, as an accuracy-like metric, OC-Acc
       Collaborative Moderation System                        relies on a set threshold on the prediction score.
Machine learning systems for online content mod-              This limits the metric’s ability in describing model
eration are typically evaluated using metrics like            performance when compared to threshold-agnostic
accuracy or area under the receiver operating char-           metrics like AUC. Moreover, OC-Acc can be sensi-
acteristic curve (AUROC). These metrics reflect the           tive to the intrinsic class imbalance in the toxicity
origins of these systems in classification problems,          datasets, appearing overly optimistic for model pre-
such as for detecting / classifying online abuse,             dictions that are biased toward negative class, sim-
harassment, or toxicity (Yin et al., 2009; Dinakar            ilar to traditional accuracy metrics (Borkan et al.,
et al., 2011; Cheng et al., 2015; Wulczyn et al.,             2019). Therefore in practice, we prefer the AUC
2017). However, they do not capture the model’s               analogue of Oracle-Model Collaborative Accuracy,
ability to effectively collaborate with human mod-            which we term the Oracle-Model Collaborative
erators, or the performance of the resultant collabo-         AUC (OC-AUC). OC-AUC measures the same
rative system.                                                collaborative process as the OC-Acc, where the
   New metrics, both extrinsic and intrinsic (Mollá          model sends the predictions with the top α × 100%
and Hutchinson, 2003), are one of the core contribu-          of review scores. Then, similar to the standard
tions of this work. We introduce extrinsic metrics            AUC computation, OC-AUC sets up a collection
describing the performance of the overall model-              of classifiers with varying predictive score thresh-
moderator collaborative system (Oracle-Model Col-             olds, each of which has access to the oracle ex-
laborative Accuracy and AUC, analogous to the                 actly as for OC-Acc (Davis and Goadrich, 2006).
classic accuracy and AUC), and an intrinsic metric            Each of these classifiers sends the same set of ex-
focusing on the model’s ability to effectively collab-        amples to the oracle (since the review score u(x)
orate with human moderators (Review Efficiency),              is threshold-independent), and the oracle corrects
i.e., how well the model selects the examples in              model predictions when they are incorrect given
need of further review.                                       the threshold. The OC-AUC—both OC-AUROC
                                                              and OC-AUPRC—can then be calculated over this
Extrinsic Metrics: Oracle-model Collaborative
                                                              set of classifiers following the standard AUC algo-
Accuracy and AUC To capture the collabo-
                                                              rithms (Davis and Goadrich, 2006).
rative interaction between human moderators
and machine learning models, we first propose                 Intrinsic Metric: Review Efficiency The met-
Oracle-Model Collaborative Accuracy (OC-Acc).                 rics so far measure the performance of the over-

                                                         39

## Page 5

all collaborative system, which combines both the            dataset (Borkan et al., 2019)). This setup mirrors
model’s predictive accuracy and the model’s effec-           the real-world implementation of these methods,
tiveness in collaboration. To understand the source          where robust performance under changing data is
of the improvement, we also introduce Review Ef-             essential for proper deployment (Amodei et al.,
ficiency, an intrinsic metric focusing solely on the         2016).
model’s effectiveness in collaboration. Specifically,           Notably, CoToMoD contains two data chal-
Review Efficiency is the proportion of examples              lenges often encountered in practice: (1) Distri-
sent to the oracle for which the model prediction            butional Shift, i.e. the comments in the training
would otherwise have been incorrect. This can be             and deployment environments cover different time
thought of as the model’s precision in selecting in-         periods and surround different topics of interest
accurate examples for further review (TP/(TP+FP)             (Wikipedia pages vs. news articles). As the Civil-
in Figure 1).                                                Comments corpus is much larger in size, it contains
   Note that the system’s overall performance (mea-          a considerable collection of long-tail phenomena
sured by the oracle-model collaborative accuracy)            (e.g., neologisms, obfuscation, etc.) that appear
can be rewritten as a weighted sum of the model’s            less frequently in the training data. (2) Class Im-
original predictive accuracy and the Review Effi-            balance, i.e. the fact that most online content is not
ciency (RE):                                                 toxic (Cheng et al., 2017; Wulczyn et al., 2017).
                                                             This manifests in the datasets we use: roughly 2.5%
        OC-Acc(α) = Acc + α × RE(α)              (2)         (50,350 / 1,999,514) of the examples in the Civil-
                                                             Comments dataset, and 9.6% (21,384 / 223,549)
where RE(α) is the model’s review efficiency                 of the examples in Wikipedia Talk Corpus exam-
among all the examples whose review score u(xi )             ples are toxic (Wulczyn et al., 2017; Borkan et al.,
are greater than q1−α (i.e., those sent to human             2019). As we will show, failing to account for class
moderators). Thus, a model with better predictive            imbalance can severely bias model predictions to-
performance and higher review efficiency yields              ward the majority (non-toxic) class, reducing the
better performance in the overall system. The                effectiveness of the collaborative system.
benefits of review efficiency become more pro-
nounced as the review fraction α increases. We               5   Methods
derive Eq. (2) in Appendix B.
                                                             Moderation Review Strategy In measuring
4.2   CoToMoD: An Evaluation Benchmark                       model-moderator collaborative performance, we
      for Real-world Collaborative Moderation                consider two review strategies (i.e. using different
                                                             review scores u(x)). First, we experiment with
In a realistic industrial setting, toxicity detection
                                                             a common toxicity-based review strategy (Jigsaw,
models are often trained on a well-curated dataset
                                                             2019; Salganik and Lee, 2020). Specifically, the
with clean annotations, and then deployed to an
                                                             model sends comments for review in decreasing
environment that contains a more diverse range
                                                             order of the predicted toxicity score (i.e., the pre-
of sociolinguistic phenomena, and additionally ex-
                                                             dictive probability p(y|x)), equivalent to a review
hibits systematic shifts in the lexical and topical
                                                             score utox (x) = p(y|x). The second strategy is
distributions when compared to the training corpus.
                                                             uncertainty-based: given p(y|x), we use uncer-
   To this end, we introduce a challenging data
                                                             tainty as the review score, uunc (x) = p(y|x)(1 −
benchmark, Collaborative Toxicity Moderation in
                                                             p(y|x)) (recall Eq. (1)), so that the review score is
the Wild (CoToMoD), to evaluate the performance
                                                             maximized at p(y|x) = 0.5, and decreases toward
of collaborative moderation systems in a realis-
                                                             0 as p(x) approaches 0 or 1. Which strategy per-
tic environment. CoToMoD consists of a set of
                                                             forms best depends on the toxicity distribution in
train, test, and deployment environments: the train
                                                             the dataset and the available review capacity α.
and test environments consist of 200k comments
from Wikipedia discussion comments from 2004–                Uncertainty Models We evaluate the perfor-
2015 (the Wikipedia Talk Corpus (Wulczyn et al.,             mance of classic and the latest state-of-the-art
2017)), and the deployment environment consists              probabilistic deep learning methods on the Co-
of one million public comments appeared on ap-               ToMoD benchmark. We consider BERTbase as
proximately 50 English-language news sites across            the base model (Devlin et al., 2019), and select
the world from 2015–2017 (the CivilComments                  five methods based on their practical applicabil-

                                                        40

## Page 6

ity for transformer models. Specifically, we con-            pacities, with their review fractions (i.e., frac-
sider (1) Deterministic which computes the sig-              tion of total examples the model sends to
moid probability p(x) = sigmoid(logit(x)) of                 the moderator for further review) ranging over
a vanilla BERT model (Hendrycks and Gimpel,                  {0.001, 0.005, 0.01, 0.02, 0.05, 0.1, 0.15, 0.20}.
2017), (2) Monte Carlo Dropout (MC Dropout)                     Results on further uncertainty and collabora-
which estimates uncertainty using the Monte Carlo            tion metrics (Calibration AUROC, OC-Acc, OC-
average of p(x) from 10 dropout samples (Gal                 AUPRC, etc.) are in Appendix D.
and Ghahramani, 2016), (3) Deep Ensemble which
estimates uncertainty using the ensemble mean                6.1   Prediction and Calibration
of p(x) from 10 BERT models trained in paral-                Table 1 shows the performance of all uncertainty
lel (Lakshminarayanan et al., 2017), (4) Spectral-           methods evaluated on the testing (the Wikipedia
normalized Neural Gaussian Process (SNGP), a                 Talk corpus) and the deployment environments (the
recent state-of-the-art approach which improves a            CivilComments corpus).
BERT model’s uncertainty quality by transforming                First, we compare the uncertainty methods based
it into an approximate Gaussian process model (Liu           on the predictive and calibration AUC. As shown,
et al., 2020), and (5) SNGP Ensemble, which is the           for prediction, the ensemble models (both SNGP
Deep Ensemble using SNGP as the base model.                  Ensemble and Deep Ensemble) provide the best
                                                             performance, while the SNGP Ensemble and MC
Learning Objective To address class imbalance,               Dropout perform best for uncertainty calibration.
we consider combining the uncertainty methods                Training with focal loss systematically improves
with Focal Loss (Lin et al., 2017). Focal loss re-           the model prediction under class imbalance (im-
shapes the loss function to down-weight “easy”               proving the predictive AUC), while incurring a
negatives (i.e. non-toxic examples), thereby focus-          trade-off with the model’s calibration quality (i.e.
ing training on a smaller set of more difficult ex-          decreasing the calibration AUC).
amples, and empirically leading to improved pre-                Next, we turn to the model performance between
dictive and uncertainty calibration performance              the test and deployment environments. Across all
on class-imbalanced datasets (Lin et al., 2017;              methods, we observe a significant drop in predic-
Mukhoti et al., 2020). We focus our attention on             tive performance (∼ 0.28 for AUROC and ∼ 0.13
focal loss (rather than other approaches to class im-        for AUPRC), and a less pronounced, but still notice-
balance) because of how this impact on calibration           able drop in uncertainty calibration (∼ 0.05 for Cal-
interacts with our moderation review strategies.             ibration AUPRC). Interestingly, focal loss seems
6   Benchmark Experiments                                    to mitigate the drop in predictive performance, but
                                                             also slightly exacerbates the drop in uncertainty
We first examine the prediction and calibration per-         calibration.
formance of the uncertainty models alone (Section               Lastly, we observe a counter-intuitive improve-
6.1). For prediction, we compute the predictive              ment in the non-AUC metrics (i.e., accuracy and
accuracy (Acc) and the predictive AUC (both AU-              Brier score) in the out-of-domain deployment en-
ROC and AUPRC). For uncertainty, we compute                  vironment. This is likely due to their sensitivity
the Brier score (i.e., the mean squared error be-            to class imbalance (recall that toxic examples are
tween true labels and predictive probabilities, a            slightly less rare in CivilComments). As a result,
standard uncertainty metric), and also the Calibra-          these classic metrics tend to favor model predic-
tion AUPRC (Section 3).                                      tions biased toward the negative class, and therefore
   We then evaluate the models’ collaboration                are less suitable for evaluating model performance
performance under both the uncertainty- and                  in the context of toxic comment moderation.
the toxicity-based review strategies (Section 6.2).
For each model-strategy combination, we mea-                 6.2   Collaboration Performance
sure the model’s collaboration ability by com-               Figure 2 and 3 show the Oracle-model Collabo-
puting Review Efficiency, and evaluate the per-              rative AUROC (OC-AUROC) of the overall col-
formance of the overall collaborative system us-             laborative system, and Figure 4 shows the Review
ing Oracle-Model Collaborative AUROC (OC-                    Efficiency of uncertainty models. Both the toxicity-
AUROC). We evaluate all collaborative metrics                based (dashed line) and uncertainty-based review
over a range of human moderator review ca-                   strategies (solid line) are included.

                                                        41

## Page 7

T ESTING E NV (W IKIPEDIA TALK )                                             D EPLOYMENT E NV (C IVIL C OMMENTS )
          M ODEL                        AUROC ↑      AUPRC ↑        ACC . ↑   B RIER ↓   C ALIB . AUPRC ↑             AUROC ↑        AUPRC ↑      ACC . ↑   B RIER ↓    C ALIB . AUPRC ↑
          D ETERMINISTIC                 0.9734        0.8019       0.9231    0.0548         0.4053                       0.7796      0.6689      0.9628    0.0246          0.3581
          SNGP                           0.9741        0.8029       0.9233    0.0548         0.4063                       0.7695      0.6665      0.9640    0.0253          0.3660
 XENT     MC D ROPOUT                    0.9729        0.8006       0.9274    0.0508         0.4020                       0.7806      0.6727      0.9671    0.0241          0.3707
          D EEP E NSEMBLE                0.9738        0.8074       0.9231    0.0544         0.4045                       0.7849      0.6741      0.9625    0.0242          0.3484
          SNGP E NSEMBLE                 0.9741        0.8045       0.9226    0.0549         0.4158                       0.7749      0.6719      0.9633    0.0248          0.3655
          D ETERMINISTIC                 0.9730        0.8036       0.9476    0.0628         0.3804                       0.8013      0.6766      0.9795    0.0377          0.3018
          SNGP                           0.9736        0.8076       0.9455    0.0388         0.3885                       0.8003      0.6820      0.9784    0.0264          0.3181
 F OCAL
          MC D ROPOUT                    0.9741        0.8076       0.9472    0.0622         0.3890                       0.8009      0.6790      0.9790    0.0360          0.3185
          D EEP E NSEMBLE                0.9735        0.8077       0.9479    0.0639         0.3840                       0.8041      0.6814      0.9795    0.0381          0.3035
          SNGP E NSEMBLE                 0.9742        0.8122       0.9467    0.0379         0.3846                       0.8002      0.6827      0.9790    0.0266          0.3212


Table 1: Metrics for models evaluated on the testing environment (the Wikipedia Talk corpus, left) and deployment
environment (the CivilComments corpus, right). XENT (top) and Focal (bottom) indicate models trained with
cross-entropy and focal losses, respectively. The best metric values for each loss function are shown in bold.


                                      Oracle-Model Collaborative AUROC (XENT In-Domain)                            Oracle-Model Collaborative AUROC (Focal In-Domain)
                              1.000                                                                        1.000
                                             Deterministic                                                                 Deterministic
                                             SNGP                                                                          SNGP
                              0.995
                                             MC Dropout                                                    0.995           MC Dropout
                                             Deep Ensemble                                                                 Deep Ensemble
                              0.990          SNGP Ensemble                                                 0.990           SNGP Ensemble

                   OC-AUROC   0.985                                                             OC-AUROC   0.985

                              0.980                                                                        0.980

                              0.975                                                                        0.975

                                      10−3                   10−2              10−1                                10−3                    10−2             10−1
                                                       Revie− fraction α                                                             Review raction α

Figure 2: Semilog plot of oracle-model collaborative AUROC as a function of review fraction (the proportion
of comments the model can send for human/oracle review), trained with cross-entropy (XENT, left) or focal
loss (right) and evaluated on the Wikipedia Talk corpus (i.e., the in-domain testing environment). Solid line:
uncertainty-based review strategy. Dashed line: toxicity-based review strategy. The best performing method is the
SNGP Ensemble trained with focal loss and uses the uncertainty-based strategy.

Effect of Review Strategy For the AUC perfor-                                                        of the toxicity distribution of the data on the best
mance of the collaborative system, the uncertainty-                                                  review strategy: because the proportion of toxic
based review strategy consistently outperforms the                                                   examples is much lower in CivilComments than
toxicity-based review strategy. For example, in the                                                  in the Wikipedia Talk Corpus, the cross-over be-
in-domain environment (Wikipedia Talk corpus),                                                       tween the uncertainty and toxicity review strategies
using the uncertainty- rather than toxicity-based                                                    correspondingly occurs at lower review fractions.
review strategy yields larger OC-AUROC improve-                                                      Finally, it is important to note that this advantage
ments than any modeling change; this holds across                                                    in review efficiency does not directly translate to
all measured review fractions. We see a similar                                                      improvements for the overall system. For example,
trend for OC-AUPRC (Appendix Figure 7-8).                                                            the OC-AUCs using the toxicity strategy are still
   The trend in Review Efficiency (Figure 4) pro-                                                    lower than those with the uncertainty strategy even
vides a more nuanced view to this picture. As                                                        for high review fractions.
shown, the efficiency of the toxicity-based strategy
starts to improve as the review fraction increases,                                                  Effect of Modeling Approach Recall that the
leading to a cross-over with the uncertainty-based                                                   performance of the overall collaborative system is
strategy at high fractions. This is likely caused                                                    the result of the model performance in both predic-
by the fact that in toxicity classification, the false                                               tion and calibration, e.g. Eq. (2). As a result, the
positive rate exceeds the false negative rate. There-                                                model performance in Section 6.1 translates to per-
fore sending a large number of positive predictions                                                  formance on the collaborative metrics. For exam-
eventually leads the collaborative system to capture                                                 ple, the ensemble methods (SNGP Ensemble and
more errors, at the cost of a higher review load on                                                  Deep Ensemble) consistently outperform on the
human moderators. We notice that this transition                                                     OC-AUC metrics due to their high performance in
occurs much earlier out-of-domain on CivilCom-                                                       predictive AUC and decent performance in calibra-
ments (Figure 4 right). This highlights the impact                                                   tion (Table 1). On the other hand, MC Dropout has

                                                                                             42

## Page 8

Oracle-Model Collaborative AUROC (XENT OO-Domain)                                  Oracle-Model Collaborative AUROC (Focal OO-Domain)
                         0.86                  Deterministic                                                0.86                  Deterministic
                                               SNGP                                                                               SNGP
                                               MC Dropout                                                                         MC Dropout
                         0.84                                                                               0.84
                                               Deep Ensemble                                                                      Deep Ensemble
                                               SNGP Ensemble                                                                      SNGP Ensemble

           OC-AUROC                                                                          OC-AUROC
                         0.82                                                                               0.82

                         0.80                                                                               0.80

                         0.78                                                                               0.78


                                        10−3                   10−2             10−1                                       10−3                   10−2            10−1
                                                         Review raction α                                                                   Review fraction α

Figure 3: Semilog plot of oracle-model collaborative AUROC as a function of review fraction, trained with cross-
entropy (XENT, left) or focal loss (right) and evaluated on CivilComments corpus (i.e., the out-of-domain deploy-
ment environment). Solid line: uncertainty-based review strategy. Dashed line: toxicity-based review strategy.
Training with focal rather than cross-entropy loss yields a large improvement. The best performing method is the
Deep Ensemble trained with focal loss and uses the uncertainty-based review strategy.
                                                Review Efficiency (XENT In-Domain)                                                 Review Efficie cy (XENT OO-Domain)
                                                                                                                     0.6
                                  0.5
                                                                                                                     0.5
                                  0.4




              Review Efficiency                                                                  Review Efficie cy
                                               Deterministic                                                         0.4          Deterministic
                                  0.3          SNGP                                                                               SNGP
                                               MC Dropout                                                            0.3          MC Dropout
                                               Deep Ensemble                                                                      Deep Ensemble
                                  0.2          SNGP Ensemble                                                                      SNGP Ensemble
                                                                                                                     0.2

                                  0.1                                                                                0.1

                                  0.0                                                                                0.0
                                        10−3                   10−2             10−1                                       10−3                   10−2            10−1
                                                         Review fracti n α                                                                  Review fractio α


Figure 4: Semilog plot of review efficiency as a function of review fraction, trained with cross-entropy and
evaluated on the Wikipedia Talk corpus (i.e., the in-domain testing environment, left) and CivilComments (i.e.,
the out-of-domain deployment environment, right). Solid line: uncertainty-based review strategy. Dashed line:
toxicity-based review strategy.

good calibration performance but sub-optimal pre-                                                tems subject to limited human review capacity. We
dictive AUC. As a result, it sometimes attains the                                               also proposed Review Efficiency, which quantifies
best Review Efficiency (e.g., Figure 4, right), but                                              how effectively a model utilizes human decisions.
never achieves the best overall OC-AUC. Finally,                                                 These metrics are distinct from classic measures
comparing between training objectives, the focal-                                                of predictive performance or uncertainty calibra-
loss-trained models tend to outperform their cross-                                              tion, and enable us to evaluate the performance
entropy-trained counterparts in OC-AUC, due to                                                   of the full collaborative system as a function of
the fact that focal loss tends to bring significant                                              human attention, as well as to understand how ef-
benefits to the predictive AUC (albeit at a small                                                ficiently the collaborative system utilizes human
cost to the calibration performance).                                                            decision-making. Moreover, though we focused
                                                                                                 here on measuring the combined system’s perfor-
7   Conclusion                                                                                   mance through metrics analogous to accuracy and
                                                                                                 AUC, it is trivial to extend these to other classic
In this work, we presented the problem of col-                                                   metrics like precision and recall.
laborative content moderation, and introduced Co-
ToMoD, a challenging benchmark for evaluating                                                       Using these new metrics, we evaluated the per-
the practical effectiveness of collaborative (model-                                             formance of a variety of models on the collabora-
moderator) content moderation systems. We pro-                                                   tive content moderation task. We considered two
posed principled metrics to quantify how effec-                                                  canonical strategies for collaborative review: one
tively a machine learning model and human (e.g. a                                                based on the toxicity scores, and a new one using
moderator) can collaborate. These include Oracle-                                                model uncertainty. We found that the uncertainty-
Model Collaborative Accuracy (OC-Acc) and AUC                                                    based review strategy outperforms the toxicity strat-
(OC-AUC), which measure analogues of the usual                                                   egy across a variety of models and range of human
accuracy or AUC for interacting human-AI sys-                                                    review capacities, yielding a > 30% absolute in-

                                                                                            43

## Page 9

crease in how efficiently the model uses human                 ture work. One key direction is to develop bet-
decisions and ∼ 0.01 and ∼ 0.05 absolute increases             ter review strategies than the ones discussed here:
in the collaborative system’s AUROC and AUPRC,                 though the uncertainty-based strategy outperforms
respectively. This merits further study and consid-            the toxicity-based one, there may be room for fur-
eration of this strategy’s use in content moderation.          ther improvement. Furthermore, constraints on the
The interaction between the data distribution and              moderation process may necessitate different re-
best review strategy demonstrated by the crossover             view strategies: for example, if content can only be
between the two strategies’ performance out-of-                removed with moderator approval, we could exper-
domain) emphasizes the implicit trade-off between              iment with a hybrid strategy which sends a mixture
false positives and false negatives in the two review          of high toxicity and high uncertainty content for
strategies: because toxicity is rare, prioritizing com-        human review. A second direction is to study how
ments for review in order of toxicity reduces the              these methods perform with real moderators: the
false positive rate while potentially increasing the           experiments in this work are computational and
false negative rate. By comparison, the uncertainty-           there may exist further challenges in practice. For
based review strategy treats false positives and neg-          example, the difficulty of rating a comment can de-
atives more evenly. Further study is needed to clar-           pend on the text itself in unexpected ways. Finally,
ify this interaction. Our work shows that the choice           a linked question is how to communicate uncer-
of review strategy drastically changes the collabo-            tainty and different review strategies to moderators:
rative system performance: evaluating and striving             simpler communicable strategies may be prefer-
to optimize only the model yields much smaller im-             able to more complex ones with better theoretical
provements than changing the review strategy, and              performance.
misses major opportunities to improve the overall
system.                                                        Acknowledgements
   Though the results presented in the current pa-             The authors would like to thank Jeffrey Sorensen
per are encouraging, there remain important chal-              for extensive feedback on the manuscript, and
lenges for uncertainty modeling in the domain of               Nitesh Goyal, Aditya Gupta, Luheng He, Balaji
toxic content moderation. In particular, dataset               Lakshminarayanan, Alyssa Lees, and Jie Ren for
bias remains a significant issue: statistical corre-           helpful comments and discussions.
lation between the annotated toxicity labels and
various surface-level cues may lead models to learn
                                                               References
to overly rely on e.g. lexical or dialectal patterns
(Zhou et al., 2021). This could cause the model to             Robert Adragna, Elliot Creager, David Madras, and
produce high-confidence mispredictions for com-                  Richard Zemel. 2020. Fairness and robustness in
                                                                 invariant learning: A case study in toxicity classi-
ments containing these cues (e.g., reclaimed words               fication. arXiv preprint arXiv:2011.06485.
or counter-speech), resulting in a degradation in
calibration performance in the deployment envi-                Betty van Aken, Julian Risch, Ralf Krestel, and Alexan-
                                                                 der Löser. 2018. Challenges for toxic comment clas-
ronment (cf. Table 1). Surprisingly, the standard                sification: An in-depth error analysis. In Proceed-
debiasing techniques we experimented in this work                ings of the 2nd Workshop on Abusive Language On-
(specifically, focal loss (Karimi Mahabadi et al.,               line (ALW2), pages 33–42, Brussels, Belgium. Asso-
2020)) only exacerbated this decline in calibration              ciation for Computational Linguistics.
performance. This suggests that naively applying               Dario Amodei, Chris Olah, Jacob Steinhardt, Paul
debiasing techniques may incur unexpected nega-                  Christiano, John Schulman, and Dan Mané. 2016.
tive impacts on other aspects of the moderation sys-             Concrete problems in ai safety. arXiv preprint
tem. Further research is needed into modeling ap-                arXiv:1606.06565.
proaches that can achieve robust performance both              Abdullah Awaysheh, Jeffrey Wilcke, François Elvinger,
in prediction and in uncertainty calibration under               Loren Rees, Weiguo Fan, and Kurt L. Zimmerman.
data bias and distributional shift (Nam et al., 2020;            2019. Review of Medical Decision Support and
                                                                 Machine-Learning Methods. Veterinary Pathology,
Utama et al., 2020; Du et al., 2021; Yaghoobzadeh                56(4):512–525.
et al., 2021; Bao et al., 2021; Karimi Mahabadi
et al., 2020).                                                 Gagan Bansal, Besmira Nushi, Ece Kamar, Eric
                                                                 Horvitz, and Daniel S. Weld. 2021. Is the most ac-
  There exist several important directions for fu-               curate ai the best teammate? optimizing ai for team-

                                                          44

## Page 10

work. Proceedings of the AAAI Conference on Arti-              Technologies, Volume 1 (Long and Short Papers),
  ficial Intelligence, 35(13):11405–11414.                       pages 4171–4186, Minneapolis, Minnesota. Associ-
                                                                 ation for Computational Linguistics.
Yujia Bao, Shiyu Chang, and Regina Barzilay. 2021.
  Predict then interpolate: A simple algorithm to learn        Karthik Dinakar, Roi Reichart, and Henry Lieberman.
  stable classifiers. In International Conference on             2011. Modeling the detection of textual cyberbully-
  Machine Learning. PMLR.                                        ing. Proceedings of the International AAAI Confer-
                                                                 ence on Web and Social Media, 5(1).
Peter L. Bartlett and Marten H. Wegkamp. 2008. Clas-
  sification with a reject option using a hinge loss.          Lucas Dixon, John Li, Jeffrey Sorensen, Nithum Thain,
  Journal of Machine Learning Research, 9(59):1823–              and Lucy Vasserman. 2018. Measuring and mitigat-
  1840.                                                          ing unintended bias in text classification. In Pro-
                                                                 ceedings of the 2018 AAAI/ACM Conference on AI,
Daniel Borkan, Lucas Dixon, Jeffrey Sorensen, Nithum             Ethics, and Society, AIES ’18, page 67–73, New
  Thain, and Lucy Vasserman. 2019. Nuanced metrics               York, NY, USA. Association for Computing Machin-
  for measuring unintended bias with real data for text          ery.
  classification. CoRR, abs/1903.04561.
                                                               Mengnan Du, Varun Manjunatha, Rajiv Jain, Ruchi
Justin Cheng, Michael Bernstein, Cristian Danescu-              Deshpande, Franck Dernoncourt, Jiuxiang Gu, Tong
   Niculescu-Mizil, and Jure Leskovec. 2017. Any-               Sun, and Xia Hu. 2021. Towards interpreting and
   one can become a troll: Causes of trolling behavior          mitigating shortcut learning behavior of NLU mod-
   in online discussions. In Proceedings of the 2017            els. CoRR, abs/2103.06922.
  ACM Conference on Computer Supported Coopera-
   tive Work and Social Computing, CSCW ’17, page              Michael W. Dusenberry, Dustin Tran, Edward Choi,
  1217–1230, New York, NY, USA. Association for                  Jonas Kemp, Jeremy Nixon, Ghassen Jerfel, Kather-
   Computing Machinery.                                          ine Heller, and Andrew M. Dai. 2020. Analyzing
                                                                 the role of model uncertainty for electronic health
Justin Cheng, Cristian Danescu-Niculescu-Mizil, and              records. In Proceedings of the ACM Conference on
  Jure Leskovec. 2015. Antisocial behavior in online             Health, Inference, and Learning, CHIL ’20, pages
   discussion communities. Proceedings of the Interna-           204–213, New York, NY, USA. Association for
   tional AAAI Conference on Web and Social Media,               Computing Machinery.
   9(1).
                                                               Bassey Etim. 2017. The times sharply increases arti-
Corinna Cortes, Giulia DeSalvo, Claudio Gentile,                 cles open for comments, using google’s technology.
  Mehryar Mohri, and Scott Yang. 2018. Online                    The New York Times, 13.
  learning with abstention. In Proceedings of the
                                                               Yarin Gal and Zoubin Ghahramani. 2016. Dropout as
  35th International Conference on Machine Learn-
                                                                 a bayesian approximation: Representing model un-
  ing, volume 80 of Proceedings of Machine Learn-
                                                                 certainty in deep learning. In Proceedings of The
  ing Research, pages 1059–1067, Stockholmsmässan,
                                                                 33rd International Conference on Machine Learn-
  Stockholm Sweden. PMLR.
                                                                 ing, volume 48 of Proceedings of Machine Learning
Corinna Cortes, Giulia DeSalvo, and Mehryar Mohri.               Research, pages 1050–1059, New York, New York,
  2016. Learning with rejection. In Algorithmic                  USA. PMLR.
  Learning Theory - 27th International Conference,             Ian Goodfellow, Yoshua Bengio, and Aaron Courville.
  ALT 2016, Proceedings, Lecture Notes in Computer                2016. Deep Learning. MIT Press. http://www.
  Science (including subseries Lecture Notes in Artifi-           deeplearningbook.org.
  cial Intelligence and Lecture Notes in Bioinformat-
  ics), pages 67–82. Springer Verlag. 27th Interna-            Chuan Guo, Geoff Pleiss, Yu Sun, and Kilian Q. Wein-
  tional Conference on Algorithmic Learning Theory,              berger. 2017. On calibration of modern neural net-
  ALT 2016 ; Conference date: 19-10-2016 Through                 works. In Proceedings of the 34th International
  21-10-2016.                                                    Conference on Machine Learning, volume 70 of
                                                                 Proceedings of Machine Learning Research, pages
Jesse Davis and Mark Goadrich. 2006. The relation-               1321–1330. PMLR.
   ship between precision-recall and roc curves. In
   Proceedings of the 23rd International Conference on         Dan Hendrycks and Kevin Gimpel. 2017. A baseline
   Machine Learning, ICML ’06, page 233–240, New                 for detecting misclassified and out-of-distribution
   York, NY, USA. Association for Computing Machin-              examples in neural networks. In 5th International
   ery.                                                          Conference on Learning Representations, ICLR
                                                                 2017, Toulon, France, April 24-26, 2017, Confer-
Jacob Devlin, Ming-Wei Chang, Kenton Lee, and                    ence Track Proceedings. OpenReview.net.
   Kristina Toutanova. 2019. BERT: Pre-training of
   deep bidirectional transformers for language under-         Andrew Jesson, Sören Mindermann, Uri Shalit, and
   standing. In Proceedings of the 2019 Conference               Yarin Gal. 2020. Identifying Causal-Effect Infer-
   of the North American Chapter of the Association              ence Failure with Uncertainty-Aware Models. In
   for Computational Linguistics: Human Language                 Advances in Neural Information Processing Systems,

                                                          45

## Page 11

volume 33, pages 11637–11649. Curran Associates,               Reusable?, Evalinitiatives ’03, page 43–50, USA.
  Inc.                                                           Association for Computational Linguistics.
Jigsaw. 2019. How latin america’s second largest so-           Jishnu Mukhoti, Viveka Kulharia, Amartya Sanyal, Stu-
   cial platform moderates more than 150k comments                art Golodetz, Philip Torr, and Puneet Dokania. 2020.
   a month. https://medium.com/jigsaw/how-                        Calibrating deep neural networks using focal loss.
  latin-americas-second-largest-social-                           In Advances in Neural Information Processing Sys-
  platform-moderates-more-than-150k-                              tems, volume 33, pages 15288–15299. Curran Asso-
  comments-a-month-df0d8a3ac242. Accessed:                        ciates, Inc.
  2021-04-26.
                                                               Mahdi Pakdaman Naeini, Gregory F. Cooper, and Mi-
Rabeeh Karimi Mahabadi, Yonatan Belinkov, and                   los Hauskrecht. 2015. Obtaining well calibrated
  James Henderson. 2020. End-to-end bias mitiga-                probabilities using bayesian binning. In Proceed-
  tion by modelling biases in corpora. In Proceedings           ings of the Twenty-Ninth AAAI Conference on Artifi-
  of the 58th Annual Meeting of the Association for             cial Intelligence, AAAI’15, page 2901–2907. AAAI
  Computational Linguistics, pages 8706–8716, On-               Press.
  line. Association for Computational Linguistics.
                                                               Junhyun Nam, Hyuntak Cha, Sungsoo Ahn, Jaeho
Pang Wei Koh, Shiori Sagawa, Henrik Mark-                        Lee, and Jinwoo Shin. 2020. Learning from fail-
  lund, Sang Michael Xie, Marvin Zhang, Akshay                   ure: De-biasing classifier from biased classifier. In
  Balsubramani, Weihua Hu, Michihiro Yasunaga,                   Advances in Neural Information Processing Systems,
  Richard Lanas Phillips, Sara Beery, et al. 2020.               volume 33, pages 20673–20684. Curran Associates,
  Wilds: A benchmark of in-the-wild distribution                 Inc.
  shifts. arXiv preprint arXiv:2012.07421.
                                                               Yaniv Ovadia, Emily Fertig, Jie Ren, Zachary Nado,
Benjamin Kompa, Jasper Snoek, and Andrew L. Beam.                D. Sculley, Sebastian Nowozin, Joshua Dillon, Bal-
  2021. Second opinion needed: communicating un-                 aji Lakshminarayanan, and Jasper Snoek. 2019. Can
  certainty in medical machine learning. npj Digital             you trust your model’s uncertainty? evaluating
  Medicine, 4(1):4.                                              predictive uncertainty under dataset shift. In Ad-
Ranganath Krishnan and Omesh Tickoo. 2020. Im-                   vances in Neural Information Processing Systems,
  proving model calibration with accuracy versus un-             volume 32. Curran Associates, Inc.
  certainty optimization. Advances in Neural Informa-
                                                               Lee Rainie, Janna Anderson, and Jonathan Albright.
  tion Processing Systems.
                                                                 2017. The Future of Free Speech, Trolls, Anonymity
Balaji Lakshminarayanan, Alexander Pritzel, and                  and Fake News Online.
  Charles Blundell. 2017. Simple and scalable predic-
  tive uncertainty estimation using deep ensembles. In         Matthew J. Salganik and Robin C. Lee. 2020. To
  Advances in Neural Information Processing Systems,            apply machine learning responsibly, we use it in
  volume 30. Curran Associates, Inc.                            moderation. https://open.nytimes.com/to-
                                                                 apply-machine-learning-responsibly-
Tsung-Yi Lin, Priya Goyal, Ross Girshick, Kaiming                we-use-it-in-moderation-d001f49e0644/.
  He, and Piotr Dollar. 2017. Focal loss for dense ob-           Accessed: 2021-04-26.
  ject detection. In Proceedings of the IEEE Interna-
  tional Conference on Computer Vision (ICCV).                 T. J. Sullivan. 2015. Introduction to uncertainty quan-
                                                                  tification. Springer.
Jeremiah Liu, Zi Lin, Shreyas Padhy, Dustin Tran,
   Tania Bedrax Weiss, and Balaji Lakshminarayanan.            Prasetya Ajie Utama, Nafise Sadat Moosavi, and Iryna
   2020. Simple and principled uncertainty estimation            Gurevych. 2020. Towards debiasing NLU models
   with deterministic deep learning via distance aware-          from unknown biases. In Proceedings of the 2020
   ness. In Advances in Neural Information Processing            Conference on Empirical Methods in Natural Lan-
   Systems, volume 33, pages 7498–7512. Curran Asso-             guage Processing (EMNLP), pages 7597–7610, On-
   ciates, Inc.                                                  line. Association for Computational Linguistics.

Jeremiah Liu, John Paisley, Marianthi-Anna                     Zhao Wang and Aron Culotta. 2020. Identifying spu-
   Kioumourtzoglou, and Brent Coull. 2019. Ac-                   rious correlations for robust text classification. In
   curate uncertainty estimation and decomposition               Findings of the Association for Computational Lin-
   in ensemble learning. In Advances in Neural                   guistics: EMNLP 2020, pages 3431–3440, Online.
   Information Processing Systems, volume 32. Curran             Association for Computational Linguistics.
   Associates, Inc.
                                                               Ellery Wulczyn, Nithum Thain, and Lucas Dixon. 2017.
Diego Mollá and Ben Hutchinson. 2003. Intrinsic ver-             Ex machina: Personal attacks seen at scale. In Pro-
  sus extrinsic evaluations of parsing systems. In                ceedings of the 26th International Conference on
  Proceedings of the EACL 2003 Workshop on Eval-                 World Wide Web, WWW ’17, pages 1391–1399, Re-
  uation Initiatives in Natural Language Processing:              public and Canton of Geneva, CHE. International
  Are Evaluation Methods, Metrics and Resources                   World Wide Web Conferences Steering Committee.

                                                          46

## Page 12

Yadollah Yaghoobzadeh, Soroush Mehri, Remi Ta-
  chet des Combes, T. J. Hazen, and Alessandro Sor-
  doni. 2021. Increasing robustness to spurious cor-
  relations using forgettable examples. In Proceed-
  ings of the 16th Conference of the European Chap-
  ter of the Association for Computational Linguistics:
  Main Volume, pages 3319–3332, Online. Associa-
  tion for Computational Linguistics.
Dawei Yin, Zhenzhen Xue, Liangjie Hong, Brian D
  Davison, April Kontostathis, and Lynne Edwards.
  2009. Detection of harassment on web 2.0. Pro-
  ceedings of the Content Analysis in the WEB, 2:1–7.
Xuhui Zhou, Maarten Sap, Swabha Swayamdipta,
  Yejin Choi, and Noah Smith. 2021. Challenges in au-
  tomated debiasing for toxic language detection. In
  Proceedings of the 16th Conference of the European
  Chapter of the Association for Computational Lin-
  guistics: Main Volume, pages 3143–3155, Online.
  Association for Computational Linguistics.




                                                          47

## Page 13

A     Details on Metrics                                         Similarly, we can also define the analog of re-
                                                              call for the calibration task, which we term Review
A.1    Expected Calibration Error                             Effectiveness:
For completeness, we include a definition of the ex-
pected calibration error (ECE) (Naeini et al., 2015)
                                                                                                   T Pα
here. We use the ECE as a comparison for the                        ReviewEffectiveness(α) =               .
                                                                                               T Pα + F Nα
uncertainty calibration performance alongside the
Brier score in the tables in Appendix D.
   ECE can be computed by discretizes the proba-              Review Effectiveness is also a valid intrinsic metric
bility range [0, 1] into a set of B bins, and computes        for the model’s collaboration effectivess. It mea-
the weighted average of the difference between                sures the proportion of incorrect model predictions
confidence (the mean probability within each bin)             that were successfully corrected using the review
and the accuracy (the fraction of predictions within          strategy. (We visualize model performance in Re-
each bin that are correct),                                   view Effectiveness in Section D.)

                 B
                                                                 To this end, the calibration AUPRC can be un-
                 X     nb                                     derstood as the area under the Review Efficiency
        ECE =             |conf(b) − acc(b)|,     (3)
                       N                                      v.s. Review Effectiveness curve, with the usual
                 b=1
                                                              classification threshold replaced by the review ca-
where acc(b) and conf(b) denote the accuracy and              pacity α. Therefore, calibration AUPRC serves
confidence for bin b, respectively,Pnb is the number          as a threshold-agnostic metric that captures the
of examples in bin b, and N = b nb is the total               model’s intrinsic performance in collaboration ef-
number of examples.                                           fectiveness.

A.2    Connection between Calibration AUPRC
       and Collaboration Metrics                              A.3    Further Discussion
As discussed in Section 3, Calibration AUPRC is               For the uncertainty-based review, an important
an especially suitable metric for measuring model             question is whether classic uncertainty metrics
uncertainty in the context of collaborative content           like Brier score capture good model-moderator
moderation, due to its close connection with the              collaborative efficiency. The SNGP Ensemble’s
intrinsic metrics for the model’s collaboration ef-           good performance contrasts with its poorer Brier
fectiveness.                                                  score (Table 1). By comparison, the calibration
   Specifically, the Review Efficiency metric (in-            AUPRC successfully captures this good perfor-
troduced in Section 4.1) can be understood as the             mance, and is highest for that model. More gen-
analog of precision for the calibration task. To              erally, the low-review fraction review efficiency
see this, recall the four confusion matrix variables          with cross-entropy is exactly captured by the cal-
introduced in Figure 1: (1) True Positive (TP) cor-           ibration AUPRC (same ordering for the two mea-
responds to the case where the prediction is inaccu-          sures). This correspondence is not perfect: though
rate and the model is uncertain, (2) True Negative            the SNGP Ensemble with focal loss has the highest
(TN) to the accurate and certain case, (3) False              review efficiency overall, its calibration AUPRC is
Negative (FN) to the inaccurate and certain case              lower than the MC Dropout or SNGP models (mod-
(i.e., over-confidence), and finally (4) False Posi-          els with next highest review efficiencies). This may
tive (FP) to the accurate and uncertain case (i.e.,           reflect the reshaping effect of focal loss on SNGP’s
under-confidence).                                            calibration (explored in Appendix C). Overall, cal-
   Then, given a review capacity constraint α, we             ibration AUPRC much better captures the relation-
see that                                                      ship between collaborative ability and calibration
                                    T Pα                      than do classic calibration metrics like Brier score
      ReviewEfficiency(α) =                  ,                (or ECE, see Appendix D). This is because classic
                                 T Pα + F Pα
                                                              calibration metrics are population-level averages,
which measures the proportion of examples that                whereas calibration AUPRC measures the ranking
were sent to human moderator that would otherwise             of the predictions, and is thus more closely linked
be classified incorrectly.                                    to the review order problem.

                                                         48

## Page 14

B   Connecting Review Efficiency and                           in-domain and Figure 6 shows them out-of-domain.
    Collaborative Accuracy                                     We see that focal loss fundamentally changes the
                                                               models’ uncertainty behavior, systematically shift-
In this appendix, we derive Eq. (2) from the main
                                                               ing the uncertainty curves from overconfidence
paper, which connects the Review Efficiency and
                                                               (the lower right, below the diagonal) and toward
Oracle-Collaborative Accuracy.
                                                               the calibration line (the diagonal). However, the
   Given a trained toxicity model, a review policy
                                                               exact pattern of change is model dependent. We
and a dataset, let us denote r as the event that an ex-
                                                               find that the deterministic model with focal loss
ample gets reviewed, and c as the event that model
                                                               is over-confident for predictions under 0.5, and
prediction is correct. Now, assuming the model
                                                               under-confident above 0.5, while the SNGP models
sends α × 100% of examples for human review, we
                                                               are still over-confident, although to a lesser degree
have:
                                                               compared to using cross-entropy loss.
           Acc = P (c),        α = P (r).
                                                               D    Complete metric results
Also, we can write:                                    We give the results for the remaining collaborative
                 RE(α) = P (¬c|r)                      metrics not included in the main paper in this ap-
                                                       pendix. These give a comprehensive summary of
i.e., review efficiency RE(α) is the percentage of     the collaborative performance of the models evalu-
incorrect predictions among reviewed examples. ated in the paper. Table 2 and Table 3 give values
Finally:                                               for all review fraction-independent metrics, both
                                                       in- and out-of-domain, respectively. We did not
OC-Acc(α) = P (c ∩ ¬r) + P (c ∩ r) + P (¬c ∩ r) include the ECE and calibration AUROC in the
                                                       corresponding table in the main paper (Table 1)
i.e., an example is predicted correctly by the collab-
                                                       for simplicity. Similarly, Figures 9 and 7 show the
orative system if either the model prediction itself
                                                       in-domain results (the OC-Acc and OC-AUPRC),
is accurate (c∩¬r), or it was sent for human review
                                                       and the out-of-domain plots (in the same order,
(c ∩ r or ¬c ∩ r).
                                                       followed by Review Efficiency) are Figures 10
   The above expression of OC-Acc leads to two
                                                       through 12.
different decompositions of the OC-Acc. First,
                                                          The in- and out-of-domain OC-AUROC figures
     OC-Acc(α) = P (c ∩ ¬r) + P (r)                    are  included in the main paper as Figure 2 and
                                                       Figure 3, respectively; the in-domain Review Ef-
                  = P (c|¬r)P (¬r) + P (r)
                                                       ficiency is Figure 4. Additionally, we also report
                  = Acc(1 − α) ∗ (1 − α) + α,          results on the Review Effectiveness metric (intro-
                                                       duced in Section A.2) in Figures 13-14. Similiar
where Acc(1 − α) is the accuracy among the (1 −
                                                       to Review Efficiency, we find little difference in
α) × 100% examples that are not sent to human for
                                                       performance between different uncertainty models,
review.
                                                       and that the uncertainty-based policy outperforms
Alternatively, we can write
                                                       toxicity-based policy especially in the low review
        OC-Acc(α) = P (c) + P (¬c ∩ r)                 capacity setting.
                    = P (c) + P (¬c|r)P (r)
                    = Acc + RE(α) ∗ α,

which coincides with the expression in Eq. (2).

C    Reliability Diagrams for Deterministic
     and SNGP models
We study the effect of focal loss on calibration
quality for SNGP in further detail. We plot the re-
liability diagrams for the deterministic and SNGP
models trained with cross-entropy and focal cross-
entropy. Figure 5 shows the reliability diagrams

                                                          49

## Page 15

Deterministic + XENT                                        Deterministic + Focal                                            SNGP + XENT                                                    SNGP + Focal
           1.0                                                       1.0                                                          1.0                                                          1.0

           0.8                                                       0.8                                                          0.8                                                          0.8

           0.6                                                       0.6                                                          0.6                                                          0.6
Accuracy   0.4                                            Accuracy   0.4                                               Accuracy   0.4                                               Accuracy   0.4

           0.2                                                       0.2                                                          0.2                                                          0.2

           0.0                                                       0.0                                                          0.0                                                          0.0
                 0.0   0.2      0.4     0.6   0.8   1.0                    0.0     0.2    0.4     0.6   0.8      1.0                    0.0    0.2    0.4     0.6     0.8     1.0                     0.0     0.2    0.4     0.6   0.8   1.0
                                Confidence                                                Confidence                                                  Confidence                                                     Confidence


Figure 5: In-domain reliability diagrams for deterministic models and SNGP models with cross-entropy (XENT)
and focal cross-entropy.




                        Deterministic + XENT                                        Deterministic + Focal                                            SNGP + XENT                                                    SNGP + Focal
           1.0                                                       1.0                                                          1.0                                                          1.0

           0.8                                                       0.8                                                          0.8                                                          0.8

           0.6                                                       0.6                                                          0.6                                                          0.6
Accuracy   0.4                                            Accuracy   0.4                                               Accuracy   0.4                                               Accuracy   0.4

           0.2                                                       0.2                                                          0.2                                                          0.2

           0.0                                                       0.0                                                          0.0                                                          0.0
                 0.0   0.2      0.4     0.6   0.8   1.0                    0.0     0.2    0.4     0.6   0.8      1.0                    0.0    0.2    0.4     0.6     0.8     1.0                     0.0     0.2    0.4     0.6   0.8   1.0
                                Confidence                                                Confidence                                                  Confidence                                                     Confidence


Figure 6: Reliability diagrams for deterministic models and SNGP models with cross-entropy (XENT) and focal
cross-entropy on the CivilComments dataset.




                                      M ODEL (T EST )                 AUROC ↑             AUPRC ↑       ACC . ↑           ECE ↓               B RIER ↓     C ALIB . AUROC ↑                     C ALIB . AUPRC ↑
                                      D ETERMINISTIC                       0.9734         0.8019        0.9231          0.0245                0.0548                0.9230                                  0.4053
                                      SNGP                                 0.9741         0.8029        0.9233          0.0280                0.0548                0.9238                                  0.4063
                             XENT     MC D ROPOUT                          0.9729         0.8006        0.9274          0.0198                0.0508                0.9282                                  0.4020
                                      D EEP E NSEMBLE                      0.9738         0.8074        0.9231          0.0235                0.0544                0.9245                                  0.4045
                                      SNGP E NSEMBLE                       0.9741         0.8045        0.9226          0.0281                0.0549                0.9249                                  0.4158
                                      D ETERMINISTIC                       0.9730         0.8036        0.9476          0.1486                0.0628                0.9405                                  0.3804
                                      SNGP                                 0.9736         0.8076        0.9455          0.0076                0.0388                0.9385                                  0.3885
                             F OCAL
                                      MC D ROPOUT                          0.9741         0.8076        0.9472          0.1442                0.0622                0.9425                                  0.3890
                                      D EEP E NSEMBLE                      0.9735         0.8077        0.9479          0.1536                0.0639                0.9418                                  0.3840
                                      SNGP E NSEMBLE                       0.9742         0.8122        0.9467          0.0075                0.0379                0.9400                                  0.3846


Table 2: Metrics for models on the Wikipedia Talk corpus (in-domain testing environment), all numbers are av-
eraged over 10 model runs. XENT and Focal indicate models trained with the cross-entropy and focal losses,
respectively. The best metric values for each loss function are shown in bold.




                                      M ODEL (D EPLOYMENT )                  AUROC ↑         AUPRC ↑          ACC . ↑              ECE ↓        B RIER ↓     C ALIB . AUROC ↑                        C ALIB . AUPRC ↑
                                      D ETERMINISTIC                             0.7796        0.6689         0.9628               0.0128        0.0246              0.9412                                 0.3581
                                      SNGP                                       0.7695        0.6665         0.9640               0.0070        0.0253              0.9457                                 0.3660
                             XENT     MC D ROPOUT                                0.7806        0.6727         0.9671               0.0136        0.0241              0.9502                                 0.3707
                                      D EEP E NSEMBLE                            0.7849        0.6741         0.9625               0.0141        0.0242              0.9420                                 0.3484
                                      SNGP E NSEMBLE                             0.7749        0.6719         0.9633               0.0076        0.0248              0.9463                                 0.3655
                                      D ETERMINISTIC                             0.8013        0.6766         0.9795               0.1973        0.0377              0.9444                                 0.3018
                                      SNGP                                       0.8003        0.6820         0.9784               0.0182        0.0264              0.9465                                 0.3181
                             F OCAL
                                      MC D ROPOUT                                0.8009        0.6790         0.9790               0.1896        0.0360              0.9481                                 0.3185
                                      D EEP E NSEMBLE                            0.8041        0.6814         0.9795               0.1998        0.0381              0.9461                                 0.3035
                                      SNGP E NSEMBLE                             0.8002        0.6827         0.9790               0.0176        0.0266              0.9481                                 0.3212


Table 3: Metrics for models on the CivilComments corpus (out-of-domain deployment environment), all numbers
are averaged over 10 model runs. XENT and Focal indicate models trained with the cross-entropy and focal losses,
respectively. The best metric values for each loss function are shown in bold.


                                                                                                                   50

## Page 16

Oracle-Model Collaborative AUPRC (XENT In-Domain)                           Oracle-Model Collaborative AUPRC (Focal In-Domain)
                      1.000                                                                       1.000
                                      Deterministic                                                               Deterministic
                      0.975           SNGP                                                        0.975           SNGP
                      0.950           MC Dropout                                                  0.950           MC Dropout
                                      Deep Ensemble                                                               Deep Ensemble
                      0.925           SNGP Ensemble                                               0.925           SNGP Ensemble

           OC-AUPRC                                                                    OC-AUPRC
                      0.900                                                                       0.900
                      0.875                                                                       0.875
                      0.850                                                                       0.850
                      0.825                                                                       0.825
                      0.800                                                                       0.800
                               10−3                   10−2             10−1                                10−3                   10−2              10−1
                                                Revie− fraction α                                                            Review raction α

Figure 7: Oracle-model collaborative AUPRC as a function of review fraction, trained with cross-entropy (left)
or focal loss (right) and evaluated on Wikipedia Toxicity corpus (in-domain test environment). Solid Line:
uncertainty-based strategy. Dashed Line: toxicity-based strategy. Overall, the SNGP Ensemble with focal loss
using the uncertainty review performs best across all α. Restricted to cross-entropy loss, the Deep Ensemble us-
ing uncertainty-based review performs best until α ≈ 0.1, when some of the toxicity-based reviews (e.g. SNGP
Ensemble) begin to outperform it.



                               Oracle-Model Collaborative AUPRC (XENT OO-Domain)                           Oracle-Model Collaborative AUPRC (Focal OO-Domain)
                        0.80          Deterministic                                                 0.80          Deterministic
                                      SNGP                                                                        SNGP
                        0.78          MC Dropout                                                    0.78          MC Dropout
                                      Deep Ensemble                                                               Deep Ensemble
                        0.76          SNGP Ensemble                                                 0.76          SNGP Ensemble

             OC-AUPRC                                                                    OC-AUPRC
                        0.74                                                                        0.74
                        0.72                                                                        0.72
                        0.70                                                                        0.70
                        0.68                                                                        0.68
                        0.66                                                                        0.66
                               10−3                   10−2             10−1                                10−3                   10−2              10−1
                                                Review raction α                                                             Review fraction α

Figure 8: Oracle-model collaborative AUPRC as a function of review fraction, trained with cross-entropy (left) or
focal loss (right) and evaluated on CivilComments corpus (out-of-domain deployment environment). Solid Line:
uncertainty-based strategy. Dashed Line: toxicity-based strategy. Similar to the out-of-domain OC-AUROC
results in Figure 3, of the models trained with cross-entropy loss the Deep Ensemble performs best. Training with
focal loss yields a small baseline improvement, but surprisingly results in the SNGP Ensemble performing best.
The uncertainty-based review strategy uniformly outperforms toxicity-based review, though the difference is small
when training with focal loss.



                               Oracle-Model Collaborative Accuracy (XENT In-Domain)                        Oracle-Model Collaborative Accuracy (Focal In-Domain)
                        1.00                                                                        1.00
                                      Deterministic                                                               Deterministic
                        0.99          SNGP                                                          0.99          SNGP
                                      MC Dropout                                                                  MC Dropout
                        0.98                                                                        0.98
                                      Deep Ensemble                                                               Deep Ensemble
                        0.97          SNGP Ensemble                                                 0.97          SNGP Ensemble

             OC-Acc     0.96                                                             OC-Acc     0.96
                        0.95                                                                        0.95
                        0.94                                                                        0.94
                        0.93                                                                        0.93
                        0.92                                                                        0.92
                               1003                   1002             1001                                10−3                   10−2              10−1
                                                Re−iew fraction α                                                            Revie− fraction α

Figure 9: Oracle-model collaborative accuracy as a function of review fraction, trained with cross-entropy (left)
or focal loss (right) and evaluated on Wikipedia Toxicity corpus (in-domain test environment). Solid Line:
uncertainty-based strategy. Dashed Line: toxicity-based strategy. Focal loss yields a significant improvement,
equivalent to using a 10% review fraction with cross-entropy. For most review fractions (below α = 0.1), MC
Dropout using the uncertainty review strategy performs trained with cross-entropy, while overall the Deep Ensem-
ble with focal loss (again using the uncertainty review) performs best. For large review fractions (α > 0.1), the
toxicity-based review in fact outperforms the uncertainty review.


                                                                                      51

## Page 17

Oracle-Model Collaborative Accuracy (XENT OO-Domain)                                  Oracle-Model Collaborative Accuracy (Focal OO-Domain)
                    1.000                                                                                 1.000
                                                 Deterministic                                                                         Deterministic
                    0.995                        SNGP                                                     0.995                        SNGP
                                                 MC Dropout                                                                            MC Dropout
                    0.990                                                                                 0.990
                                                 Deep Ensemble                                                                         Deep Ensemble
                    0.985                        SNGP Ensemble                                            0.985                        SNGP Ensemble

           OC-Acc   0.980                                                                        OC-Acc   0.980
                    0.975                                                                                 0.975
                    0.970                                                                                 0.970
                    0.965                                                                                 0.965
                    0.960                                                                                 0.960
                                          10−3                   10−2             10−1                                          10−3                   10−2               10−1
                                                           Review raction α                                                                      Review fraction α

Figure 10: Oracle-model collaborative accuracy as a function of review fraction, trained with cross-entropy (left) or
focal loss (right) and evaluated on CivilComments corpus (out-of-domain deployment environment). Solid Line:
uncertainty-based strategy. Dashed Line: toxicity-based strategy. Training with cross-entropy, MC Dropout using
uncertainty-based review performs best until the SNGP Ensemble using the toxicity-based review overtakes it at
α = 0.05. Training with focal loss gives significant baseline improvements (by mitigating the class imbalance
problem); the Deep Ensemble is best for small α while the SNGP Ensemble is best for large α. Despite these
baseline improvements, they appear to come at a cost of collaborative accuracy in the intermediate region around
α ≈ 0.05, where the SNGP Ensemble trained with cross-entropy briefly performs best overall, apart from that
region the models with focal loss and the uncertainty-based review perform best (Deep Ensemble for α ≤ 0.02,
SNGP Ensemble for α ≥ 0.1).


                                                  Review Efficiency (XENT In-Domain)                                                     Review Efficiency (Focal In-Domain)
                                   0.5                                                                                   0.5

                                   0.4                                                                                   0.4




               Review Efficiency                                                                     Review Efficiency
                                                 Deterministic                                                                         Deterministic
                                   0.3           SNGP                                                                    0.3           SNGP
                                                 MC Dropout                                                                            MC Dropout
                                                 Deep Ensemble                                                                         Deep Ensemble
                                   0.2           SNGP Ensemble                                                           0.2           SNGP Ensemble

                                   0.1                                                                                   0.1

                                   0.0                                                                                   0.0
                                          10−3                   10−2             10−1                                          10−3                   10−2               10−1
                                                           Review fracti n α                                                                     Review fraction α


Figure 11: Review efficiency as a function of review fraction, trained with cross-entropy (left) or focal loss (right)
and evaluated on Wikipedia Toxicity corpus (in-domain test environment). Solid Line: uncertainty-based strategy.
Dashed Line: toxicity-based strategy. This is the only plot for which we observe a major crossover: training
with cross-entropy, the efficiency for toxicity-based review spikes above the uncertainty-based review efficiency at
α = 0.02 before converging back toward it with increasing α. There is no corresponding crossover when training
with focal loss; rather, the efficiencies of the two strategies converge at α = 0.02 instead.


                                                  Review Efficie cy (XENT OO-Domain)                                                    Review Efficiency (Focal OO-Domain)
                                   0.6                                                                                   0.6

                                   0.5                                                                                   0.5




               Review Efficie cy                                                                     Review Efficiency
                                   0.4           Deterministic                                                           0.4           Deterministic
                                                 SNGP                                                                                  SNGP
                                   0.3           MC Dropout                                                              0.3           MC Dropout
                                                 Deep Ensemble                                                                         Deep Ensemble
                                   0.2           SNGP Ensemble                                                           0.2           SNGP Ensemble

                                   0.1                                                                                   0.1

                                   0.0                                                                                   0.0
                                          10−3                   10−2             10−1                                          10−3                   10−2               10−1
                                                           Review fractio α                                                                      Review fracti n α


Figure 12: Review efficiency as a function of review fraction, trained with cross-entropy (left) or focal loss (right)
and evaluated on CivilComments corpus (out-of-domain deployment environment). Solid Line: uncertainty-based
strategy. Dashed Line: toxicity-based strategy. This is the only plot for which we observe a major crossover:
training with cross-entropy, the efficiency for toxicity-based review spikes above the uncertainty-based review
efficiency at α = 0.02 before converging back toward it with increasing α. There is no corresponding crossover
when training with focal loss; rather, the efficiencies of the two strategies converge at α = 0.02 instead.


                                                                                                52

## Page 18

Review Effective ess (XENT In-Domain)                                            Review Effectiveness (Focal In-Domain)
                                    1.0                                                                              1.0
                                                 Deterministic                                                                    Deterministic
                                                 SNGP                                                                             SNGP
                                    0.8          MC Dropout                                                          0.8          MC Dropout




             Review Effective ess                                                             Review Effectiveness
                                                 Deep Ensemble                                                                    Deep Ensemble
                                    0.6          SNGP Ensemble                                                       0.6          SNGP Ensemble

                                    0.4                                                                              0.4

                                    0.2                                                                              0.2

                                    0.0                                                                              0.0
                                          10−3                   10−2             10−1                                     10−3                   10−2              10−1
                                                           Review fractio α                                                                 Review fracti n α


Figure 13: Review effectiveness as a function of review fraction, trained with cross-entropy (left) or focal loss
(right) and evaluated on Wikipedia Toxicity corpus (in-domain test environment). Solid Line: uncertainty-based
strategy. Dashed Line: toxicity-based strategy. There is little difference between models here: the uncertainty-
based review strategy successfully catches more incorrect model decisions until α ≈ 0.15.




                                                 Review Effective ess (XENT OO-Domain)                                            Review Effectiveness (Focal OO-Domain)
                                    1.0                                                                              1.0
                                                 Deterministic                                                                    Deterministic
                                                 SNGP                                                                             SNGP
                                    0.8          MC Dropout                                                          0.8          MC Dropout




             Review Effective ess                                                             Review Effectiveness
                                                 Deep Ensemble                                                                    Deep Ensemble
                                    0.6          SNGP Ensemble                                                       0.6          SNGP Ensemble

                                    0.4                                                                              0.4

                                    0.2                                                                              0.2

                                    0.0                                                                              0.0
                                          10−3                   10−2             10−1                                     10−3                   10−2              10−1
                                                           Review fractio α                                                                 Review fracti n α


Figure 14: Review effectiveness as a function of review fraction, trained with cross-entropy (left) or focal loss
(right) and evaluated on CivilComments corpus (out-of-domain deployment environment). Solid Line: uncertainty-
based strategy. Dashed Line: toxicity-based strategy. Here, the uncertainty review performs better until a crossover
at α ≈ 0.02, much lower than in Figure 4. The SNGP Ensemble performs best with either cross-entropy or focal
loss (slightly better with cross-entropy).




                                                                                         53
