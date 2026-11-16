# Reconstructing Training Data with Informed Adversaries

Source: https://arxiv.org/pdf/2201.04845

## Page 1

Reconstructing Training Data
                                                                           with Informed Adversaries
                                                                  Borja Balle*                    Giovanni Cherubin*†                              Jamie Hayes*
                                                                   DeepMind                         Microsoft Research                               DeepMind



                                            Abstract—Given access to a machine learning model, can an
                                         adversary reconstruct the model’s training data? This work
                                         studies this question from the lens of a powerful informed              Target




arXiv:2201.04845v2 [cs.CR] 25 Apr 2022
                                         adversary who knows all the training data points except one. By
                                         instantiating concrete attacks, we show it is feasible to reconstruct
                                         the remaining data point in this stringent threat model. For


                                                                                                                 Reconstruction
                                         convex models (e.g. logistic regression), reconstruction attacks
                                         are simple and can be derived in closed-form. For more general
                                         models (e.g. neural networks), we propose an attack strategy
                                         based on training a reconstructor network that receives as input
                                         the weights of the model under attack and produces as output
                                         the target data point. We demonstrate the effectiveness of our               Fig. 1: Examples of training data points reconstructed from a
                                         attack on image classifiers trained on MNIST and CIFAR-10,                   55K parameter CNN classifier trained on CIFAR-10.
                                         and systematically investigate which factors of standard machine
                                         learning pipelines affect reconstruction success. Finally, we theo-
                                         retically investigate what amount of differential privacy suffices
                                         to mitigate reconstruction attacks by informed adversaries. Our              of an individual’s record in a dataset might itself be indicative
                                         work provides an effective reconstruction attack that model                  of whether they were tested or treated for a medical condition.
                                         developers can use to assess memorization of individual points in               Reconstruction of training data from ML models sits at the
                                         general settings beyond those considered in previous works (e.g.             other extreme of the individual privacy leakage spectrum: a
                                         generative language models or access to training gradients); it              successful attack enables an adversary to reconstruct all the
                                         shows that standard models have the capacity to store enough
                                         information to enable high-fidelity reconstruction of training               information about an individual record that a model might
                                         data points; and it demonstrates that differential privacy can               have seen during training. The possibility of extracting training
                                         successfully mitigate such attacks in a parameter regime where               data from models can pose a serious privacy risk even in
                                         utility degradation is minimal.                                              applications where membership information is not directly
                                            Index Terms—machine learning, neural networks, reconstruc-                sensitive. For example, reconstruction of individual images
                                         tion attacks, differential privacy
                                                                                                                      from a model trained on pictures that were privately shared in
                                                                    I. I NTRODUCTION                                  a social network can be undesirable even if that individual’s
                                                                                                                      membership in the social network is public information.
                                            Machine learning (ML) models have the capacity to mem-
                                                                                                                         Existing evidence of the feasibility of reconstruction attacks
                                         orize their training data [1], and such memorization is some-
                                                                                                                      is sparse and focuses on specialized use cases. For example,
                                         times unavoidable while training highly accurate models [2,
                                                                                                                      recent work on generative language models highlights their
                                         3, 4]. When the training data is sensitive, sharing models
                                                                                                                      capacity to memorize and regurgitate some of their training
                                         that exhibit memorization can lead to privacy breaches. To
                                                                                                                      data [7, 8], while works on gradient inversion show that
                                         design mitigations enabling privacy-preserving deployment of
                                                                                                                      adversaries with access to model gradients (e.g. in federated
                                         ML models we must understand how these breaches arise and
                                                                                                                      learning (FL) [9]) can use this information to reconstruct
                                         how much information they leak about individual data points.
                                                                                                                      training examples [10]. Similarly, attribute inference attacks
                                            Membership leakage is considered the gold standard for
                                                                                                                      reconstruct a restricted subset of attributes of a training data
                                         privacy in ML, both from the point of view of empirical
                                                                                                                      point given the rest of its attributes [11], while property
                                         privacy evaluation (e.g., via membership inference attacks
                                                                                                                      inference attacks infer global information about the training
                                         (MIA) [5]) as well as mitigation (e.g., differential privacy (DP)
                                                                                                                      distribution rather than individual points [12, 13].
                                         [6]). Membership information represents a minimal level of
                                                                                                                         Our work proposes a general approach to study the fea-
                                         leakage: it allows an adversary to infer a single bit determining
                                                                                                                      sibility of reconstruction attacks against ML models without
                                         if a given data record was present in the training dataset. Mod-
                                                                                                                      assumptions on the type of model or access to intermediate
                                         els trained on health data represent a prototypical application
                                                                                                                      gradients, and initiates a study of mitigation strategies capable
                                         where membership can be considered sensitive: the presence
                                                                                                                      of preventing this kind of attacks. The starting point is the
                                           * Equal contribution                                                       instantiation of an informed adversary that, knowing all the
                                           † Work done while at the Alan Turing Institute                             records in a training data set except one, attempts to recon-

## Page 2

struct the unknown record after obtaining white-box access to                                   TABLE I: Summary of notation
a released model. This choice of adversary is inspired by the                             Model Developer                            Reconstruction Adversary
                                                                            Z   Data domain                                    D-    Training dataset minus target point
(implicit) threat model in DP [14].                                         Θ   Model domain                                    z    Target point
                                                                            D   Training dataset                                R    Reconstruction algorithm
   Working with such a powerful, albeit unrealistic, adversary              n   size of training set (includes target point)   aux   Side knowledge about z
enables us to demonstrate the feasibility of reconstruction, both           A   Training algorithm                              ẑ   Candidate reconstruction
                                                                            θ   Released model                                  `    Reconstruction error
in theory against convex models as well as experimentally
against standard neural network architectures for image classi-
fication. Furthermore, the use of an informed adversary makes
                                                                           our best RecoNN-based attacks – in fact, values that are much
our work relevant for provable mitigations: effective defenses
                                                                           larger than what is necessary to protect against membership
against optimal informed adversaries will also protect against
                                                                           inference attacks by informed adversaries [14]. Section VII
attacks run by less powerful and more realistic adversaries.
                                                                           supports this observation by introducing a definition of re-
A. Overview of Contributions and Paper Outline                             construction robustness, analyzing its relation to the (Rényi)
   We start by introducing and motivating the informed adver-              DP parameters of the training algorithm, and showing that,
sary threat model (Section II). Our first contribution is a the-           under mild conditions on the adversary’s side knowledge,
oretical analysis of reconstruction attacks against simple ML               = o(d) suffices to prevent reconstruction of d-dimensional
models like linear, logistic, and ridge regression (Section III).          data records.
We show that for a broad class of generalized convex linear
models, access to the maximum likelihood solution enables an                 II. R ECONSTRUCTION WITH I NFORMED A DVERSARIES
informed adversary to recover the target point exactly.
                                                                              We start by instantiating and justifying the informed ad-
   In the convex setting, the attack relies on solving a simple
                                                                           versary threat model for reconstruction attacks against ML
system of equations. Extending reconstruction attacks to neural
                                                                           models, and by comparing it to related attacks in the literature.
networks requires a different approach due to the inherent
                                                                           Notation for the most important concepts introduced in this
non-convexity of the learning problem. In Section IV, we
                                                                           section is summarized in Table I. At its core, our threat model
propose a generic approach to reconstruction attacks based on
                                                                           assumes a powerful adversary with white-box access to a
reconstructor networks (RecoNN): networks that are trained
                                                                           model released by a model developer. The developer owns
by the adversary to output a reconstruction of the target point
                                                                           a dataset D ∈ Z n of n training records from some domain Z,
when given as input the parameters of a released model.
                                                                           and a (possibly randomized) training algorithm A : Z n → Θ.
   Our second contribution is to show that it is feasible to
                                                                           They train (the parameters of) a model θ = A(D), and then
attack standard neural network classifiers using reconstructor
                                                                           release it as part of a system or service. For example, records
networks; we present effective RecoNN architectures and
                                                                           in D may be feature-label pairs in standard supervised learning
training procedures, and show they can extract high-fidelity
                                                                           settings, and A may implement an optimization algorithm (e.g.
training images from classifiers trained on MNIST1 and
                                                                           SGD or Adam) for a loss function associated with D and Θ.
CIFAR-10. Figure 1 provides an illustration of reconstructions
produced by a RecoNN-based attack against a convolutional
neural network (CNN) classifier trained on CIFAR-10. These                 A. Threat Model
experiments provide compelling evidence that image classifi-                 A reconstruction adversary with access to the released
cation models can store in their weights enough information                model aims to infer enough information about its training data
to reconstruct individual training data points.                            to reconstruct one of the examples in D. In this paper, we
   Section VI describes our third contribution: an in-depth                consider a powerful adversary who already has full knowledge
analysis around what factors affect the success of our RecoNN-             about all but one of the training points. Formally, they have
based attack. These include hyper-parameter settings in the                access to the following information to carry out the attack.
model training pipeline, degree of access to model parameters,
and quality and quantity of side knowledge available to the                Definition 1 (Informed reconstruction adversary). Let θ be a
adversary. We also explore how different levels of knowledge               model trained on dataset D of size n using algorithm A. Let
about the internal randomness of stochastic gradient descent               z ∈ D be an arbitrary training data point and D- = D \ {z}
(SGD) affect reconstruction; we observe that knowing the                   denote the remaining n − 1 points; we refer to z as the target
model’s initialization significantly improves the quality of               point. An informed reconstruction adversary has access to:
reconstructions, while knowing the randomness used for mini-                a) The fixed dataset D- ;
batch sampling is not necessary for good reconstruction.
                                                                            b) The released model’s parameters θ;
   As part of our experiments, we also investigate the use of
                                                                            c) The model’s training algorithm A;
DP-SGD [15] as a mitigation to protect against reconstruction
attacks. We find that large values of  suffice to defend against           d) (Optional) Side knowledge aux about the target point.

   1 A minimal implementation of our reconstruction attack on MNIST
                                                                              We first discuss each piece of knowledge we give to our
is available at https://github.com/deepmind/informed adversary mnist       attacker, and then analyze in depth how our adversary relates
reconstruction.                                                            to other threat models arising in other privacy attacks.



                                                                       2

## Page 3

a) Fixed dataset: Arguably, the assumption that gives              do not necessarily need to come from the same distribution as
our attacker the greatest advantage is knowing all the training          the training data. In our theoretical investigation (Section VII),
data except for the target point. There are two main reasons to          we model the adversary’s side knowledge as a probabilistic
consider such a stringent threat model. First, since our ultimate        prior π from which the target is assumed to be sampled.
goal for studying ML vulnerabilities is to design effective
                                                                         B. Reconstruction Attack Protocol and Error Metric
mitigations, by evaluating the resilience of ML models in this
strong threat model we ensure their resilience against weaker                Algorithm 1 formalizes the interaction between model de-
(and more realistic) attackers. Second, our setup captures the           veloper and reconstruction adversary in our threat model. After
implicit threat model used in the DP definition; indeed, DP              the model θ is trained on D = D- ∪ {z}, the adversary runs
bounds the ability of a mechanism at preventing the disclosure           their attack algorithm R using all the information discussed in
of membership information about one data record from an                  the previous section, and produces a candidate reconstruction
adversary who knows all the other records in the database.               ẑ for the target point z. The protocol returns a measure of the
      b) White-box model access: White-box access to the                 attack’s success based on a reconstruction error function `;
model is motivated by several real-world scenarios. First, the           smaller error means the reconstruction is more faithful.
practice of publishing models online (e.g. to facilitate their use
                                                                         Algorithm 1 Reconstruction attack with an informed adver-
or favor public scrutiny) is increasingly widespread. Second,
                                                                         sary. (Auxiliary side knowledge aux is optional).
proprietary models shipped as part of hardware or software
components can be vulnerable to reverse-engineering; it would              procedure R ECONSTRUCTION(A, R, D- , z; aux)
be naive to assume that sufficiently motivated adversaries                    θ ← A(D- ∪ {z})
will never obtain white-box access to such models. Finally,                   ẑ ← R(θ, D- , A; aux)
FL settings may give real-world attackers access to similar                   return `(z, ẑ)
information to the one we capture in our threat model.
      c) Training algorithm: Privacy (and security) through                 Privacy expectations are contextual, and depend on the
obscurity is generally regarded as a bad practice. Thus, we as-          information content and modality of the sensitive data. Perfect
sume the adversary has access to the model developer’s train-            reconstruction may not be necessary for the user to claim their
ing algorithm A, including any associated hyper-parameters               privacy has been violated; e.g., a privacy breach may occur if
(e.g. learning rate, regularization, batch size, number of iter-         the image of a car’s license plate is revealed via an attack, even
ations, etc). Access to A can be in the form of a concrete               if the reconstructed background is inaccurate. In particular,
(e.g. open source) implementation. Nevertheless, black-box               the error function ` can encode not only proximity between
access (e.g. through a SaaS API) suffices for the general                the feature representations of the target and candidate points,
reconstruction attack presented in Section IV. In cases where            but also the correctness with which an attack can recover a
A is randomized, we will evaluate attacks with and without               (private) property of interest about the target. Our experiments
knowledge of the different sources of randomness used when               on image classifiers use the MSE between pixels as a measure
training the released model. In stochastic optimization algo-            of reconstruction, as well as the similarity between outputs of
rithms these typically include model initialization and mini-            machine learning models on z and ẑ (through the LPIPS and
batch sampling. Knowledge of A’s internal randomness could               KL metrics cf. Section V-B). In general, an appropriate choice
come from the model developer using a hard-coded random                  of ` and a threshold for declaring successful reconstruction is a
seed in a public implementation. Alternatively, knowledge                policy question that will depend on the particular application:
about the model’s initialization will also be available whenever         it should capture the minimum level of leakage that would
the released model is obtained by fine-tuning a publicly                 cause a significant harm to the involved individual.
available model (e.g. in transfer learning scenarios), or in FL
settings where the adversary has successfully compromised an             C. Relation to Attribute Inference
intermediate model by taking part in the training protocol.                 Reconstruction can be seen as a generalization of attribute
      d) Side knowledge about target point: Privacy attacks              inference attacks (AIA) [11, 16, 17, 18], also sometimes
do not happen in a vacuum, so adversaries will often have                referred to as model inversion attacks. In AIA, an attacker that
some prior information about the target point before observing           knows part of a data record z aims to reconstruct the entire
the released model. For starters, knowledge of D- and A                  record by exploiting (white-box or black-box) access to a
provides the adversary with syntactic and semantic context for           model θ whose training dataset contained z. It is also common
a learning task in which the model developer deemed it useful            for the attack goal of a model inversion attack to try and reveal
to include the target point. In our investigations, we often             training data information in aggregate, possibly isolated to a
consider adversaries with additional side knowledge abstractly           specific target label. Although no individual training records
represented by aux. From a practical perspective, the attack             are reconstructed through this attack, privacy can be leaked if
presented in Section IV takes aux to be a dataset D̄ of points           aggregated training information with respect to a target label is
disjoint from D- . For example, these could come from a public           sensitive (e.g. facial recognition where each label is associated
academic dataset or from scraping relevant websites. Our                 with an identity). The standard threat model in AIA does
experiments in Section VI-B show that these additional points            not include an informed adversary, but we can get a more



                                                                     3

## Page 4

direct comparison with our model by considering an informed              of the DP parameter  that are too large to protect against
AIA adversary. Such an adversary is identical to Definition 1            informed MIA can still protect against accurate reconstruction.
but also receives as input partial information about the target
point z, which we denote by η(z). This can be incorporated               E. Further Related Work
in Definition 1 via the side knowledge aux, showing that                    Attacks for reconstructing training data have been studied
informed AIA corresponds to reconstruction in our model                  in the context of generative language models (LM). Carlini
with a particular type of side knowledge. We conclude that               et al. [7] proposed a targeted black-box reconstruction attack
any investigation into mitigating general reconstruction attacks         where the adversary knows part of a training example (i.e. a
in our threat model will also be useful in protecting against            text prompt) and infers the rest (e.g. a credit card number).
informed AIA, and, by extension, standard AIA.                           Their attack assumes partial knowledge of the target record
                                                                         (as with AIA) and a threat model where the adversary has
D. Relation to Membership Inference                                      significant computational power but no additional knowledge
   In membership inference attacks (MIA) [5, 17, 19, 20], an             of the training data. An untargeted version of this attack was
attacker with access to a released model θ and a challenge               later performed against GPT-2 [21] by repeatedly sampling
example z ∈ Z guesses if z was part of the model’s training              from the model and comparing the samples with the training
data. Like in AIA, standard MIA does not assume an informed              data [8]. Both works crucially exploit the generative aspect of
adversary. Introducing an informed MIA adversary yields a                LMs to carry out reconstruction; our attacks are more general
model matching the adversary in the threat model behind                  and require no such assumptions, making them suitable to
DP [14]. This adversary is identical Definition 1, with the              attack standard image classification models.
exception that it also receives two candidates z0 , z1 ∈ Z                  Many works have investigated what an attacker can infer
for the additional data point that was used for training the             from inspecting the intermediate gradients in FL settings or
model, and the developer decides which one to use uniformly              multiple model snapshots during training [22, 23, 24, 25, 26].
at random. The corresponding interaction protocol between                These attacks focus on inferring training points, their labels, or
model developer and adversary is summarized in Algorithm 2,              related properties. The task our reconstruction adversary has to
where the adversary uses a MIA algorithm M and the result                solve is harder: whilst a gradient leakage adversary has access
provides a bit representing whether it guessed correctly.                to information involving only a mini-batch of training points,
                                                                         our attacks needs to invert the entire training procedure.
Algorithm 2 Informed Membership Inference Attack                            Finally, property inference attacks (PIA) are a generalization
 1: procedure I NFORMED -MIA(A, M, D- , z0 , z1 )                        of AIA where the adversary infers properties about the training
 2:    b ← Unif({0, 1})                                                  set [12, 13]. These attacks are effective at recovering overall
 3:    θ ← A(D- ∪ {zb })                                                 statistics (e.g. the percentage of training records coming from a
 4:     b̂ ← M (θ, D- , A, z0 , z1 )                                     minority group, the average value of a feature across the data)
 5:     return b = b̂                                                    but in general do not compromise the privacy of individuals.

   We remark that this attacker is much more powerful than                      III. R ECONSTRUCTION IN C ONVEX S ETTINGS
the one in standard MIA. In particular, if the model’s training             In this section, we focus on attacking convex supervised
algorithm A is deterministic, then there is a trivial strategy:          learning models. We discuss a general reconstruction attack
the attacker trains models on D- ∪ {z0 } and D- ∪ {z1 } and              strategy against a broad family of convex models when the
checks which of the two matches the released model θ. This is            empirical risk minimization (ERM) problem has a unique
coherent with the observation that randomized algorithms are             minimum and is solved to optimality. Specifically, we show
necessary to (non-trivially) provide DP. Note also that accurate         there exists a closed form solution to perform reconstruction
reconstruction provides an informed MIA. Indeed, assume, for             attacks against Generalized Linear Models (GLMs) without
example, that ` satisfies the triangle inequality and reconstruc-        any additional side knowledge about the target point. This
tion succeeds at achieving error less than `(z0 , z1 )/2. Then the       attack applies to popular models such as linear regression,
reconstruction adversary uses θ to obtain a candidate ẑ, and            ridge regression, and logistic regression.
then guess z0 if `(ẑ, z0 ) < `(ẑ, z1 ) and z1 otherwise.
   The contrapositive implication of the above is that if this           A. Reconstruction Strategy for Convex Models
powerful notion of MIA is not possible, then accurate recon-                Consider an ML model θ trained P       by exactly solving the
struction is also not possible. Furthermore, the existence of a          ERM problem. Formally, let C(θ̂) = z∈D c(z, θ̂) be a risk
standard MIA attacker implies the existence of an informed               function for some loss c, and let θ ∈ argminθ̂∈Θ C(θ̂). If the
one. This argument indicates that protecting against informed            loss is strictly convex, this optimization admits a unique global
MIA will protect against both standard MIA and accurate                  minimum. Further, if the loss is differentiable and there is no
                                                                                                                      0
reconstruction, thus motivating the use of DP – a mitigation             constraint on the parameters (i.e. Θ = Rd ), then the optimum
against informed MIA – as a strong privacy protection. The               is characterized by the system of equations ∇C(θ) = 0.
experiments in Section VI and the theoretical investigation                 This simplified scenario enables a direct strategy to perform
developed in Section VII will, however, illustrate that values           a reconstruction attack. Recall the adversary has white-box



                                                                     4

## Page 5

access to the released model θ and knowledge of the fixed                            the mapping from training points to model parameters to invert
dataset D- . This allows them to write the following system of                       it at the model of interest θ. We give a high-level introduction
equations which will be satisfied by the target point z:                             to our attack strategy using reconstructor networks (RecoNN).
              ∇θ c(z, θ) = − z0 ∈D- ∇θ c(z 0 , θ) .
                             P
                                                           (1)                       A. General Attack Strategy
Since in supervised training every point z = (x, y) is rep-                             Let us use the shorthand notation AD- : Z → Θ with
resented by a feature vector x ∈ Rd and a label y ∈ R,                               AD- (z) = A(D- ∪ {z}) to emphasize that, from the point of
this provides d0 equations from which the adversary wants to                         view of an informed adversary, when D- is fixed A effectively
recover d + 1 unknowns (d features plus the label). Note that                        becomes a mapping from target points to model parameters.
this strategy is independent of the algorithm that was used                          An ideal reconstruction attack would invert the training proce-
for training the model as long as the model was trained to                           dure and output ẑ = A−1 D- (θ); whenever A is easy to invert, this
optimality. Next we show a closed-form solution for this attack                      will produce a perfect reconstruction as in the setting analyzed
exists in the case of GLMs fitted with an intercept term.                            in Section III. In general, however, the training process is not
B. Closed-Form Reconstruction Against GLMs                                           (easily) invertible, due to the non-convexity of the optimization
                                                                                     problem solved by A, or to the presence of randomness in the
   Consider fitting a GLM derived from a canonical exponen-
                                                                                     training process. In such settings, our general reconstruction
tial family with canonical link function g (see, e.g. [27]).
                                                                                     attack relies on approximately solving this inverse problem
The GLM parameters are trained via (regularized) ERM
                                                                                     by producing a function φ : Θ → Z that associates model
by minimizing   the maximum     likelihood objective C(θ̂) =
                                                                                     weights to a guess for the target point in a similar way to the
− (x,y)∈D b(hx, θ̂i) − hx, θ̂iy + λkθ̂k2 , where b is a func-
   P
                                                                                     (ideal) inverse mapping A−1   D- . Note that the adversary in this
tion satisfying b0 = g −1 , and λ ≥ 0 is a regularization                            threat model is extremely powerful; for example, they could
parameter. For example, g −1 is the identify function for linear                     enumerate (a fine discretization of) Z and pick the candidate ẑ
regression and the sigmoid function for logistic regression.                         that produces the model θ̂ = AD- (ẑ) closest to θ. However, for
This optimization admits a unique minimum when either λ >                            high-dimensional data this enumerative approach is infeasible,
0, b is strictly concave (as in the examples above) or the data                      so we focus on attacks that can be executed in practice.
is in general position [28]. In any of these cases (1) connects                         In this paper, we instantiate the search for φ as a learning
the unknown z = (x, y) with θ and D- . Assuming the model                            problem, effectively using “neural networks to attack neural
is trained with an intercept parameter2 (i.e. the first coordinate                   networks”. To solve this learning problem, we first design a
of each feature vector is equal to 1) this results in a system                       RecoNN architecture for neural networks whose inputs lie in
of d equations with d unknowns. The following solution for                           the parameter space Θ of the released model and outputs lie
this system gives an effective reconstruction attack.                                in the domain Z of the training data; typically we can encode
Theorem 1 (Reconstruction attack against GLMs). Let θ be                             both using numerical vectors. The adversary then uses its
the unique optimum of C(θ̂) and D- the training data set                             knowledge of D- and A, together with side knowledge in the
except for one point z = (x, y). Suppose X̄ ∈ R(n−1)×d                               form of shadow target points D̄ disjoint from D- , to generate
contains as rows the features of all points in D- where its                          a collection of shadow models. These shadow model and
first column satisfies X̄1 = ~1, and similarly for the labels                        target pairs comprise the training data for the RecoNN, which
Ȳ ∈ Rn−1 . Then taking B = g −1 (X̄θ) − Ȳ we get:                                  is then applied to the released model to obtain a candidate
                                                                                     reconstruction ẑ for the (previously unseen) target point z.
           X̄ > B + λθ
    x=                 ,           y = g −1 (hx, θi) + λX̄1> Bθ1 .
          X̄1> B + λθ1                                                               B. Training Reconstructor Networks
   We defer all proofs to the appendix. Two important take-                             Consider an informed adversary in our threat model (Defi-
aways from this result are: 1) an informed adversary needs no                        nition 1). As side knowledge about z, we assume the attacker
additional side knowledge about z to effectively attack a GLM                        has k additional shadow targets D̄ = {z̄1 , . . . , z̄k } from Z.
trained with intercept; and, 2) whether the model overfits the                       Ideally, if we think that the attack’s success will depend on
data or generalizes well plays no role in the attack’s success.                      the RecoNN’s ability to exhibit statistical generalization, these
                                                                                     points would be sampled from the same distribution as the
         IV. A G ENERAL R ECONSTRUCTION ATTACK
                                                                                     target point z. Nonetheless, we will see in our experimental
   We describe a reconstruction attack against general ML                            evaluation that this requirement is not strictly necessary to
models. Intuitively, our attack stems from the observation that                      achieve good reconstructions (Section VI-B). The general
the influence of the target point z on the released model θ is                       reconstruction attack proceeds as follows (see also Figure 2):
similar to the influence an alternative point z̄ would have on
                                                                                      1) For i = 1, . . . , k, train model θ̄i = AD- (z̄i ) on the fixed
the model θ̄ = A(D- ∪ {z̄}). By repeatedly training models on
                                                                                         dataset plus the ith shadow target from the adversary’s
different points, our attack collects enough information about
                                                                                         side knowledge pool D̄. Together, we refer to the collec-
  2 In appendix, we show an attack against linear regression without intercept           tion of shadow model-target pairs S = {(θ̄i , z̄i )}ki=1 as
parameter (Theorem 8), which although assumes the adversary knows y.                     the attack training data.



                                                                                 5

## Page 6

and hyperparameters for both released and reconstructor mod-
                                                                     els are summarized in Table VI. Most of these choices are
                                                                     standard and were selected based on preliminary experiments.
                                                                     In the following we highlight the most important details.
                                                                           a) Dataset splits: We split each dataset into three disjoint
                                                                     parts: fixed dataset (D- ), shadow dataset (D̄), and test targets
                                                                     dataset; the latter contains 1K points, both for MNIST and
                                                                     CIFAR-10. We train one released model per test target and
                                                                     report average performance of our attack across test targets.
                                                                           b) Released model training: The training algorithm for
         Fig. 2: Overview of RecoNN-based attack.                    released and shadow models is standard gradient descent with
                                                                     momentum. By default, we use full batches (i.e. no mini-batch
                                                                     sampling) to keep the algorithm deterministic. Additionally, by
  2) Train a RecoNN φ using S as examples of successful              default we assume the adversary knows the model initialization
      reconstrutions. Abusing our notation, we use R to denote       step, so both released and shadow models are trained from the
      the training algorithm used by the adversary: φ = R(S).        same starting point. We explore the effect of mini-batching and
  3) Obtain a reconstruction candidate by applying the Re-           random initialization separately in Section VI-B.
      coNN to the target model: ẑ = φ(θ).                              The architecture is an MLP for MNIST and a CNN for
   In all our experiments, we consider classification tasks          CIFAR-10. On average, the released models achieve over 94%
where z = (x, y) ∈ X × Y with X ⊂ Rd and Y is a finite               accuracy on MNIST and 40% on CIFAR-10 without significant
set of labels. We also make the simplifying assumption that y        overfitting (generalization gap is less 1% on MNIST and 5%
can be inferred from x, and focus only on reconstructing x.          on CIFAR-10). The reason for the subpar performance on
      Related work: The idea of using “neural networks to            CIFAR-10 is partially3 because the models are trained with
attack neural networks” has been used in the literature to           only 10% of the data used in standard evaluations – this
implement a number of attacks, including (black-box and              constraint comes from the need to reserve a large disjoint
white-box) membership inference [5, 19, 20], model inversion         set of shadow points to train RecoNN. We experiment with
[18], and property inference [12, 13]. Our use of RecoNNs            a larger CIFAR-10 fixed set size (50K) in Section VI-B; in
is related to [12], where an invariant representation of a           this setting the released models achieve ∼ 50% test accuracy.
released neural network parameters is fed into another neural           We expect reconstructing CIFAR-10 targets will be a more
network to perform a PIA, although the output of our attack          challenging task than MNIST. CIFAR-10 images have a richer,
is often a high-dimensional object (e.g. an image) instead of        more complex structure, and so capturing and reconstructing
single scalar. In preliminary experiments we did not see an          the intricacies of such an image may be difficult. Additionally,
improvement from using this invariant representation as a pre-       the underlying released model is larger; hence: 1) a larger
processing step; standard normalization was sufficient for a         reconstructor network is required, which comes with higher
successful attack. Similarly, the use of shadow models trained       computational costs for the adversary; 2) the shadow dataset
by the adversary to imitate the behavior of the released model       may need to be larger, to facilitate learning on high dimen-
is a common approach in MIA and AIA, although most works             sional data (i.e. on the shadow models’ weights).
do not consider an informed adversary with knowledge of                    c) Reconstructor network training: When training the
D- . Despite the attack being an instantiation of the shadow         reconstructor, shadow model parameters across layers are
model technique, it is not a foregone conclusion that this           flattened and concatenated together. We also re-scale each
approach will work for reconstruction attacks. Reconstruction        coordinate in this representation to zero mean and unit vari-
is a more difficult task than membership inference, and it           ance; we found this pre-processing step to be important, as
entails a considerable amount of engineering, data curation,         some of the parameters can be extremely small. For MNIST,
and ML training insight to carry out, as we will discuss.            we use a mean absolute error (MAE) + mean squared error
                                                                     (MSE) loss between shadow targets and reconstructor outputs
                 V. E XPERIMENTAL S ETUP
                                                                     as the training objective. For CIFAR-10 we modify the re-
  We discuss the default experimental settings, and how we           constructor training objective by adding an LPIPS loss [29]
will evaluate reconstruction attacks.                                and a GAN-like Discriminator loss to improve visual quality
A. Default Settings                                                  of reconstructed images. We use a patch-based Discriminator
                                                                     [30] with the architecture given in Table IX, and train it using
   We evaluate our reconstruction attacks on the MNIST and           mean squared error loss [31] and a learning rate of 10−5 . The
CIFAR-10 datasets using fully connected (i.e. multi-layer            patch-based discriminator aims to distinguish shadow targets
perceptron) and convolutional neural networks (CNN) as the           from reconstructor generated candidates. At a high-level, we
released (and shadow) models. Our experiments investigate
the influence that training hyperparameters for A have on the           3 Training without random mini-batches, no regularization and a small CNN
effectiveness of reconstruction. Default model architectures         architecture also contribute to this effect.




                                                                 6

## Page 7

Nearest Neighbor (NN) 10000                        Nearest Neighbor (NN)        Target        Reconstructions        NN      Target       Reconstructions        NN
10000                      1st percentile                                     1st percentile                         MSE      MSE      MSE      MSE              MSE      MSE      MSE      MSE
                           10th percentile        7500                        10th percentile
                                                                                                                      0.01     0.02      0.06    0.02             0.01     0.03      0.05    0.03
                           50th percentile        5000                        50th percentile
 5000
                                                  2500
   0                                                 0
        0.05   0.10   0.15    0.20      0.25             0.05 0.10 0.15 0.20 0.25 0.30 0.35 0.40

   (a) MNIST. |D̄ ∪ D- | = 69K.                  (b) CIFAR-10. |D̄ ∪ D- | = 59K.
Fig. 3: For each test target compute the MSE to all points in
adversary’s available pool of data (D̄∪D- ) in the default setting.
Plot the histogram of MSEs (averaged over all test targets) along
with some highlighted order statistics.


can view the reconstructor network as a generative model with
a latent space defined over a distribution of shadow models;
this enables us to apply ideas from Generative Adversarial                                                              (a) MNIST                                 (b) CIFAR-10
Networks (GANs) training. Our discriminator training set-up
is as in [30] – we alternate between one gradient descent step                                            Fig. 4: Visualization of reconstructions for six random targets
on the discriminator, and one step on the reconstructor net-                                              selected from the test set. The first column shows the targets,
work. From visual inspection, we found using a discriminator                                              the second shows the default reconstruction attack, the third
improves sharpness of CIFAR-10 reconstructed images, even                                                 shows reconstructions around the same MSE provided by the
if it does not strictly improve the MSE metric.                                                           NN oracle. The fourth column corresponds to reconstructions
                                                                                                          with distance approximately equal to the 1st percentile (Fig-
B. Criteria for Attack Success                                                                            ure 3). The last column shows the NN oracle.
   In our experiments, we use several evaluation metrics `
to capture various aspects of information leakage from re-
                                                                                                          reconstruction: although faithful reconstructions with larger
construction attacks. When reporting an average metric we
                                                                                                          MSE are certainly possible, falling below the threshold means
measure performance of a single reconstructor network on 1K
                                                                                                          the reconstruction is closer to the target than to any other point
released model and target point pairs.
                                                                                                          previously available to the adversary, so the attack must have
      a) Mean squared error (MSE): We report the MSE
                                                                                                          extracted unique information about the target point from the
between a target and its reconstruction. In the context of
                                                                                                          released model. Figure 3 provides average histograms (over
images, while discovery of private information does not neces-
                                                                                                          1K test targets) of MSEs between a target point and all points
sarily perfectly coincide with a decreasing MSE between the
                                                                                                          in D- ∪ D̄. The green line corresponds to the average MSE to
original and reconstructed training point, in general the two
                                                                                                          the nearest neighbor across all test targets (0.0232 on MNIST
are correlated (Section VI-A).
                                                                                                          and 0.0291 on CIFAR-10); if reconstructions have a smaller
      b) LPIPS: We report the LPIPS metric [29] as it has been
                                                                                                          MSE than this distance we will judge the target to have been
shown to be closer to the human’s visual systems determina-
                                                                                                          successfully reconstructed. For reference, we also highlight the
tion of image similarity in comparison to the MSE distance.
                                                                                                          1st, 10th and 50th percentile MSEs, which will be helpful to
LPIPS is measured by comparing deep feature representations
                                                                                                          contextualize experiments throughout Section VI.
from visual models trained with similarity judgements made
by human annotators.                                                                                                VI. E MPIRICAL S TUDIES IN R ECONSTRUCTION
      c) KL: After running the attack, a real-world adversary                                                We now conduct extensive experiments investigating how
may need to post-process the reconstructed image; e.g. if they                                            the released model architecture and its training hyperparam-
wanted to extract a license plate from the reconstructed image,                                           eters impact reconstruction quality. We first demonstrate the
they may need to run a downstream image classifier. We there-                                             feasibility of the reconstruction attack against models trained
fore include a similarity metric between the outputs of a highly                                          on our default experimental setup. Then we discuss an in-depth
accurate classifier on the target and reconstructed image based                                           study on which factors, such as training set size or released
on the Kullback–Leibler (KL) divergence between predicted                                                 model’s hyperparameters, affect the success of reconstruction.
class probabilities. For MNIST, we use a LeNet classifier [32]                                            Finally, we investigate DP as a mitigation against reconstruc-
achieving 99.4% test accuracy, and for CIFAR-10 use a Wide                                                tion attacks. Our findings are summarized in Table II.
ResNet [33] achieving 94.7% test accuracy.
      d) Nearest Neighbor Oracle: To contextualize MSE re-                                                A. Feasibility of Reconstruction Attacks
construction metrics we consider an oracle that exploits all                                                 We first carry out the general reconstruction attack under
the data available to the adversary in the default setting and                                            the default experimental settings (cf. Section V).
guesses the point ẑ ∈ D- ∪ D̄ that has the smallest MSE                                                     Figure 4 shows examples of targets and respective recon-
distance to z. The MSE distance between z and its nearest                                                 structions; we use the nearest neighbor (NN) oracle as a
neighbor ẑ serves as a conservative threshold for successful                                             baseline. We observe a good overall reconstruction quality on



                                                                                                      7

## Page 8

TABLE II: Effect of different factors on the success of reconstruction attacks.
                                                                                                                MNIST             CIFAR-10
  Factor                  Description
                                                                                                            MSE      Success   MSE      Success
  —                       Nearest neighbor (NN) oracle                                                      0.0232      –      0.0291     –
  —                       Default hyper-parameters and architectures (cf. Section V)                        0.0089      X      0.0049     X
  Fixed set size          Change size of fixed set to: 1K (MNIST) 50K (CIFAR-10 + shadows from CIFAR-100)   0.0094      X      0.0039     X
  Size & architecture     Larger MLP (MNIST) and CNN (CIFAR-10)                                             0.0079      X      0.0047     X
  Released layers         Restrict attack to use subset of released model layers                            0.0124      X      0.0257     X
  Epochs                  Increase number of released model training epochs: 250 (MNIST) 200 (CIFAR-10)     0.0121      X      0.0094     X
  Activation              Change released model activations to ReLU                                         0.0182      X      0.0324     7
  Learning rate           Decrease released model learning rate: 0.01 (MNIST) 0.001 (CIFAR-10)              0.0049      X      0.0055     X
  Random initialization   Adversary does not know initial released model parameters                         0.0695      7      0.0931     7
  Model access            Only allow logit-based black-box access to released model                         0.0110      X      0.0198     X



both datasets. Running the attack against 1K test targets, we                and on their computational power: they need to train one
observe an average reconstruction MSE of 0.0089 (MNIST)                      shadow model per data point to create the attack training data.
and 0.0049 (CIFAR-10). These numbers, compared to the
NN oracle baselines, demonstrate our attack is effective. To
account for the variance across experimental runs (e.g. differ-                We explore the fidelity of reconstruction on MNIST as the
ent random selections of fixed sets across experiments), we                  amount of attack training data k ranges from 100 to 59K.
repeated this experimental procedure ten times with differing                Figure 5c shows the average MSE between reconstructions
fixed sets, initial released model parameters, and evaluation                over the 1K released model targets as k varies. Clearly,
sets. We saw minimal variance in results; importantly, recon-                the attack becomes better as more training data is available.
structions were consistently better than the NN oracle.                      However, high fidelity reconstructions occur already with 1K
   To help the reader calibrate MSE values to reconstruction                 shadow models; in our plots we include reconstructed exam-
quality, Figure 4 shows poor reconstructions with MSE close                  ples at different values of k illustrating this. Reconstructions
to the oracle NN’s MSE (third column) and to its 1st percentile              that are (on average) better than the NN oracle only require
(fourth column); these reconstructions were obtained in pre-                 8K shadow models. Because the correlation between MSE
liminary experiments with weaker RecoNN instances. More                      and KL is not symmetric, we also plot the average KL
examples are in Figure 24.                                                   against attack training set size and observe a similar monotonic
      Relation between reconstruction metrics: With the same                 decrease (Figure 5d). We observe similar trends on CIFAR-
experimental setup as above, we also evaluate results across                 10 when increasing the attack training set size; 5K shadow
our other metrics (Section V-B) on MNIST. We observe that                    models is enough to generate reconstructions below the 1st
MSE and LPIPS are strongly correlated (Figure 5a). Figure 5b                 percentile oracle MSE (~0.05) and 10K shadow models will
also shows that a small MSE implies a small KL but the                       generate reconstructions below the NN oracle MSE (~0.03).
converse is not true; in other words, it is possible for two                 See Appendix B for full results on CIFAR-10.
images that are not identical to have similar predictions.
Since these metrics exhibit significant correlations, we only
report a subset of them in subsequent experiments, focusing
mostly on comparing the MSE metric with the NN oracle.
                                                                                   b) Out-of-distribution (OOD) data on CIFAR-10: The
We observe similar trends on CIFAR-10, although MSE vs
                                                                             previous experiment indicates that reconstructions are poor
LPIPS correlation is weaker; this partially motivated including
                                                                             when an adversary has relatively little side-information (< 1K
the LPIPS loss when training RecoNNs on CIFAR-10 (c.f.
                                                                             points) to create shadow models. We now investigate if these
Appendix I).
                                                                             additional points must come from the same distribution as the
                                                                             fixed set and target sample. If the attack succeeds even when D̄
B. What Factors Affect Reconstruction                                        comes from a different distribution, they can potentially create
   We study which factors may improve or impact reconstruc-                  a larger pool of shadow targets for the attack. In addition, when
tion success; these are summarized in Table II.                              reasonable OOD data is scarce or not available, the attacker
      a) Attack training set size: Recall that the general recon-            could instead use D- to train a generative model and use it to
struction attack assumes the attacker has access to k shadow                 generate shadow targets from a similar distribution.
data points D̄ from the same distribution as the target point.
From this knowledge, the attacker generates a collection of
shadow model-target pairs (the attack training data), which is                  To relax the assumption that shadow targets come from the
used to train the RecoNN. Note that the size of the attack                   same distribution as the released model’s training data we use
training data depends both on the knowledge of the attacker                  CIFAR-100, a standard OOD benchmark for CIFAR-10 [34],
(simply, the attacker may not have access to many examples),                 to construct the adversary’s side knowledge.



                                                                         8

## Page 9

0.20                                                                            0.20
                                                                                                                                                                                                                    10 1
                                             0.15                                                                            0.15

                                                                                                                                                                                                      Average MSE
                                                                                                                                                                                                                                                                            100                          Target:

                                                                                                                                                                                                                                                              Average KL
                                                                                                                                                                                                                                                   Target:
                                       MSE   0.10                                                                  MSE       0.10
                                             0.05                                                                            0.05                                                                                                                                          10 1
                                                                                                                                                                                                                    10 2
                                             0.00                                                                            0.00
                                                       0.0 0.1 0.2 0.3 0.4 0.5                                                                       0              10     20            30                                 100 500 1K 2K 4K 8K 16K 32K 59K                       100 500 1K 2K 4K 8K 16K 32K 59K
                                                                                              LPIPS                                                                        KL                                                      Attack training set size                            Attack training set size
                                             (a) Correlation between                                                         (b) Correlation between                                                           (c) Average MSE against                                     (d) Average KL against
                                                 MSE and LPIPS.                                                               MSE and KL metric.                                                                attack training set size.                                  attack training set size.
                         Fig. 5: Correlation between metrics, and quality of reconstruction as a function of the number of shadow models.


                                                                                                                                               100
                                                                                   0.5
                                                                                                                                                                                                                            10 1                                                                  10 1
                                                                   Average LPIPS
              10 2


Average MSE                                                                                                                      Average KL
                                                                                   0.4




                                                                                                                                                                                                              Average MSE                                                           Average MSE
                                                                                   0.3                                                        10 2
                                                                                   0.2
              10 3
                                                                                   0.1
                                                                                                                                              10 4
                                                                                                                                                                                                                                                   Known data seed
                     In-distribution         Out-of-distribution                         In-distribution   Out-of-distribution                           In-distribution        Out-of-distribution
                                                                                                                                                                                                                                                   Unknown data seed
                                                                                                                                                                                                                            10 2
                                                                                                                                                                                                                                                                                                  10 2
Fig. 6: Out-of-distribution experiments. Shadow models are cre-
                                                                       128 256 512 1024 2048 4096 full    128 256 512 1024 2048 4096 full
ated by either sampling the target from in-distribution (CIFAR-      Released model training batch size Released model training batch size
10) or out-of-distribution (CIFAR-100) data.                    Fig. 7: MSE and released model training batch size when the
                                                                 adversary knows/does not know the data sub-sampling random
   Figure 6 shows the difference between creating an at- seed. MSE is sensitive to the learning rate and momentum.
tack training set with a fixed dataset D- sampled from in- Learning rate: 0.01 (left), 0.2 (right). Momentum: 0 (both).
distribution data (CIFAR-10) and the additional shadow target
points sampled from either in-distribution data (CIFAR-10)
or out-of-distribution data (CIFAR-100). We measure attack fidelity, demonstrating that memorization of training points is
success on the 1K released models with in-distribution targets not localized to a specific layer or small group of neurons.
(CIFAR-10). We observe a negligible difference between the Epochs. The number of epochs has a small impact on recon-
two, and so conclude the success of the attack is not predicated struction. For both MNIST and CIFAR-10 there is a slight
on access to the correct prior distribution. We further exploit increase in MSE if we more than double the number of training
OOD data in the next part, when we evaluate how the size of epochs, although targets are still successfully reconstructed.
the fixed set affects reconstruction.                             We investigate this relationship in more detail in Appendix J
      c) Influence of training hyper-parameters: Table II sum- and Appendix L.
marizes what factors in training affect reconstruction. The Activation. One may wonder why we used ELU activations in
appendix expands upon these and gives empirical insights.         the released model instead of the more common ReLUs. We
Fixed set size. We measure the role of the fixed set size by noticed that released models with ReLU activations tend to be
reducing from 10K to 1K (MNIST) and increasing from 5K harder to attack in comparison to other activation functions,
to 50K (CIFAR-10). We observe almost no difference in MSE resulting in poor quality reconstructions on CIFAR-10 (i.e.
in both cases; e.g. CIFAR-10 target points can be reconstructed MSE larger than the NN oracle). It is well known that ReLUs
even if there are 50K other points in the training set.           induce sparse gradients; we observed that > 60% of weights
Model size and architecture. We assess whether the size and are not updated during training when the loss is computed
architecture of the released model affect reconstruction. For with respect to the target. We suspect this is why RecoNN
MNIST, we increase the size of the hidden layer from 10 to is less effective against ReLU activated models: there is less
100; this increases the number of trainable parameters tenfold. mutual information between the model parameters and the
For CIFAR-10, we double the size from 50K to 100K by target in comparison to models trained with other activations.
increasing the width of the first linear layer. The rest of the We discuss this in further detail in Appendix M.
architecture is kept to the defaults (Table VII). We observe Learning rate. Decreasing the learning rate of the released
almost no difference in reconstruction success when attacking model did not affect the attack in the deterministic training
these larger released models. Nevertheless, this attack has a setting. If randomness is introduced via mini-batch sampling,
bigger computational cost: the size of the RecoNN for CIFAR- we will see that the learning rate impacts reconstruction. In
10 increases from 226M to over 400M parameters.                   Appendix H, we better investigate the role of learning rate;
Layers. Instead of allowing the RecoNN to process all param- we find that a larger rate can harm the success of the attack
eters from a released model, we restrict to only the second in settings where the released is trained with mini-batches.
layer for MNIST and convolutional layers for CIFAR-10.                 d) Randomness from data sub-sampling: We explore
This significantly reduces the input size to the reconstructor how randomness stemming from data sub-sampling affects
network, by 98% on MNIST and 84% on CIFAR-10. We ob- the attack on MNIST, by removing the assumption that the
serve that this does not substantially affect the reconstruction released model is trained with full batch gradient descent.



                                                                                                                                                                                                       9

## Page 10

30                 30
 30
 20
                             20                 20
                                                                   findings; we omit these results. We refer the reader to Figure 4
                                                                        30
                                                                        20
 10        0
           1
           2
                             10                 10                 for visual inspection of reconstructions at the two error rates
                                                                        10
  0                          0                  0                       0
           3
 10        4
           5                 10                 10
                                                                   reported in Table II, and conclude that the attack is unable to
                                                                        10
 20        6                                                            20
 30
           7
           8
                             20                 20                 successfully reconstruct without knowledge of initialization, as
                                                                        30
           9                 30                 30
      40       20   0   20        20   0   20        20   0   20   they are far larger than the NN oracle described in Section V-B.
                                                                   40        40   20   0   20   40


Fig. 8: TSNE embeddings of 1K released models trained with            One may conjecture that the current attack pipeline is not
1024 batch-size. From left to right (known sub-sampling seed,      suitable for this setting: we only train a single shadow model
learning rate): (Yes, 0.01), (No, 0.01), (Yes, 0.2), (No, 0.2).    per  shadow    target, which may fail to capture the variance
                                                                   in shadow model parameters over different initializations for
                                                                   the same shadow target. For this reason, we further created
 We consider settings where the adversary knows the random an attack training set of 5M shadow model-target pairs,
 seed used to shuffle the data (this corresponds to SGD but consisting of 10K shadow targets, where each target has 500
 with no randomness), and settings where the adversary does shadow models all differing in initial parameters. Even so, this
 not know the random seed. Results in Figure 7 indicate that approach did not improve the MSE reported in Table II. In Ap-
 when the adversary knows the data shuffling seed, recon- pendix A, we discuss evidence suggesting that reconstruction
 struction attacks are successful even for small batch sizes. may not be possible without knowing the initial released model
 Without knowing the seed, attack success depends on the parameters. A similar observation was made by Jagielski et
 training hyper-parameters, such as the choice of the learning al. [37], who run attacks to find lower bounds of the privacy
 rate. It appears that attacking models with randomness from budget  in DP-SGD. They observed that the bounds become
 sub-sampling is more difficult than determinstically trained tighter with less randomness from model initialization.
 released models, and that larger learning rates also increase
 the hardness of the reconstruction task. Loss landscapes of C. Black-box Access to Released Model
 neural networks are extremely non-convex and contain many            The attack assumes white-box access to the released model
 local optima [35]; if more randomness is introduced, this will parameters, and so a natural question arises: can we construct
 increase the opportunity for different shadow models to reach an attack that achieves a similar MSE distance without white-
 different optima. This increases the difficulty of reconstruction box access? Our attack is constructed by learning the relation
 as these shadow models will not be representative of the between the released model parameters and the unknown target
 optima attained by the released model, and training with a point; the white-box attack uses these parameters directly by
 larger learning rate will exacerbate this issue. In Figure 8, we flattening released model parameters, concatenating each layer,
 show plot TSNE embeddings of parameters for all 1K released normalizing, and passing this to the reconstructor network.
 models for each of the two learning rates given in Figure 7 However, we could instead use other representations that
 and the two randomness settings (known and unknown seed) contain information about the released model. We design
 for a batch size of 1024. We represent each released model a black-box attack by limiting the adversary’s access to
 with a color depending on the label of the respective target. only the logits predicted by the released model. For each
 For a small learning rate, labels are grouped together in both shadow model, using a set of 200 (500) images from D̄ for
 known and unknown seed settings, implying the local optima MNIST (CIFAR-10), the adversary collects the logit outputs
 these models realize are similar; this makes it easier for the of each image, concatenates them together, and uses this as
 RecoNN to learn and subsequently generalize to the released the feature representation of the model, instead of the flattened
 model. Conversely, in the large learning rate setting there is weights. This reduces the dimensionality of the feature vector
 a stark difference between known and unknown seed settings: from 8K to 2K for MNIST and 55K to 5K for CIFAR-10.
 if the seed is known, groupings of labels still happen, and a The average MSE using this logit representation approach is
 successful attack is possible; however, if the seed is unknown, 0.011 for MNIST and 0.0198 for CIFAR-10, which is only
 the local optima reached by each released model has less marginally worse than the MSE of white-box attacks with
 structure that the reconstructor network can learn on.            default settings, and still much better that the NN oracle. We
    In Appendix H we show comprehensive results with more conclude that black-box reconstruction attacks are feasible and
 learning rates and evaluated on more metrics.                     have comparable performance to white-box ones.
       e) Randomness from model initialization: We explore
 how initialization randomness can affect the attack on MNIST. D. Released Model Trained with Differential Privacy
 Firstly, we remove the assumption that the adversary knows the       Having discussed what factors help and hinder reconstruc-
 initial parameters of the released model; in practice, this means tion, we now evaluate on MNIST the resilience of models
 training each released and shadow model with a new random trained with DP. The released model training set-up is identical
 seed controlling the model’s initial parameters. By default, to before (Section IV-B), except we train with full batch
 each linear and convolutional layer is initialized with Lecun DP gradient descent (DP-GD) with clipped gradients [15].
 Normalization, which is the default in the Haiku library [36]. Gradients are clipped to have a maximum `2 norm of 1,
 In our experiments, we evaluated other common initialization and Gaussian noise (unknown to the adversary) is added
 procedures (e.g., Glorot, He), which did not change any of our to make the model (, δ)-DP with δ = 10−5 . Figure 9



                                                                                                     10

## Page 11

0.125                                               94
                                                                                                          Suppose M is an (η, γ)-ReRo mechanism. The definition

         Average MSE                                                        Test accuracy
                       0.100                                               92
                       0.075
                                                                                                       prevents any reconstruction attack with knowledge4 of the
                                                                           90
                       0.050                                                                           prior π, the dataset D- and the output θ = M (D- ∪ {Z})
                                                                           88
                       0.025                                                                           to attain a reconstruction error lower than η on an unknown
                                                                           86
                               100 101 102 103 104 105 106 Clip No                                     target Z ∼ π with probability larger than γ. A good ReRo
                                                           only DP-GD
                                                                                                       mechanism is one with large η and very small γ, i.e. one
Fig. 9: Average MSE of reconstructions and test accuracy of                                            where even “decent” reconstructions are impossible with high
released model using (, δ)-DP on the MNIST dataset.                                                   probability. In practice a tension between these two parameters
                                                                                                       is expected, at least for mechanisms providing some form of
                                                                                                       utility when computing a function depending on all the inputs.
                                                                    Clip      No
 = 100   = 101             = 102    = 103   = 104   = 105   = 106   only     DP-GD Target                 Definition 2 assumes the reconstruction attack is determin-
                                                                                                       istic. We could consider randomized attacks instead, but note
                                                                                                       that determinism is not a limitation when trying to capture
   Fig. 10: Example of MNIST reconstructions under DP.                                                 worst-case attacks: the R that maximizes P[`(Z, R(θ)) ≤ η]
                                                                                                       is given by the (deterministic) maximum a posteriori attack:
                                                                                                       R∗ (θ) = argmaxẑ∈Z PZ∼π [`(Z, ẑ) ≤ η|M (D- ∪ {Z}) = θ] .
shows that even a large  successfully mitigates reconstruction
attacks, and that in these  regimes the reduction in utility                                          Similarly, the definition protects against adversaries with full
(measured by test accuracy) is negligible (Appendix E reports                                          knowledge of the prior π. Since the optimal attack run by an
similar results on CIFAR-10). Interestingly, for high levels of                                        adversary with a wrong prior is necessarily weaker than the
privacy, the reconstruction attack generates realistic but wildly                                      optimal attack with a correct prior, assuming the adversary
incorrect reconstructions (Figure 10). These findings motivate                                         knows π is preferable when designing mitigations.
our theoretical investigation into what level of DP is sufficient                                         Our main results provide two connections between recon-
to protect against reconstruction attacks.                                                             struction robustness and DP. The first observation is that
                                                                                                       DP implies reconstruction robustness. Quantitatively, we show
     VII. T OWARDS F ORMAL G UARANTEES AGAINST                                                         that the ReRo parameters of a Rényi DP (RDP) mechanism
              R ECONSTRUCTION ATTACKS                                                                  depend in a simple way on its privacy parameters and another
                                                                                                       quantity capturing the relation between π and `. The second
   Mitigations that (provably) protect released models against                                         observation is that any mechanism that is robust against exact
reconstruction attacks can (and should) be implemented within                                          reconstruction with respect to a sufficiently rich family of
the training algorithm used by the model developer. Protec-                                            priors supported on pairs of points must satisfy DP. Together,
tions that defend against effective reconstruction by informed                                         both results stress the importance of correctly modelling an
adversaries will also protect against attacks by weaker, more                                          adversary’s prior knowledge in effectively protecting against
realistic adversaries. In this section, we propose a definition                                        reconstruction attacks. In particular, we show that very weak
of reconstruction robustness against informed adversaries, and                                         DP guarantees suffice to protect against reconstruction when
compare it to the privacy guarantees afforded by DP. As will                                           the adversary has limited knowledge about the target point.
soon become apparent, the strength of mitigations against
                                                                                                       B. From DP to ReRo
reconstruction is necessarily going to be relative to the strength
of the prior information available to the adversary.                                                      We now show that differentially private mechanisms provide
                                                                                                       reconstruction robustness. Let us recall the definitions of
                                                                                                       approximate and Rényi DP.
A. Reconstruction Robustness
                                                                                                       Definition 3 ([6, 38, 39]). Let M : Z n → Θ be a randomized
   Our main definition focuses on bounding the success prob-                                           mechanism,  > 0, δ ∈ [0, 1] and α > 1. We say that:
ability of achieving accurate reconstruction by any (informed)
adversary. The definition is parameterized by the side informa-                                         1) M is (, δ)-DP if for any datasets D, D0 ∈ Z n differing
tion available to the adversary, captured by a probabilistic prior                                         in a single record and any event E ⊆ Θ we have
π from which the target z is sampled, and by the adversary’s                                                          P[M (D) ∈ E] − e P[M (D0 ) ∈ E] ≤ δ .
goal expressed as a measure of reconstruction error `.
                                                                                                            When δ = 0 we simply say the mechanism is -DP.
Definition 2. Let π by a prior over Z and ` : Z ×Z → R≥0 a                                               2) M is (α, )-RDP if for any datasets D, D0 ∈ Z n differing
reconstruction error function. A randomized mechanism M :                                                   in a single record we have
Z n → Θ is (η, γ)-ReRo (reconstruction robust) with respect to                                                                               α 
π and ` if for any dataset D- ∈ Z n−1 and any reconstruction                                                                    P[M (D) = θ]
                                                                                                                  Eθ∼M (D0 )                        ≤ e(α−1) .
attack R : Θ → Z we have                                                                                                        P[M (D0 ) = θ]
                                                                                                         4 Knowledge of π and D in the attack is implicit through the fact that (2)
              PZ∼π,θ∼M (D- ∪{Z}) [`(Z, R(θ)) ≤ η] ≤ γ .                                     (2)        has to hold for any reconstruction attack.




                                                                                                  11

## Page 12

The effect of the prior on ReRo bounds obtained from DP                  on Z concentrated on pairs of points with p = e1+1 . If a
is through an anti-concentration property. For prior π, error               mechanism M : Z n → Θ is (η, γ)-ReRo with respect to
function ` and error threshold η, define the baseline error as              `0/1 and every prior π ∈ Π , then M satisfies (, δ)-DP with
                                                                            δ = max{0, (e + 1)γ − e }.
             κπ,` (η) = sup PZ∼π [`(Z, z0 ) ≤ η] .
                         z0 ∈Z
                                                                            D. ReRo Against High-Dimensional, High-Uncertainty Priors
When π, ` or η are clear from the context we may drop them                     A standard “rule of thumb” says that DP only provides
to unclutter our notation. Whenever ` is a metric on Z, an                  a meaningful protection when  is a small constant. On the
upper bound on κ provides a measure of anti-concentration                   other hand, our experiment on models trained with DP-SGD
of the prior by guaranteeing that no single point has too                   (Section VI-D, Appendix E) shows that much larger values
much of probability mass concentrated around it; bounds for                 of  are successful at mitigating our RecoNN-based attack.
κ for some prior distributions are given in Section VII-D.                  This could be interpreted as a limitation of our attack in
Another interpretation of κ is as the success probability of                the presence of weak levels of DP protection. An alternative
the best oblivious reconstruction attack that ignores the output            explanation is that DP with large values of  can protect against
of M . By this interpretation, the next theorem says that if a              reconstruction attacks if the reconstruction target is high-
mechanism is RDP, the best reconstruction attack cannot have                dimensional and the adversary’s prior knowledge contains a
success probability much larger than the best oblivious attack.             large degree of uncertainty. We formalize this intuition by
Theorem 2. Fix π, ` and η > 0, and let κ = κπ,` (η). If a                   instantiating the bounds from Section VII-B on two natural
mechanism M satisfies (α, )-RDP then it also satisfies (η, γ)-             priors where κ is easy to bound: uniform and Gaussian priors.
                                               α−1
ReRo with respect to π and ` with γ = (κ · e ) α .                         A similar analysis in the context of local DP was presented in
                                                                            [41] (see Section VII-F for a detailed comparison).
   Taking α → ∞ and recalling that (∞, )-RDP is equivalent                      a) Uniform priors: Suppose training data points in Z are
to -DP [39] we obtain the following corollary.                             represented by d-dimensional real vectors and all the adversary
                                                                            knows about the target point z is a norm bound of the form
Corollary 3. Fix π, ` and η > 0, and let κ = κπ,` (η). If a
                                                                            kzk2 ≤ 1. Then it makes sense for the adversary to take as
mechanism M satisfies -DP then it also satisfies (η, γ)-ReRo
                                                                            prior the uniform distribution U(B1d (0)) over the Euclidean d-
with respect to π and ` with γ = κ · e .
                                                                            dimensional unit ball B1d (0) centered at zero. For simplicity,
   Another way to interpret Theorem 2 is through the lens                   suppose also that reconstruction error is measured in terms of
of zero-concentrated DP (zCDP) [40]. A mechanism is ρ-                      the Euclidean distance `2 . Then we have the following.
zCDP if it satisfies (α, αρ)-RDP for every α > 1. This
                                                                            Proposition 6. Fix a constant η ∈ (0, 1). Suppose M is a
definition provides a natural and convenient way to express the
                                                                            mechanism satisfying -DP with  = o(d) or ρ-zCDP with
privacy afforded by the ubiquitous Gaussian mechanism [38].
                                                                            ρ = o(d). Then M is (η, γ)-ReRo with respect to U(B1d (0))
Applying Theorem 2 to a ρ-zCDP mechanism and optimizing
                                                                            and `2 with γ = e−Ω(d) .
α to minimize the upper bound yields the following.
                                                                               This result shows that, in high-dimensional settings where
Corollary 4. Fix π, ` and η > 0, and let κ = κπ,` (η). If
                                                                            an informed adversary’s knowledge about the target datapoint
a mechanism M satisfies ρ-zCDP with ρ < log(1/κ) then it
                                                                            is only in the form a syntactic constraint like kzk2 ≤ 1, privacy
also√satisfies (η, γ)-ReRo with respect to π and ` with γ =
               √ 2                                                          parameters sub-linear in the dimension suffice to make the
e−( log(1/κ)− ρ) .                                                          reconstruction success probability negligible.
C. From ReRo to DP                                                                b) Gaussian priors: Another natural prior to consider is
                                                                            a (d-dimensional, isotropic) Gaussian distribution N (w, σ 2 Id )
     Next we investigate the reverse implication: does a strong
                                                                            specifying the adversary’s prior knowledge about the location
enough level of reconstruction robustness imply a standard
                                                                            w of the target point with some degree of uncertainty con-
definition of privacy protection like DP? We show that this is
                                                                            trolled by σ. Taking again `2 as the measure of reconstruction
indeed the case if one insists on protecting against exact re-
                                                                            error, we obtain the following.
construction simultaneously for a family of priors concentrated
on pairs of data points. From this lens, the result says that as            Proposition 7. Fix a constant η > 0. Suppose M is a
soon as a mechanism exhibits strong enough reconstruction                   mechanism satisfying -DP with  = o(d) or ρ-zCDP with
robustness to prevent membership inference it must necessarily              ρ = o(d). Then M is (η, γ)-ReRo with respect to N (w, σ 2 Id )
                                                                                                                   2η
satisfy DP.                                                                 and `2 with γ = e−Ω(d) as long as σ ≥ √ d
                                                                                                                      .
     Before stating the result we introduce the following nota-
                                                                               The idea that large values of  can protect against re-
tion. Given p ∈ (0, 1) and z, z 0 ∈ Z, z 6= z 0 , let πp,z,z0 denote
                                                                            construction when the adversary’s prior contains significant
the prior over Z that assigns probability p to z and 1 − p to
                                                                            uncertainty (i.e. it is diffused) was previously noticed in [41]
z 0 . We also let `0/1 (z, z 0 ) = 1[z 6= z 0 ].
                                                                            in the context of local DP (LDP) with priors close to uniform.
Theorem 5. Fix  ≥ 0, η ∈ (0, 1) and γ ∈ [0, 1]. Let                        Inspired by FL applications where adversaries get access to
Π = {πp,z,z0 : z, z 0 ∈ Z, z 6= z 0 } be the class of all priors           LDP gradients, the authors propose a notion of protection



                                                                       12

## Page 13

against reconstruction breaches that is more stringent than                           replacing the prior-vs-posterior condition with an odds ratio
Definition 2: it asks that the adversary cannot effectively                           condition – such modification is motivated by the observa-
reconstruct a particular feature of interest about the target point                   tion that prior-vs-posterior bounds cannot hold in general
no matter what the output of the mechanism is – in contrast,                          for uninformed adversaries unless the prior distribution over
ReRo uses an average-case requirement over the outputs of                             the dataset assumes the records are mutually independent.
the mechanism. Technically, [41, Lemma 2.2] shows that the                            Alternatively, [48] provides posterior-vs-posterior semantics
bound in Corollary 3 also holds for this worst-case notion of                         for DP in the presence of an uninformed adversary with
protection against reconstruction.5 Such worst-case guarantees,                       an arbitrary prior. In the definition of reconstruction robust-
however, are not attainable under relaxations of -DP like RDP                        ness, our use of an informed adversary with a prior over
because the latter does not enforce an almost sure bound on                           the target data point circumvents the complications arising
the privacy loss: instead, it just guarantees that the privacy                        from dependencies between points in the training data: the
loss will be small with high probability. Thus, Theorem 2 and                         prior captures the adversary’s residual uncertainty about the
Proposition 6 are natural generalizations of the results from                         target point after observing the fixed dataset. On the opposite
[41] to RDP, which is the default notion of privacy provided                          direction, several authors have proposed approaches where the
by DP-SGD and other popular private ML algorithms [42, 43].                           adversary’s uncertainty with respect to the input data of a
                                                                                      mechanism is leveraged to increase the privacy provided to
E. Is Reconstruction Robustness Useful in Practice?
                                                                                      individuals [49, 50, 51, 52]. Implicitly, these works assume a
   To deploy the bounds from Theorem 2 two things are                                 less powerful adversary than the one considered in this paper.
necessary: the description of a criterion for reconstruction error                       Most of the semantic definitions we discussed formalize
` with an associated threshold η, and an understanding of the                         the privacy protection goal without assuming the adversary is
success rate of η-approximate reconstruction by the adversary                         interested in a particular inference task; that is, protection ap-
prior to the release. Equipped with ` and η, one can then                             plies simultaneously to all possible inferences about the target
engage in a conversation with stakeholders and domain experts                         point(s). In contrast, the use of an explicit reconstruction error
to determine what success rate of reconstruction is reasonable                        ` makes the definition of reconstruction robustness syntactic in
to adjudicate to a potential adversary before the release is                          nature. Section II-B briefly discusses how the problem of de-
made. An interesting feature of Theorem 2 is that it reduces                          signing an appropriate error function for each application can
adversarial modelling to a question about determining a single                        be approached. A similar dilemma arises in location privacy,
number κπ,` (η). Furthermore, it is possible that one does not                        where distortion-based notions include an explicit measure
need to be overly conservative in estimating this number. After                       of reconstruction error [53, 54]. Nonetheless, as Theorem 5
all, the theorem bounds the success probability of the wost-                          shows, by considering a very stringent reconstruction goal
case adversary which, in particular, knows all the fixed dataset.                     and a set of sufficiently informative priors one can recover
Realistic adversaries will often have less knowledge of the                           semantic privacy notions from reconstruction robustness.
fixed dataset, so it might be possible to trade-off knowledge                            The connection between DP and protection against mem-
of the fixed dataset with the amount of diffusion required from                       bership inference is perhaps best understood via its hypothesis
the prior. We leave this question for future work.                                    testing interpretation [55, 56]. A comprehensive discussion of
F. Further Related Work                                                               the adversary implicit in the definition of DP from the hy-
                                                                                      pothesis testing standpoint can be found in [14]. Interestingly,
      a) Threat modelling and privacy semantics: The use                              [57] shows that, unlike standard DP, RDP does not admit
of informed adversaries in formal privacy analyses can be                             a hypothesis testing interpretation. A semantic (Bayesian)
tracked back to the sub-linear queries (SuLQ) framework [44].                         interpretation of RDP in terms of moment bounds on the odds
SuLQ was later subsumed by DP [6], where mentions to a                                ratio is presented in [39]. Theorem 2 provides an alternative
concrete adversary were expressly avoided in the definition                           characterization of the privacy protection afforded by RDP in
that is widely used nowadays [45]. Nonetheless, [6, Appendix                          terms of resilience to reconstruction attacks.
A] provides a “semantically flavored” definition equivalent to                              b) DP and protection against reconstruction: How stan-
DP which involves the likelihood ratio between the prior and                          dard DP offers concrete protection against reconstruction
posterior beliefs of an informed adversary about any property                         attacks has been studied in other contexts. Indeed, one of the
of the target data point. The adversarial model put forward in                        original motivations for the definition of DP was to defeat
Section II uses the same notion of informed adversary.                                database reconstruction attacks in the context of interactive
   In other frameworks where the adversary is not (necessarily)                       query mechanisms [58, 59, 60, 61, 62]. In such attacks, the
informed (e.g. Pufferfish privacy [46] and inferential privacy                        adversary receives (noisy) answers to a sequence of specially
[47]), side knowledge about the whole dataset is encoded in a                         crafted queries against a database and, if the noise is small
probabilistic prior capturing information about the individual                        enough, uses the answers to (partially) reconstruct every record
entries in the dataset as well as their statistical dependencies.                     in the database. The success of these attacks is contingent on
These frameworks extend the semantic approach to DP by                                the adversary’s ability to control these queries; in contrast, in
  5 Although the bound in [41] is stated in terms of -LDP, it is easy to see         ML applications like the ones we consider the computation
that the same holds for central -DP in the presence of an informed adversary.        performed by the mechanism is completely under the model



                                                                                 13

## Page 14

developer’s control.                                                                             R EFERENCES
   The quantitative information flow literature seeks to provide
information-theoretic bounds on data leakage in information              [1] C. Zhang, S. Bengio, M. Hardt, B. Recht, and O. Vinyals,
processing systems [63, 64]. When applied to differentially                  “Understanding deep learning requires rethinking gen-
private mechanisms, these ideas yield bounds on the protection               eralization,” in International Conference on Learning
against exact reconstruction when Z is finite. In particular,                Representations (ICLR), 2017.
when specialized to informed adversaries and translated into             [2] V. Feldman, “Does learning require memorization? a
our terminology, [65, Theorem 3] shows that any -DP mech-                   short tale about a long tail,” in ACM Symposium on
anism is (η, γ)-ReRo with η ∈ (0, 1) with respect to `0/1 and                Theory of Computing (STOC), 2020.
                          |Z|κe                                         [3] V. Feldman and C. Zhang, “What neural networks mem-
any prior π with γ ≤ |Z|+e     −1 . Taking |Z| → ∞ recovers

the bound from Corollary 3 in the case of `0/1 . Our results                 orize and why: Discovering the long tail via influence
can thus be interpreted as a generalization of this line of work             estimation,” in Conference on Neural Information Pro-
where no assumptions about Z are necessary.                                  cessing Systems (NeurIPS), 2020.
                                                                         [4] G. Brown, M. Bun, V. Feldman, A. D. Smith, and
                                                                             K. Talwar, “When is memorization of irrelevant training
                    VIII. C ONCLUSIONS                                       data necessary for high-accuracy learning?” in ACM
                                                                             Symposium on Theory of Computing (STOC), 2021.
   Our work provides compelling evidence that standard ML                [5] R. Shokri, M. Stronati, C. Song, and V. Shmatikov,
models can memorize enough information about their training                  “Membership inference attacks against machine learning
data to enable high-fidelity reconstructions in a very stringent             models,” in IEEE Symposium on Security and Privacy
threat model. By instantiating an informed adversary that                    (SP), 2017.
learns to map model parameters to training images, we suc-               [6] C. Dwork, F. McSherry, K. Nissim, and A. D. Smith,
cessfully attacked standard MNIST and CIFAR-10 classifiers                   “Calibrating noise to sensitivity in private data analysis,”
with up to 100K parameters, and showed the attack is signifi-                in Theory of Cryptography Conference (TCC), 2006.
cantly robust to changes in the training hyper-parameters. Two           [7] N. Carlini, C. Liu, Ú. Erlingsson, J. Kos, and D. Song,
aspects of our attack we would like to improve in future work                “The secret sharer: Evaluating and testing unintended
are its data and computational efficiency, and its scalability               memorization in neural networks,” in USENIX Security
to larger, more performant released models. This would not                   Symposium, 2019.
lead to real-world adversaries mounting practical attacks due            [8] N. Carlini, F. Tramèr, E. Wallace, M. Jagielski,
to the nature of our threat model, but it would enable model                 A. Herbert-Voss, K. Lee, A. Roberts, T. B. Brown,
developers to assess potential privacy leakage in models before              D. Song, Ú. Erlingsson, A. Oprea, and C. Raffel, “Ex-
deployment. Extending our attacks to reconstruct N > 1                       tracting training data from large language models,” in
targets simultaneously would also be interesting, but we expect              USENIX Security Symposium, 2021.
this to be substantially harder. For example, in this setting            [9] B. McMahan, E. Moore, D. Ramage, S. Hampson, and
our attacks against convex models lead to a problem with                     B. Agüera y Arcas, “Communication-efficient learning
more unknowns than equations. On the defenses side, we                       of deep networks from decentralized data,” in Interna-
empirically showed that DP training with large values of  can               tional Conference on Artificial Intelligence and Statistics
effectively mitigate our reconstruction attacks. Our theoretical             (AISTATS), 2017.
discussion, stemming from a new definition of reconstruction            [10] L. Zhu, Z. Liu, and S. Han, “Deep leakage from gradi-
robustness and a study of its connection to (R)DP, shows this                ents,” in Conference on Neural Information Processing
is a general phenomenon: informed reconstruction attacks can                 Systems (NeurIPS), 2019.
be prevented with large values of  under some assumptions              [11] M. Fredrikson, E. Lantz, S. Jha, S. Lin, D. Page, and
on the adversary. Validating such assumptions in particular                  T. Ristenpart, “Privacy in pharmacogenetics: An end-
applications would open the door to practical models which                   to-end case study of personalized warfarin dosing,” in
are accurate and resilient against reconstruction attacks.                   USENIX Security Symposium, 2014.
                                                                        [12] K. Ganju, Q. Wang, W. Yang, C. A. Gunter, and
                    ACKNOWLEDGMENT                                           N. Borisov, “Property inference attacks on fully con-
                                                                             nected neural networks using permutation invariant rep-
   The authors would like to thank: Leonard Berrada, Adrià                  resentations,” in ACM Conference on Computer and
Gascón and Shakir Mohamed for feedback on an earlier                        Communications Security (CCS), 2018.
version of this manuscript; Brendan McMahan for suggesting              [13] A. Suri and D. Evans, “Formalizing and estimating
the idea that random initialization in SGD might make privacy                distribution inference risks,” arXiv:2109.06024, 2021.
attacks harder which inspired some of our experiments; and              [14] M. Nasr, S. Song, A. Thakurta, N. Papernot, and N. Car-
Olivia Wiles for discussions on how to improve reconstructor                 lini, “Adversary instantiation: Lower bounds for differ-
network training on CIFAR-10. This work was done while                       entially private machine learning,” in IEEE Symposium
G.C. was at the Alan Turing Institute.                                       on Security and Privacy (SP), 2021.



                                                                   14

## Page 15

[15] M. Abadi, A. Chu, I. J. Goodfellow, H. B. McMahan,                     linear models,” Biometrika, 1976.
     I. Mironov, K. Talwar, and L. Zhang, “Deep learning with          [29] R. Zhang, P. Isola, A. A. Efros, E. Shechtman, and
     differential privacy,” in ACM Conference on Computer                   O. Wang, “The unreasonable effectiveness of deep fea-
     and Communications Security (CCS), 2016.                               tures as a perceptual metric,” in IEEE Conference on
[16] M. Fredrikson, S. Jha, and T. Ristenpart, “Model inver-                Computer Vision and Pattern Recognition (CVPR), 2018.
     sion attacks that exploit confidence information and basic        [30] P. Isola, J.-Y. Zhu, T. Zhou, and A. A. Efros, “Image-to-
     countermeasures,” in ACM Conference on Computer and                    image translation with conditional adversarial networks,”
     Communications Security (CCS), 2015.                                   in IEEE Conference on Computer Vision and Pattern
[17] S. Yeom, I. Giacomelli, M. Fredrikson, and S. Jha, “Pri-               Recognition (CVPR), 2017.
     vacy risk in machine learning: Analyzing the connection           [31] X. Mao, Q. Li, H. Xie, R. Y. Lau, Z. Wang, and
     to overfitting,” in IEEE Computer Security Foundations                 S. Paul Smolley, “Least squares generative adversarial
     Symposium (CSF), 2018.                                                 networks,” in IEEE International Conference on Com-
[18] Y. Zhang, R. Jia, H. Pei, W. Wang, B. Li, and D. Song,                 puter Vision (ICCV), 2017.
     “The secret revealer: Generative model-inversion attacks          [32] Y. Lecun, L. Bottou, Y. Bengio, and P. Haffner,
     against deep neural networks,” in IEEE Conference on                   “Gradient-based learning applied to document recogni-
     Computer Vision and Pattern Recognition (CVPR), 2020.                  tion,” Proceedings of the IEEE, 1998.
[19] A. Salem, Y. Zhang, M. Humbert, P. Berrang, M. Fritz,             [33] S. Zagoruyko and N. Komodakis, “Wide residual net-
     and M. Backes, “ML-Leaks: Model and data independent                   works,” in British Machine Vision Conference (BMVC),
     membership inference attacks and defenses on machine                   2016.
     learning models,” in Network and Distributed System               [34] S. Fort, J. Ren, and B. Lakshminarayanan, “Ex-
     Security Symposium (NDSS), 2019.                                       ploring the limits of out-of-distribution detection,”
[20] M. Nasr, R. Shokri, and A. Houmansadr, “Compre-                        arXiv:2106.03004, 2021.
     hensive privacy analysis of deep learning: Passive and            [35] H. Li, Z. Xu, G. Taylor, C. Studer, and T. Gold-
     active white-box inference attacks against centralized and             stein, “Visualizing the loss landscape of neural nets,” in
     federated learning,” in IEEE Symposium on Security and                 Conference on Neural Information Processing Systems
     Privacy (SP), 2019.                                                    (NeurIPS), 2018.
[21] A. Radford, J. Wu, R. Child, D. Luan, D. Amodei,                  [36] T. Hennigan, T. Cai, T. Norman, and I. Babuschkin,
     and I. Sutskever, “Language models are unsupervised                    “Haiku: Sonnet for JAX,” 2020. [Online]. Available:
     multitask learners,” 2019.                                             http://github.com/deepmind/dm-haiku
[22] Z. Wang, M. Song, Z. Zhang, Y. Song, Q. Wang, and                 [37] M. Jagielski, J. Ullman, and A. Oprea, “Auditing differ-
     H. Qi, “Beyond inferring class representatives: User-                  entially private machine learning: How private is private
     level privacy leakage from federated learning,” in IEEE                sgd?” Advances in Neural Information Processing Sys-
     Conference on Computer Communications (INFOCOM),                       tems, 2020.
     2019.                                                             [38] C. Dwork, K. Kenthapadi, F. McSherry, I. Mironov, and
[23] J. Geiping, H. Bauermeister, H. Dröge, and M. Moeller,                M. Naor, “Our data, ourselves: Privacy via distributed
     “Inverting gradients - how easy is it to break privacy in              noise generation,” in International Conference on the
     federated learning?” in Conference on Neural Informa-                  Theory and Applications of Cryptographic Techniques
     tion Processing Systems (NeurIPS), 2020.                               (EUROCRYPT), 2006.
[24] A. Wainakh, F. Ventola, T. Müßig, J. Keim, C. G.                 [39] I. Mironov, “Rényi differential privacy,” in IEEE Com-
     Cordero, E. Zimmer, T. Grube, K. Kersting, and                         puter Security Foundations Symposium (CSF), 2017.
     M. Mühlhäuser, “User label leakage from gradients in            [40] M. Bun and T. Steinke, “Concentrated differential pri-
     federated learning,” arXiv:2105.09369, 2021.                           vacy: Simplifications, extensions, and lower bounds,” in
[25] S. Z. Béguelin, L. Wutschitz, S. Tople, V. Rühle,                    Theory of Cryptography Conference (TCC), 2016.
     A. Paverd, O. Ohrimenko, B. Köpf, and                            [41] A. Bhowmick, J. C. Duchi, J. Freudiger, G. Kapoor,
     M. Brockschmidt, “Analyzing information leakage                        and R. Rogers, “Protection against reconstruction
     of updates to natural language models,” in ACM                         and its applications in private federated learning,”
     Conference on Computer and Communications Security                     arXiv:1812.00984, 2018.
     (CCS), 2020.                                                      [42] N. Papernot, S. Song, I. Mironov, A. Raghunathan,
[26] A. Salem, A. Bhattacharya, M. Backes, M. Fritz, and                    K. Talwar, and Ú. Erlingsson, “Scalable private learning
     Y. Zhang, “Updates-leak: Data set inference and recon-                 with PATE,” in International Conference on Learning
     struction attacks in online learning,” in USENIX Security              Representations (ICLR), 2018.
     Symposium, 2020.                                                  [43] I. Mironov, K. Talwar, and L. Zhang, “Rényi differ-
[27] P. McCullagh and J. A. Nelder, Generalized linear mod-                 ential privacy of the sampled gaussian mechanism,”
     els. Routledge, 2019.                                                  arXiv:1908.10530, 2019.
[28] R. W. Wedderburn, “On the existence and uniqueness of             [44] A. Blum, C. Dwork, F. McSherry, and K. Nissim, “Prac-
     the maximum likelihood estimates for certain generalized               tical privacy: the SuLQ framework,” in ACM Symposium



                                                                  15

## Page 16

on Principles of Database Systems (PODS), 2005.                        Review of Statistics and Its Application, 2017.
[45] F. McSherry, “I suspect the ”Discovery” had a different           [61] A. Cohen and K. Nissim, “Linear program reconstruction
     feel for the various involved people. I personally spent               in practice,” J. Priv. Confidentiality, 2020.
     a lot of time trying to remove explicit references to             [62] A. Cohen, S. Nikolov, Z. Schutzman, and J. Ullman,
     adversaries and assumptions about them.” Jan 2021.                     “Reconstruction attacks in practice,” 2020. [Online].
     [Online]. Available: https://twitter.com/frankmcsherry/                Available: https://differentialprivacy.org/diffix-attack/
     status/1354789417727234049                                        [63] G. Smith, “On the foundations of quantitative informa-
[46] D. Kifer and A. Machanavajjhala, “Pufferfish: A frame-                 tion flow,” in International Conference on Foundations
     work for mathematical privacy definitions,” ACM Trans.                 of Software Science and Computational Structures (FOS-
     Database Syst., 2014.                                                  SACS), 2009.
[47] A. Ghosh and R. Kleinberg, “Inferential privacy guar-             [64] M. S. Alvim, K. Chatzikokolakis, A. McIver, C. Morgan,
     antees for differentially private mechanisms,” in Inno-                C. Palamidessi, and G. Smith, The Science of Quantita-
     vations in Theoretical Computer Science Conference                     tive Information Flow. Springer, 2020.
     (ITCS), 2017.                                                     [65] E. ElSalamouny, K. Chatzikokolakis, and C. Palamidessi,
[48] S. P. Kasiviswanathan and A. D. Smith, “On the ’seman-                 “Generalized differential privacy: Regions of priors that
     tics’ of differential privacy: A bayesian formulation,” J.             admit robust optimal mechanisms,” in Horizons of the
     Priv. Confidentiality, 2014.                                           Mind. A Tribute to Prakash Panangaden - Essays Ded-
[49] Y. Duan, “Privacy without noise,” in ACM Conference on                 icated to Prakash Panangaden on the Occasion of His
     Information and Knowledge Management (CIKM), 2009.                     60th Birthday, 2014.
[50] R. Bhaskar, A. Bhowmick, V. Goyal, S. Laxman, and                 [66] M. Shaked and J. G. Shanthikumar, Stochastic orders.
     A. Thakurta, “Noiseless database privacy,” in Inter-                   Springer Science & Business Media, 2007.
     national Conference on the Theory and Application                 [67] S. Dasgupta and A. Gupta, “An elementary proof of a
     of Cryptology and Information Security (ASIACRYPT),                    theorem of johnson and lindenstrauss,” Random Struct.
     2011.                                                                  Algorithms, 2003.
[51] R. Bassily, A. Groce, J. Katz, and A. D. Smith, “Coupled-         [68] M. Johnson, “add gpu determinism note,” Nov 2020.
     worlds privacy: Exploiting adversarial uncertainty in sta-             [Online]. Available: https://github.com/google/jax/pull/
     tistical data privacy,” in IEEE Symposium on Foundations               4824
     of Computer Science (FOCS), 2013.                                 [69] V. Feldman and T. Zrnic, “Individual privacy accounting
[52] D. Desfontaines, E. Mohammadi, E. Krahmer, and                         via a renyi filter,” arXiv:2008.11193, 2020.
     D. Basin, “Differential privacy with partial knowledge,”          [70] “JAX activations,” https://jax.readthedocs.io/en/latest/jax.
     arXiv:1905.00650, 2019.                                                nn.html, accessed: 2022-03-25.
[53] R. Shokri, J. Freudiger, M. Jadliwala, and J. Hubaux,             [71] S. Song and D. Marn, “Introducing a New
     “A distortion-based metric for location privacy,” in ACM               Privacy Testing Library in TensorFlow.” June 2020.
     Workshop on Privacy in the Electronic Society (WPES),                  [Online]. Available: https://blog.tensorflow.org/2020/06/
     2009.                                                                  introducing-new-privacy-testing-library.html
[54] R. Shokri, G. Theodorakopoulos, J. L. Boudec, and
                                                                                                 A PPENDIX
     J. Hubaux, “Quantifying location privacy,” in IEEE Sym-
                                                                                                  P ROOFS
     posium on Security and Privacy (SP), 2011.
[55] L. Wasserman and S. Zhou, “A statistical framework for            Proof of Theorem 1. A GLM model θ is trained as the solu-
     differential privacy,” Journal of the American Statistical        tion to:
                                                                                     n
     Association, 2010.                                                            X
[56] P. Kairouz, S. Oh, and P. Viswanath, “The composition                       −     xi (g −1 (hxi , θi) − yi ) + λθ = 0 . (3)
                                                                                     i=1
     theorem for differential privacy,” in International Con-
     ference on Machine Learning (ICML), 2015.                           We solve for target point x to obtain a reconstruction attack:
[57] B. Balle, G. Barthe, M. Gaboardi, J. Hsu, and T. Sato,                      x(g(xθ) − y) = −X̄ > (g(X̄θ) − Ȳ ) − λθ .          (4)
     “Hypothesis testing interpretations and renyi differential
     privacy,” in International Conference on Artificial Intel-        (X̄, Ȳ ) = D- are resp. the fixed objects and labels, which are
     ligence and Statistics (AISTATS), 2020.                           known to the attacker. We indicate with Xj the j-th column of
[58] I. Dinur and K. Nissim, “Revealing information while              the data points. This attack assumes the model is fitted with the
     preserving privacy,” in ACM Symposium on Principles               intercept coefficient, i.e. X1 = (1, ..., 1). Equation (4) defines
     of Database Systems (PODS), 2003.                                 a system of d equations; consider the j-th of them:
[59] C. Dwork, F. McSherry, and K. Talwar, “The price
                                                                                                  X̄j> (g(X̄θ) − X̄) + λθj
     of privacy and the limits of LP decoding,” in ACM                             g(xθ) = y −
     Symposium on Theory of Computing (STOC), 2007.                                                          xj
[60] C. Dwork, A. Smith, T. Steinke, and J. Ullman, “Ex-                  Now observe that g(xθ) can be determined by the attacker
     posed! A survey of attacks on private data,” Annual               for the intercept column, j = 1; (note that also x1 = 1).



                                                                  16

## Page 17

By plugging this back into Equation (4) we get the desired           Taking α0 = α−1α
                                                                                          and applying Hölder’s inequality to the inner
form. The target label y is reconstructed similarly, by plugging        integral we get:
the solution for x into the same system.                                         Z
                                                                                                       pM (θ|z)
                                                                                     1[`(z, R(θ)) ≤ η]            π(dz)
Theorem 8 (Alternative attack to linear regression without                         Z                   pM (θ|z0 )
                                                                                                                  1/α0
intercept). Consider a linear regression model θ trained on
                                                                                     Z
dataset (X, Y ) = (X̄ ∪ {x}, Ȳ ∪ {y}); that is, θ is the unique                  ≤      1[`(z, R(θ)) ≤ η]π(dz)
                                                                                        Z
minimizer of 12 kXθ − Y k2 . (The model may or may not have                            Z            α       1/α
been fitted with an intercept term.) Then x can be retrieved                               pM (θ|z)
                                                                                   ×                     π(dz)
given θ, X̄, Ȳ , and y, as follows:                                                  Z    pM (θ|z0 )
                                                                                          Z               α      1/α
                                 p                                                 1/α0          pM (θ|z)
             >              y ± y 2 − 4(X̄θ − Ȳ )> X̄θ                          ≤κ     ·                      π(dz)     .
      x̂ = X̄ (X̄θ − Ȳ ) ·                                .                                Z    pM (θ|z0 )
                                  2(X̄θ − Ȳ )> X̄θ
                                                                        After plugging the bound above into the expression for
Note that this expression returns two candidate guesses for x.          P[`(Z, R(θ)) ≤ η] and re-arranging terms, we use Jensen’s
Proof. Write the objective as                                           inequality and the RDP assumption on M to obtain:
                                                                                                α
       1             1              1                                         P[`(Z, R(θ)) ≤ η]
         kXθ − Y k2 = kX̄θ − Ȳ k2 + (x> θ − y)2 .                                                    ≤
       2             2              2                                             κπ (η)1/α0
                                                                                 Z Z                α       1/α             !α
  Since θ is the unique minimizer we can take the gradient                                   pM (θ|z)
                                                                            ≤                            π(dz)       pM (dθ|z0 )
of the objective above and set it to zero to find the system of                   Θ    Z   pM (θ|z0 )
equations                                                                      Z Z                 α            
                                                                                          pM (θ|z)
                                                                            ≤                           pM (dθ|z0 ) π(dz)
              X̄ > (X̄θ − Ȳ ) + x(x> θ − y) = 0                                Z         pM (θ|z0 )
                                                                                   Z Θ            α
                                                                                         pM (θ|z)
                                                                            ≤ sup                      pM (dθ|z0 )
Reorganizing the terms we have x(x> θ−y) = −X̄ > (X̄θ−Ȳ ).                     z   Θ   pM (θ|z0 )
Since x> θ − y is a scalar we see that for x to satisfy this                ≤ e(α−1) .
equation it must be a multiple of the vector X̄ > (X̄θ − Ȳ );
(here we assume that X̄θ − Ȳ 6= 0). So we only need to                 The result follows from re-arranging this inequality.
consider solutions of the form x = αX̄ > (X̄θ − Ȳ ) for some
α ∈ R.                                                                  Corollary 4. Fix π, ` and η > 0, and let κ = κπ,` (η). If
  Plugging this expression for x in the system we obtain an             a mechanism M satisfies ρ-zCDP with ρ < log(1/κ) then it
equation for α:                                                         also√satisfies (η, γ)-ReRo with respect to π and ` with γ =
                                                                                       √ 2
                                                                        e−( log(1/κ)− ρ) .
      X̄ > (X̄θ − Ȳ )(α2 (X̄θ − Ȳ )> X̄θ − αy + 1) = 0
                                                                        Proof of Corollary 4. Theorem 2 yields the bound γ =
                                                                                 α−1
so                                                                      (κ · eαρq
                                                                                ) α for any α > 1. This is minimized by taking
                                                                                  log(1/κ)
               α2 (X̄θ − Ȳ )> X̄θ − αy + 1 = 0                         α =           ρ    , which is greater than 1 by assumption.
                                                                        Plugging this value of α into γ and re-organizing the terms
Solving for α we get the desired expression.                            completes the proof.

Theorem 2. Fix π, ` and η > 0, and let κ = κπ,` (η). If a               Theorem 5. Fix  ≥ 0, η ∈ (0, 1) and γ ∈ [0, 1]. Let
mechanism M satisfies (α, )-RDP then it also satisfies (η, γ)-         Π = {πp,z,z0 : z, z 0 ∈ Z, z 6= z 0 } be the class of all priors
                                               α−1
ReRo with respect to π and ` with γ = (κ · e ) α .                     on Z concentrated on pairs of points with p = e1+1 . If a
                                                                        mechanism M : Z n → Θ is (η, γ)-ReRo with respect to
Proof of Theorem 2. Fix arbitrary R : Θ → Z, D- ∈ Z n−1                 `0/1 and every prior π ∈ Π , then M satisfies (, δ)-DP with
and z0 ∈ Z. Let Z ∼ π, DZ = D- ∪{Z} and θ ∼ M (DZ ). We                 δ = max{0, (e + 1)γ − e }.
write pM (θ|z) = P[M (Dz ) = θ] to denote the output density
of M on input Dz . Then the probability P[`(Z, R(θ)) ≤ η]               Proof of Theorem 5. Fix arbitrary D- ∈ Z n−1 , z, z 0 ∈ Z,
equals                                                                  z 6= z 0 , and E ⊆ Θ. Define the reconstruction mapping RE
 Z Z                                                                    given by
        1[`(z, R(θ)) ≤ η]pM (dθ|z)π(dz)
                                                                                                   (
  Z Θ
                                                                                                     z if θ ∈ E ,
                                                                                          RE (θ) =
                                                                                                     z 0 if θ ∈
                                                                                                              /E .
    Z Z
                                          pM (θ|z)
 =         1[`(z, R(θ)) ≤ η]pM (dθ|z0 )              π(dz)
                                         p M (θ|z0 )
    ZZ ZΘ
                                                                       By the ReRo assumptions on M we have
                               pM (θ|z)
 =           1[`(z, R(θ)) ≤ η]             π(dz) pM (dθ|z0 ) .                     PZ∼πp,z,z0 ,θ∼M (DZ ) [RE (θ) = Z] ≤ γ .
     Θ     Z                   p M (θ|z0 )




                                                                   17

## Page 18

On the other hand, by definition of πp,z,z0 and RE we have                   The remaining of the proof follows the same pattern as in
                                                                             Proposition 6.
    PZ∼πp,z,z0 ,θ∼M (DZ ) [RE (θ) = Z] =
          1                          e                                                                   A PPENDIX
     =        P[M (Dz ) ∈ E] +        P[M (Dz0 ) ∈
                                                   / E]                                       A DDITIONAL E XPERIMENTAL R ESULTS
       e +1                        e +1
       P[M (Dz ) ∈ E] − e P[M (Dz0 ) ∈ E] + e                              A. Randomness from Released Model Initialization
     =                                             .
                           e + 1
Thus, we get                                                                 TABLE III: Reconstruction metrics with and without ran-
                                                                             dom released model initialization for different released model
       P[M (Dz ) ∈ E] − e P[M (Dz0 ) ∈ E]                                   learning rate and momentum hyperparameters on MNIST. See
        ≤ (e + 1)γ − e ≤ max{0, (e + 1)γ − e } .                         section V-B for a description of each metric.
Proof of Proposition 6. Let π = U(B1d (0)) and write Vol(A)                   Randomly initialize       Released model       Released model
                                                                                                                                                   LPIPS          MSE          KL
                                                                               released models           learning rate         momentum
to denote the Eucliean volume of a set A ⊂ Rd . By definition
                                                                                                              0.01                  0.0            0.3342     0.0693          5.2477
of the baseline error, for η ∈ (0, 1) we have                                                                 0.01                  0.9            0.3326     0.0691          5.2218
                                                                                         3
                                                                                                              0.20                  0.0            0.3326     0.0692          5.3599
                       Vol(B1d (0) ∩ Bηd (z0 ))                                                               0.20                  0.9            0.3226     0.0695          5.5261
   κπ,`2 (η) = sup                              = η d = e−Ω(d) ,                                              0.01                  0.0            0.0197     0.0041          0.0140
                  z0       Vol(B1d (0))                                                                       0.01                  0.9            0.0225     0.0049          0.0179
                                                                                         7
                                                                                                              0.20                  0.0            0.0286     0.0063          0.0357
where the calculation follows by the standard volume formula                                                  0.20                  0.9            0.0382     0.0089          0.0414
for d-dimensional Euclidean balls. Plugging this expression in
Corollary 3 shows that any -DP mechanism with  = o(d)
provides (η, γ)-ReRo with respect to π and ` with γ = e−Ω(d) .                                  No random initialization                    Random initialization
                                                                                    35
A similar claim follows from Corollary 4 applied to ρ-zCDP                          30                                         30
mechanisms with ρ = o(d).                                                           25                                         25
                                                                                    20                                         20
Proposition 7. Fix a constant η > 0. Suppose M is a                                 15                                         15
mechanism satisfying -DP with  = o(d) or ρ-zCDP with                              10                                         10
                                                                                     5                                          5
ρ = o(d). Then M is (η, γ)-ReRo with respect to N (w, σ 2 Id )                       0                                          0
and `2 with γ = e−Ω(d) as long as σ ≥ √2η
                                          .                                                  0.76 0.77 0.78 0.79 0.80 0.81                0.6      0.8      1.0         1.2
                                        d
                                                                             Fig. 11: On the MNIST dataset, given a target point z we
Proof of Proposition 7. Let Z ∼ N (0, I) and Fη (z0 ) =
                                                                             train 1K released models with (blue) and without (orange) this
P[kZ + z0 k2 ≤ η 2 ]. First we claim that argmaxz0 Fη (z0 ) = 0.
                                                                             point included in two settings: when each model is initialized
To see this, fix z0 and let z̄0 = z0 /kz0 k. We can then write the
                                                                             with a new random seed, and when each model has the same
orthogonal decomposition Z = Zk + Z⊥ with Zk = hZ, z̄0 iz̄0 ,
                                                                             initialization. We plot the distribution of losses on this target
where Zk and Z⊥ are independent multivariate Gaussians. By
                                                                             point in these two settings. Clearly, when there is no model
orthogonality we have kZ +z0 k2 = kZ⊥ k2 +(hZ, z̄0 i+kz0 k)2 ,
                                                                             randomization the distributions are perfectly separable and so
which is a sum of independent chi-squared random variables.
                                                                             membership is easy to infer, while in the random setting, the
Note hZ, z̄0 i ∼ N (0, 1), and let f be the density function
                                                                             distributions nearly perfectly overlap implying membership
of kZ⊥ k2 . Using that for a standard normal random variable
                                                                             may be more difficult.
W ∼ N (0, 1) we have P[(W + a)2 ≤ t] ≤ P[W 2 ≤ t] for all
a, t ∈ R (see, e.g., [66, Example 1.A.27]), we get
                    Z                                                           In Table III, we show results both with and without ran-
        Fη (z0 ) = P[(W + kz0 k)2 ≤ η 2 − t]f (t)dt                          domization from initialization for different released model
                    Z                                                        learning rates on the MNIST dataset. The average MSE with
                 ≤ P[W 2 ≤ η 2 − t]f (t)dt = Fη (0) .                        and without random initialization was 0.0089 and 0.0695,
                                                                             respectively. The choice of learning rate negatively impacts
This proves the claim. For ν = N (w, σ 2 I) this implies                     the attack in settings where initial parameters are known, but
                                                                             not when initial parameters are unknown, since the attack fails
κν,`2 (η) = sup PZ∼ν [kZ − z0 k ≤ η]                                         for any choice.
             z0
                                                                                The attack fails when the adversary does not have knowl-
         = sup PZ∼N (0,I) [kZ + z0 k2 ≤ η 2 /σ 2 ] = Fη/σ (0) .
             z0                                                              edge of the initial parameters of the released model and
                                                                             so must instantiate each shadow model used to train the
Therefore, using a tail lower bound for chi-squared random
                                                                             attack with a new seed that controls the selection of initial
variables [67, Lemma 2.2] we get
                                                                             parameters. We provide evidence that it may not be possible
                                              2          2     
                                  d
                                          1− ση2 d +log ση2 d                to perform a reconstruction attack in this setting by appealing
                  κν,`2 (η) ≤ e   2
                                                                    .
                                                                             to a simpler task of inferring membership, and demonstrating
                           2η
In particular, for σ ≥   we get κν,`2 (η) ≤ e−Ω(d) – this
                           √
                             d
                                                                             this problem is also difficult without knowledge of the initial
follows from a simple calculation using that 5/8 < log 2.                    parameters. We instantiate an informed MIA as described in



                                                                        18

## Page 19

Section II on the MNIST dataset. Specifically, given a target                                                                                           C. Adversary Knowledge of Starting Point: Initialization vs
point z we train 1K released models with and without this                                                                                               Near Convergence
point included (but with the same fixed set) in two settings:
when each model is initialized with a new seed (differing                                                                                                                 300
initial parameters), and when each model is initialized with                                                                                                                                                   From initialization
the same seed (identical initial parameters). In Figure 11,
                                                                                                                                                                          200                                  From pre-trained
we plot the distribution of losses on this target point in                                                                                                                100
these two settings. Clearly, when there is no initial parameter                                                                                                             0
randomization the distributions are perfectly separable and so                                                                                                                  0.00   0.05   0.10                    0.15    0.20
membership is easy to infer, while in the random setting, the                                                                                                                                 MSE
distributions nearly perfectly overlap implying membership                                                                                              Fig. 13: A histogram of MSE for 1K released model targets for
may be more difficult, if not impossible. Note that if released                                                                                         an adversary that observes the initial parameters compared to
model training was fully deterministic, the distribution of                                                                                             first observing a pre-trained released model near convergence.
losses on the target point in the setting with no random                                                                                                We also give the NN oracle for reference.
initialization would collapse to a point distribution. However,
all our models are trained with JAX on GPUs that compile                                                                                                   By default we assume the adversary knows the initial
with non-deterministic reductions, introducing a small source                                                                                           released model parameters, motivated by scenarios where the
of randomness [68].                                                                                                                                     random seed used to generate initial parameters is made public
                                                                                                                                                        or is leaked. Another motivating example is that of federated
                                                                                                                                                        learning, where an adversary participates in the learning pro-
                                                                                                                                                        tocol. However, in such a setting, it is not guaranteed the
                                                                                                                                                        adversary will observe a model at it’s initial state. If the
                                                                                                                                                        adversary is only included in the protocol after a sufficient
B. Transfer Learning from a Reconstructor Network Trained                                                                                               number of time steps, the state at which they first observe
on a Different Fixed Set                                                                                                                                released model parameters may be close to convergence. Here,
                                                                                                                                                        we measure how reconstructions are affected by this subtle
                                                                                                                                                        assumption. We pre-train a released model on 10K MNIST
                                                                                                                                                        images (this model already achieves > 92% MNIST test set
                                                                                                                                                        accuracy), and then following the experimental set-up reported
                              With fine-tuning        Without fine-tuning                 10 1          With fine-tuning     Without fine-tuning        in Section V on the remaining MNIST data, and compare

Average MSE                                                                 Average MSE
              10 1
                                                                                                                                                        to a released model in the standard setting where no pre-
                                                                                                                                                        training occurs. Figure 13 shows the MSE for each 1K released
                     0   10     100       1K     2K         4K       49K                         0     1K           5K        10K           49K         model target in both settings. Clearly there is a difference
                              Attack training set size                                                  Attack training set size
                                                                                                                                                        in reconstruction fidelity that depends on the step at which
                     (a) MNIST, |D- | =                                                          (b) CIFAR-10, |D- | =
                                                                                                                                                        the adversary first observes the released model parameters. A
                     |D-0 | = 10K, leaving a                                                     |D-0 | = 5K, leaving a
                     maximum 49K shadow                                                          maximum 49K shadow                                     model that has nearly converged may be less dependent / not
                     models.                                                                     models.                                                memorize it’s newly seen training data, making reconstructions
                                                                                                                                                        more challenging.
Fig. 12: Fine-tuning the reconstruction network for a new
target. The reconstruction network is initially trained to attack                                                                                       D. Visualization of Easy and Hard CIFAR-10 Reconstructions
a released model trained with fixed dataset D- , and then fine-
tuned for a new released model trained with fixed dataset                                                                                               Target                                Target


D-0 . Interestingly, the reconstructor network can do zero-shot
learning on MNIST images, despite being trained on entirely
separate data (i.e. D-0 ∩ D- = ∅).                                                                                                                      Reconstruction                        Reconstruction




                                                                                                                                                                         (a) Smallest MSE                            (b) Largest MSE
                                                                Fig. 14: Example of the six smallest and size largest MSE
   Given a reconstructor network, φ, trained to attack released reconstructions for CIFAR-10.
models of the form θ = AD- (z), can the adversary amortize
the cost training a new φ0 that aims to attack a released          In Figure 14 we show the six reconstructed CIFAR-10
model θ0 = AD-0 (z), where D-0 ∩ D- = ∅? On both MNIST examples with smallest MSE and six examples with largest
and CIFAR-10, in Figure 12 we show that fine-tuning the MSE out the 1K targets used for evaluation. The easiest targets
reconstructor φ on only a small number of shadow models to reconstruct correspond to structurally simple images with
can reach comparative performance to a reconstructor trained a constant background, while the most difficult often have
from scratch on substantially more data.                         complex background and color schemes.



                                                                                                                                                   19

## Page 20

E. Reconstructing Against a Released Model Trained with DP                                                                7850 parameters in the first layer and 110 in the second,
on CIFAR-10                                                                                                               by only using the second layer as inputs to the attack, we
                                                                                                                          reduce the dimensionality of attack inputs by 98%. Using
                                                                                           45                             only the second layer of released model for the input to
                       0.06


         Average MSE                                                                        Test accuracy
                                                                                           40                             the reconstructor network marginally increases average MSE,
                       0.04                                                                35                             but substantially reduces the dimensionality of inputs, thereby
                       0.02                                                                30                             improving efficiency during training the attack.
                                                                                           25
                               100 101 102 103 104 105 106 Clip No                                                        G. Variance over Different Initializations
                                                           only DP-GD

Fig. 15: Average MSE of reconstructions and test accuracy of                                                                             10 1                                                                                              10 1

released model using (, δ)-DP on the CIFAR-10 dataset.                                                                                  10 2                                                                                              10 2
                                                                                                                          MSE                                                                                                        MSE
                                                                                                                                         10 3                                                                                              10 3
                                                                                                                                         10 4
   We perform analogous DP experiments as in Section VI-D            0    200   400       600    800 1000 0 2       4         6  8
                                                                              Test image (index)              Test image (index)
for CIFAR-10. Gradients are clipped to have a maximum `2        (a) Variance in reconstructions (b) Each seed is a different
norm of 10, and Gaussian noise is added such that the model     over ten different experiment colour (shown for targets out of
is (, δ = 10−5 )-DP. In Figure 15 we see that again, a large   runs (ten different initial param- 1K).
 in (, δ)-DP successfully mitigates against reconstruction    eter configurations).
attacks while preserving test accuracy in comparison to non- Fig. 17: Variance in MSE across ten different experimental
DP training.                                                  runs each with a different initial parameter configuration for
F. Size of Released Model                                     the release model, for the MNIST dataset.

                        10 1                                        We repeat our default reconstruction attack on MNIST ten


          Average MSE
                                                                 times, where at each repetition we will sample a new seed
          10 2                                                   controlling initial parameters over that experiment run. We
          10 3
                                                                 the measure how consistent our experimental results are for
                                                                 different choices of seeds. From Figure 17 we can see that
                  1           10          100          100*      while there is variance in results, almost all reconstructions
                     Released model hidden layer width           lie close or below the NN oracle distance in Figure 3a. One
Fig. 16: Average MSE for different widths of a 1-hidden layer may wonder if certain seeds are more amenable to attacks
released model on MNIST. We denote the attack that only uses than others? That is, are there configurations of initial released
the second layer of the released model by *.                     model parameters that result in better reconstructions across all
                                                                 target points in comparison to other initializations? We show
                                                                 this is not the case in Figure 17b by marking each seed in
 TABLE IV: How the size of the released model impacts a different color and showing the MSE for ten test targets
 the reconstruction attack on MNIST. We denote the case over the ten different seeds; this highlights that the ordering
 where the attack only uses the second layer of the released of seeds with respect to MSE changes for different images.
 model by *, resulting in a significant decrease in attack input
 dimensionality.                                                 H. Effect of Batch Size, Learning Rate, and Fixed Set Size on
                                                                 MNIST Reconstructions
                                     Number of         Dimensionality of input
  Hidden layer width                                                              LPIPS     MSE              KL
                                trainable parameters   to reconstructor network
  1                                     805                     805               0.0325   0.0079           0.0448                      10 1



                                                                                                                                                                                              LPIPS distance
                                                                                                                                                                                                               10 1                                                      10 1


                                                                                                                          Average MSE
  10                                   7960                    7960               0.0392   0.0089           0.0516                      10 2
                                                                                                                                                                                                                                                                    KL
  100                                 79420                    79420              0.0338   0.0079           0.0258                      10 3
                                                                                                                                                                                                               10 2                                                      10 2
  100*                                79420                     1010              0.0477   0.0124           0.0840
                                                                                                                                                100               1000                10000                           100               1000                10000               100               1000                10000
                                                                                                                                                      Released model fixed set size                                         Released model fixed set size                             Released model fixed set size


   Here we expand on our investigation around the interplay
between size of the released model and reconstruction success Fig. 18: Reconstruction metrics (on MNIST) for different fixed
by varying the width of the released model hidden layer set sizes, D- . We observe a slight increase in in reconstruction
between 1, 10, and 100 for the MNIST dataset. Figure 16 error across all metrics when |D- | grows.
and Table IV show that the width of the hidden layer does
not significantly affect reconstruction, as all have an average  We summarize other aspects of the training procedure of the
MSE on the 1K targets far below the NN oracle of 0.0232. released model that impact the quality of reconstructions on
We also investigate the case in which the attacker only trains the MNIST dataset. Firstly, larger learning rates when training
and evaluates the attack using the second layer of the shadow the released model can negatively influence the quality of
model (and released model) for the MNIST dataset. Because reconstructions in SGD (i.e. using mini-batches), but in full-
the architecture of the 1-hidden layer released model has batch gradient descent we observed similar a MSE across



                                                                                                                     20

## Page 21

different learning rates (cf. Figure 23). Secondly, in Figure 18,        data memorization [2] and individual privacy accounting in
we measure the influence of the size of the fixed set, by varying        differential privacy [69] have used the gradient norm of a
it between 100, 1K, and 10K (which is the default in our                 model with respect to the loss induced by a training point as
MNIST experiments). Interestingly, we only observe a small               a measure of memorization or privacy leakage. In Figure 20,
decrease in MSE as the fixed set size decreases.                         we evaluate the MSE between target and reconstructions for
                                                                         each 1K target point on MNIST, and also plot the sum of
 I. Correlation between Metrics on CIFAR-10
                                                                         gradient norms over training. The two quantities are weakly
   0.03                          0.03
                                                                         correlated with one another, however one may expect that
   0.02                          0.02
                                                                         the two would be inversely correlated if examples that are
MSE                                       MSE                            strongly memorized are easier to reconstruct – targets with
   0.01                          0.01

   0.00                          0.00                                    a larger gradient norm throughout training are outliers that
         0.1  0.2  0.3  0.4 0.5       0.0 0.5 1.0 1.5    2.0 2.5 3.0 3.5
                  LPIPS                               KL                 the released model must necessarily memorize to perform
                                                                         well on ([2]). We conjecture that the effect we are observing
Fig. 19: Correlation between different metrics over 1K released stems from “outliers” that are harder to reconstruct not because
model targets for CIFAR-10.                                              the released model memorizes them less, but because they’re
                                                                         also outliers for the RecoNN, and therefore target where the
    We measure the correlation between MSE, LPIPS, and KL reconstructor also performs poorly.
 on the 1K test targets for CIFAR-10 in Figure 19, and observe
 similar relationships between the metrics as in Figure 5a and
 Figure 5b.
J. Expanded Investigation into Factors that Affect CIFAR-10                          L. Fine-Grained Analysis of CIFAR-10 Reconstructions over
Reconstructions                                                                      Released Model Training Epochs
   In Table X, we investigate reconstructions under different
released model optimizers, fixed set sizes and number of train-
ing epochs. We find that the dominant factor in reconstruction
fidelity is the number of training epochs of the released model.
A smaller number of training epochs and smaller fixed set


                                                                                           Average MSE
size improves the quality of reconstructions. Note also that
the ability to reconstruct does not seem to be correlated with                                           10 2
overfitting or (standard) membership inference success, and
that the attack succeeds for different choices of optimizer.
   Due to the size of the released model, and other restrictions                                                 1      50     100    150    200      260
such as full-batch training with no regularizers, the test ac-                                                  Number of training epochs (released model)
curacy of the released model for which we can successfully                           Fig. 21: How average MSE increases with the number of
perform attacks is approximately 35-50%. Improving the ef-                           training epochs of the released model for CIFAR-10.
ficiency of the attack such that it can scale to larger released
models is a challenge to address in future work.
K. Correlation between Gradient Norm and Ease of Recon-
                                                                                        As we observed in Appendix J, reconstructing CIFAR-10
struction
                                                                                     images is sensitive to the number of training epochs of the
                                                                                     released model. We perform a fine-grained analysis to inspect
             10 1
                                                                                     at what epoch the attack becomes unsuccessful. This can be
             10 2                                                                    seen in Figure 21, where we plot average MSE over 1K
       MSE
             10 3                                                                    released model targets as a function of the number of training
                                                                                     epochs. MSE slowly increases with number of epochs up until
                           10 2                                                      approximately 240-250 epochs, at which point we observe
             Sum of gradient norm of released model (|| (z) ||) over training
                                                                                     that “reconstructability” undergoes a phase transition. Initially,
 Fig. 20: For each target point z in the 1K released model                           we conjectured this was due to non-determinism from GPU
 target set, we plot MSE against gradient norm k ∂`(z)
                                                   ∂θ k for                          training increasing the variance of shadow model parameters
 MNIST.                                                                              for a larger number of training epochs. However, when we
                                                                                     implemented shadow model training in a deterministic set-
   Following on from Appendix C, we investigate the rela-                            up (using TPUs) we observed no difference in experimental
tionship between reconstruction and the gradient norm of loss                        outcomes. We leave a more in-depth investigation into the
with respected to released model parameters computed on                              relationship between reconstruction success and number of
the target point through training. Recent work on training                           training epochs for future work.



                                                                                21

## Page 22

M. ReLU Activations in Released Model                                                                                   TABLE VI: Experimental setup.
                                                                                                                                         MNIST                         CIFAR10
                                   1.0
                                                                                                                                      28 × 28 (grayscale)                32 × 32 (RGB)




      Fraction of zero gradients
                                                                                                              Resolution
                                   0.8                                                                        Size                                  70K                            60K
                                                                                                     Data     Fixed size                            10K                             5K
                                   0.6                                                                        Shadow size                           59K                            54K
                                   0.4                                                                        Test targets                           1K                             1K

                                   0.2
                                                                                                              Type                                 MLP                            CNN
                                          conv_2d_0_w         linear_0_w                                      Architecture      1-hidden layer, width 10                      Table VII
                                          conv_2d_1_w         logits_w                               θ, θ̄
                                   0.0                                                                        Activations                           ELU                            ELU
                                            20           40                60        80   100
                                                                  Epoch                                       Parameters                             8K                           55K

Fig. 22: Evidence on CIFAR-10 reconstruction task that ReLU                                                   Type                                  MLP                Transposed CNN
                                                                                                              Architecture    2-hidden layers, width 1K                      Table VIII
activations make reconstruction attacks harder. For the target,                                       φ
                                                                                                              Activations                          ReLU                          ReLU
z, we plot ∂`(z)
              ∂θ   for each layer in the released model θ,                                                    Parameters                           9.7M                         226M
throughout training. A large fraction of these gradients are                                                  Algorithm                   GD+Momentum                  GD+Momentum
zero, implying less influence of this additional point on the                                                 Loss                         Cross-entropy                Cross-entropy
                                                                                                      A       Learning rate                          0.2                         0.01
trained model, in comparison to other activations that have                                                   Momentum                               0.9                          0.9
non-zero gradients everywhere.                                                                                Epochs                                 100                          100
                                                                                                              Algorithm                         RMSProp                      Adam
                                                                                                              Loss                             MAE+MSE         +LPIPS+Discriminator
TABLE V: Comparison of reconstructions for different re-                                                      Learning rate                       0.001                     0.0001
                                                                                                      R
                                                                                                              Weight decay                            0                     0.0001
leased model activations on MNIST. Please refer to [70] for a                                                 Batch size                            128                        128
description of each activation function.                                                                      Epochs                                100                       1000

                                   Activation           Average MSE over 1K test targets
                                   ReLU                                     0.0182                               TABLE VII: CIFAR-10 released model, θ.
                                   max(−0.5, x)                             0.0096
                                   ELU                                      0.0089                                  Layer               Parameters
                                   Sigmoid                                  0.0085
                                   Softplus                                 0.0083                                  Convolution         16 filters of 4 × 4, strides 2
                                   Swish                                    0.0091                                  Convolution         32 filters of 4 × 4, strides 1
                                   Leaky ReLU                               0.0092                                  Fully connected     10 units
                                   Tanh                                     0.0086                                  Softmax             10 units
                                   CELU                                     0.0077
                                   SELU                                     0.0083
                                   GELU                                     0.0088
                                   Identity                                 0.0085                           TABLE VIII: CIFAR-10 reconstructor network, φ.
                                                                                                                Layer                       Parameters
   As we saw in Section VI-B, released models with ReLU                                                         Fully connected             4096 units
activations tend to be harder to attack in comparison to other                                                  Reshape                     64 × 64
                                                                                                                Transposed convolution      32 filters of 5 × 5, strides 2
activation functions with non-zero gradients almost every-                                                      Transposed convolution      3 filters of 5 × 5, strides 2
where, and result in poor quality reconstructions (an MSE
larger than the NN oracle distance). We conjecture that this
is caused by a large fraction of parameters receiving zero                                           TABLE IX: CIFAR-10 attack PatchGAN Discriminator model.
gradients at each step of training, thereby diminishing the
mutual information shared between model parameters and the                                                           Layer            Parameters
unknown target training point. In Figure 22, for each layer                                                          Convolution      64 filters of 4 × 4, stride 2
of the released model, we show the fraction of parameters                                                            Convolution      128 filters of 4 × 4, stride 2
                                                                                                                     Convolution      256 filters of 4 × 4, stride 2
that received zero gradient when computing the loss of the                                                           Convolution      512 filters of 4 × 4, stride 1
unknown training point. Over 80% of the parameters in                                                                Convolution      1 filter of 4 × 4, stride 1
the convolutional layers have zero gradients. Additionally, in
Table V we compare reconstructions against released models
that employ different activation functions, and find that ReLU
remains the outlier. Note that we also reconstruct against a
released model that uses a modified version of ReLU that has
zero gradient for x < −0.5, and find that allowing a small
negative signal is enough to reach parity with reconstruction
MSE on smooth activations or activations that contain a non-
zero signal almost everywhere.



                                                                                                22

## Page 23

TABLE X: Reconstruction metrics for different released model learning hyperparameters on the CIFAR-10 dataset. We also
include a column denoting the membership inference AUC for the released model using [71] and show that vulnerability
to reconstruction attacks occurs even when standard membership inference attacks pose little risk. For reference the nearest
neighbor oracle distance for the CIFAR-10 dataset is 0.0291, and so we judge a reconstruction to be successful if it is below
this value. The Adam optimizer is set with a learning rate of 0.002.
                                                                       Released model    Released model
  Fixed set size     Optimizer     Training epochs   MSE      LPIPS                                       Membership AUC   OOD shadow target
                                                                        train accuracy    test accuracy
                                        100          0.0041   0.1861        0.451            0.327             0.61
                   GD + momentum        250          0.0126   0.3117        0.759            0.324             0.80
                                        500          0.0170   0.3594        0.998            0.328             0.89
  1K
                                        100          0.0052   0.2042        0.952            0.299             0.87
                       Adam             250          0.0065   0.2355        1.000            0.300             0.92
                                        500          0.0068   0.2428        1.000            0.303             0.91
                                        100          0.0049   0.2070        0.392            0.388             0.51
                   GD + momentum        250          0.0201   0.3863        0.461            0.401             0.60               7
                                        500          0.0761   0.5272        0.610            0.451             0.61
  5K
                                        100          0.0052   0.2179        0.546            0.395             0.63
                       Adam             250          0.0062   0.2148        0.844            0.418             0.75
                                        500          0.0143   0.3460        0.999            0.421             0.87
                                        100          0.0209   0.4184        0.401            0.397             0.52
                   GD + momentum        250          0.0385   0.4851        0.420            0.410             0.52
                                        500          0.0761   0.5287        0.514            0.473             0.54
  10K
                                        100          0.0081   0.2501        0.477            0.443             0.56
                       Adam             250          0.0208   0.3950        0.662            0.470             0.66
                                        500          0.0357   0.4930        0.937            0.474             0.73
                                        100          0.0039   0.1929        0.419            0.400             0.55
                   GD + momentum        500          0.0563   0.5260        0.503            0.501             0.51
                                        2000         0.0693   0.5350        0.726            0.633             0.55
  50K                                                                                                                         CIFAR-100
                                        100          0.0109   0.3042        0.422            0.436             0.51
                       Adam             500          0.0653   0.5585        0.546            0.541             0.52
                                        2000         0.0721   0.5727        0.730            0.596             0.57




                                                                       23

## Page 24

10 1                                                              10 1                                                              10 1                                                              10 1


Average MSE                                                       Average MSE                                                       Average MSE                                                       Average MSE
                                             Known data seed
                                             Unknown data seed
                         10 2                                                              10 2                                                              10 2
                                                                                                                                                                                                                               10 2
                                128 256 512 1024 2048 4096 full                                   128 256 512 1024 2048 4096 full                                   128 256 512 1024 2048 4096 full                                   128 256 512 1024 2048 4096 full
                           Released model training batch size                                Released model training batch size                                Released model training batch size                                   Released model training batch size
       (a) Learning rate 0.01, momen-(b) Learning rate 0.01, momen-(c) Learning rate 0.2, momentum(d) Learning rate 0.2, momentum
       tum 0.                        tum 0.9.                      0.                             0.9.




Average LPIPS distance                                            Average LPIPS distance                                            Average LPIPS distance                                            Average LPIPS distance
                                            Known data seed                                0.3                                                               0.3                                                               0.3
                                            Unknown data seed
                         0.10                                                              0.2                                                               0.2                                                               0.2

                         0.05                                                              0.1                                                               0.1                                                               0.1

                                128 256 512 1024 2048 4096 full                                  128 256 512 1024 2048 4096 full                                   128 256 512 1024 2048 4096 full                                   128 256 512 1024 2048 4096 full
                           Released model training batch size                                Released model training batch size                                Released model training batch size                               Released model training batch size
       (e) Learning rate 0.01, momen-(f) Learning rate 0.01, momentum(g) Learning rate 0.2, momentum(h) Learning rate 0.2, momentum
       tum 0.                        0.9.                            0.                             0.9.
                         2.0                 Known data seed                               10.0
                                             Unknown data seed                                                                                               10.0                                                              10


Average KL                                                                                                                                                                                            Average KL
                         1.5

                                                                                                                                    Average KL
                                                                                            7.5

                                                                  Average KL
                                                                                                                                                              7.5
                         1.0                                                                5.0                                                               5.0                                                               5
                         0.5                                                                2.5                                                               2.5
                         0.0                                                                0.0                                                               0.0                                                               0
                               128 256 512 1024 2048 4096 full                                    128 256 512 1024 2048 4096 full                                   128 256 512 1024 2048 4096 full                                  128 256 512 1024 2048 4096 full
                           Released model training batch size                                    Released model training batch size                            Released model training batch size                              Released model training batch size
       (i) Learning rate 0.01, momentum(j) Learning rate 0.01, momentum(k) Learning rate 0.2, momentum(l) Learning rate 0.2, momentum
       0.                              0.9.                            0.                             0.9.
Fig. 23: How randomness from data sub-sampling affects reconstructions on MNIST. Each row shows a different metric
(MSE, LPIPS or KL) as a function of the batch size used in training the released model, for settings when the adversary
does and does not know the seed from which data sub-sampling is initiated. Each column corresponds to a released model
trained with a different learning rate and momentum setting.




                                                                                                                                    24

## Page 25

Fig. 24: More examples of CIFAR-10 reconstructions in the default attack setting. Odd columns are reconstructions and even
columns are targets.




                                                           25
