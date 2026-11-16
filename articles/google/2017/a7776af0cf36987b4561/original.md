# Cognitive Psychology for Deep Neural Networks: A Shape Bias Case Study

Source: https://arxiv.org/pdf/1706.08606

## Page 1

Cognitive Psychology for Deep Neural Networks:
                                                                              A Shape Bias Case Study


                                                               Samuel Ritter * 1 David G.T. Barrett * 1 Adam Santoro 1 Matt M. Botvinick 1


                                                                   Abstract                                1. Introduction




arXiv:1706.08606v2 [stat.ML] 29 Jun 2017
                                                                                                           During the last half-decade deep learning has significantly
                                                                                                           improved performance on a variety of tasks (for a review,
                                                 Deep neural networks (DNNs) have achieved                 see LeCun et al. (2015)). However, deep neural network
                                                 unprecedented performance on a wide range of              (DNN) solutions remain poorly understood, leaving many
                                                 complex tasks, rapidly outpacing our understand-          to think of these models as black boxes, and to question
                                                 ing of the nature of their solutions. This has            whether they can be understood at all (Bornstein, 2016;
                                                 caused a recent surge of interest in methods              Lipton, 2016). This opacity obstructs both basic research
                                                 for rendering modern neural systems more inter-           seeking to improve these models, and applications of these
                                                 pretable. In this work, we propose to address the         models to real world problems (Caruana et al., 2015).
                                                 interpretability problem in modern DNNs using
                                                                                                           Recent pushes have aimed to better understand DNNs:
                                                 the rich history of problem descriptions, theo-
                                                                                                           tailor-made loss functions and architectures produce more
                                                 ries and experimental methods developed by cog-
                                                                                                           interpretable features (Higgins et al., 2016; Raposo et al.,
                                                 nitive psychologists to study the human mind.
                                                                                                           2017) while output-behavior analyses unveil previously
                                                 To explore the potential value of these tools,
                                                                                                           opaque operations of these networks (Karpathy et al.,
                                                 we chose a well-established analysis from de-
                                                                                                           2015). Parallel to this work, neuroscience-inspired meth-
                                                 velopmental psychology that explains how chil-
                                                                                                           ods such as activation visualization (Li et al., 2015), abla-
                                                 dren learn word labels for objects, and applied
                                                                                                           tion analysis (Zeiler & Fergus, 2014) and activation maxi-
                                                 that analysis to DNNs. Using datasets of stim-
                                                                                                           mization (Yosinski et al., 2015) have also been applied.
                                                 uli inspired by the original cognitive psychol-
                                                 ogy experiments, we find that state-of-the-art            Altogether, this line of research developed a set of promis-
                                                 one shot learning models trained on ImageNet              ing tools for understanding DNNs, each paper producing
                                                 exhibit a similar bias to that observed in hu-            a glimmer of insight. Here, we propose another tool for
                                                 mans: they prefer to categorize objects accord-           the kit, leveraging methods inspired not by neuroscience,
                                                 ing to shape rather than color. The magnitude             but instead by psychology. Cognitive psychologists have
                                                 of this shape bias varies greatly among archi-            long wrestled with the problem of understanding another
                                                 tecturally identical, but differently seeded mod-         opaque intelligent system: the human mind. We contend
                                                 els, and even fluctuates within seeds through-            that the search for a better understanding of DNNs may
                                                 out training, despite nearly equivalent classifi-         profit from the rich heritage of problem descriptions, the-
                                                 cation performance. These results demonstrate             ories, and experimental tools developed in cognitive psy-
                                                 the capability of tools from cognitive psychology         chology. To test this belief, we performed a proof-of-
                                                 for exposing hidden computational properties of           concept study on state-of-the-art DNNs that solve a par-
                                                 DNNs, while concurrently providing us with a              ticularly challenging task: one-shot word learning. Specif-
                                                 computational model for human word learning.              ically, we investigate Matching Networks (MNs) (Vinyals
                                                                                                           et al., 2016), which have state-of-the-art one-shot learning
                                                                                                           performance on ImageNet and we investigate an Inception
                                                                                                           Baseline model (Szegedy et al., 2015a).
                                             *
                                               Equal contribution 1 DeepMind, London, UK. Correspon-       Following the approach used in cognitive psychology, we
                                           dence to: Samuel Ritter <ritters@google.com>, David G.T. Bar-   began by hypothesizing an inductive bias our model may
                                           rett <barrett@google.com>.
                                                                                                           use to solve a word learning task. Research in develop-
                                           Proceedings of the 34 th International Conference on Machine    mental psychology shows that when learning new words,
                                           Learning, Sydney, Australia, PMLR 70, 2017. Copyright 2017      humans tend to assign the same name to similarly shaped
                                           by the author(s).

## Page 2

Cognitive Psychology for Deep Neural Networks: A Shape Bias Case Study

items rather than to items with similar color, texture, or      as benign or malignant (Kourou et al., 2015), or medical
size. To test the hypothesis that our DNNs discover this        history and vital measurements to be classified according
same “shape bias”, we probed our models using datasets          to likely pneumonia outcomes (Caruana et al., 2015).
and an experimental setup based on the original shape bias
                                                                A statistical learner such as a DNN will minimize L by
studies (Landau et al., 1988).
                                                                discovering properties of the input x that are predictive of
Our results are as follows: 1) Inception networks trained on    the labels y. These discovered predictive properties are, in
ImageNet do indeed display a strong shape bias. 2) There        effect, the properties of x for which the trained model has
is high variance in the bias between Inception networks         an inductive bias. Examples of such properties include the
initialized with different random seeds, demonstrating that     shape of ImageNet objects, the number of nodes of a tumor,
otherwise identical networks converge to qualitatively dif-     or a particular constellation of blood test values that often
ferent solutions. 3) MNs also have a strong shape bias, and     precedes an exacerbation of pneumonia symptoms.
this bias closely mimics the bias of the Inception model
                                                                Critically, in real-world datasets such as these, the discov-
that provides input to the MN. 4) By emulating the shape
                                                                ered properties are unlikely to correspond to a single fea-
bias observed in children, these models provide a candidate
                                                                ture of the input x; instead they correspond to complex
computational account for human one-shot word learning.
                                                                conjunctions of those features. We could describe one of
Altogether, these results show that the technique of testing
                                                                these properties using a function h(x), which, for example,
hypothesized biases using probe datasets can yield both ex-
                                                                returns the shape of the focal object given an ImageNet im-
pected and surprising insights about solutions discovered
                                                                age, or the number of nodes given a scan of tumor. Indeed,
by trained DNNs.
                                                                one way to articulate the difficulty in understanding DNNs
                                                                is to say that we often can’t intuitively describe these con-
1.1. Related Work: Cognitive Modeling with Neural               junctions of features h(x); although we often have numeri-
     Networks                                                   cal representations in intermediate DNN layers, they’re of-
The use of behavioral probes to understand neural network       ten too arcane for us to interpret.
function has been extensively applied within psychology         We advocate for addressing this problem using the follow-
itself, where neural networks have been employed effec-         ing hypothesis-driven approach: First, propose a property
tively as models of human cognitive function (Rumelhart         hp (x) that the model may be using. Critically, it’s not nec-
et al., 1988; Plaut et al., 1996; Rogers & McClelland, 2004;    essary that hp (x) be a function that can be evaluated using
Mareschal et al., 2000). In contrast, in the present work       an automated method. Instead, the intention is that hp (x)
we are advocating for the application of behavioral probes      is a function that humans (e.g. ML researchers and practi-
along with associated theories and hypotheses from cogni-       tioners) can intuitively evaluate. hp (x) should be a prop-
tive psychology to address the interpretability problem in      erty that is believed to be relevant to the problem, such as
modern deep networks.                                           object shape or number of tumor nodes.
In spite of the widespread adoption of deep learning meth-      After proposing a property, the next step is to generate pre-
ods in recent years, to our knowledge, work applying be-        dictions about how the model should behave when given
havioral probes to DNNs in machine learning for this pur-       various inputs, if in fact it uses a bias with respect to the
pose has been quite limited; we only are aware of Zo-           property hp (x). Then, construct and carry out an experi-
ran et al. (2015) and Goodfellow et al. (2009), who used        ment wherein those predictions are tested. In order to ex-
psychophysics-like experiments to better understand image       ecute such an experiment, it typically will be necessary to
processing models.                                              craft a set of probe examples x that cover a relevant por-
                                                                tion of the range of hp (x), for example a variety of object
2. Inductive Biases, Statistical Learners and                   shapes. The results of this experiment will either support
   Probe Datasets                                               or fail to support the hypothesis that the model uses hp (x)
                                                                to solve the task. This process can be especially valuable in
Before we delve into the specifics of the shape bias and        situations where there is little or no training data available
one-shot word learning, we will describe our approach in        in important regions of the input space, and a practitioner
the general context of inductive biases, probe datasets, and    needs to know how the trained model will behave in that
statistical learning. Suppose we have some data {yi , xi }N
                                                          i=1   region.
where yi = f (xi ). Our goal is to build a model of the
data g(.) to optimize some loss functionPL measuring the        Psychologists have developed a repertoire of such hypothe-
disparity between y and g(x), e.g., L = i ||yi − g(xi )||2 .    ses and experiments in their effort to understand the hu-
Perhaps this data x is images of ImageNet objects to be         man mind. Here we explore the application of one of these
classified, images and histology of tumors to be classified     theory-experiment pairs to state of the art one-shot learning

## Page 3

Cognitive Psychology for Deep Neural Networks: A Shape Bias Case Study

models. We will begin by describing the historical back-          Bayesian inference (Xu & Tenenbaum, 2007). We leave
drop for the human one-shot word learning experiments             the application of these theories to deep learning models
that we will then apply to our DNNs.                              to future work, and focus on determining what insight can
                                                                  be gained by applying a hypothesis elimination theory and
3. The problem of word learning; the solution                     methodology.
   of inductive biases                                            We begin the present work with the knowledge that part
                                                                  of the hypothesis elimination theory is correct: the models
Discussions of one-shot word learning in the psychologi-          surely use some kind of inductive biases since they are sta-
cal literature inevitably begin with the philosopher W.V.O.       tistical learning machines that successfully model the map-
Quine, who broke this problem down and described one              ping between images and object labels. However, several
of its most computationally challenging components: there         questions remain open. What predictive properties did our
are an enormous number of tenable hypotheses that a               DNNs find? Do all of them find the same properties? Are
learner can use to explain a single observed example. To          any of those properties interpretable to humans? Are they
make this point, Quine penned his now-famous parable of           the same properties that children use? How do these biases
the field linguist who has gone to visit a culture whose lan-     change over the course of training?
guage is entirely different from our own (Quine, 1960).
The linguist is trying to learn some words from a helpful         To address these questions, we carry out experiments anal-
native, when a rabbit runs past. The native declares “gava-       ogous to those of Landau et al. (1988). This enables us to
gai”, and the linguist is left to infer the meaning of this new   test whether the shape bias – a human interpretable feature
word. Quine points out that the linguist is faced with an         used by children when learning language – is visible in the
abundance of possible inferences, including that “gavagai”        behavior of MNs and Inception networks. Furthermore we
refers to rabbits, animals, white things, that specific rabbit,   are able to test whether these two models, as well as differ-
or “undetached parts of rabbits”. Quine argues that indeed        ent instances of each of them, display the same bias. In the
there is an infinity of possible inferences to be made, and       next section we will describe in detail the one-shot word
uses this conclusion to bolster the assertion that meaning        learning problem, and the MNs and Inception networks we
itself cannot be defined in terms of internal mental events1 .    use to solve it.

Contrary to Quine’s intentions, when this example was in-
troduced to the developmental psychology community by             4. One-shot word learning models and
Macnamara (1972), it spurred them not to give up on the              training
idea of internal meaning, but instead to posit and test for
                                                                  4.1. One-shot word learning task
cognitive biases that enable children to eliminate broad
swaths of the hypothesis space (Bloom, 2000). A variety of        The one-shot word learning task is to label a novel data ex-
hypothesis-eliminating biases were then proposed includ-          ample x̂ (e.g. a novel probe image) with a novel class label
ing the whole object bias, by which children assume that          ŷ (e.g. a new word) after only a single example. More
a word refers to an entire object and not its components          specifically, given a support set S = {(xi , yi ) : i ∈ [1, k]},
(Markman, 1990); the taxonomic bias, by which children            of images xi and their associated labels yi , and an unla-
assume a word refers to the basic level category an object        belled probe image x̂, the one-shot learning task is to iden-
belongs to (Markman & Hutchinson, 1984); the mutual ex-           tify the true label of the probe image ŷ from the support set
clusivity bias, by which children assume that a word only         labels {yi : i ∈ [1, k]}:
refers to one object category (Markman & Wachtel, 1988);
the shape bias, with which we are concerned here (Landau                            ŷ = arg max P (y|x̂, S).                 (1)
                                                                                               y
et al., 1988); and a variety of others (Bloom, 2000). These
biases were tested empirically in experiments wherein chil-       We assume that the image labels yi are represented using a
dren or adults were given an object (or picture of an ob-         one-hot encoding and that P (y|x̂, S) is parameterised by a
ject) along with a novel name, then were asked whether the        DNN, allowing us to leverage the ability of deep networks
name should apply to various other objects.                       to learn powerful representations.

Taken as a whole, this work yielded a computational level         4.2. Inception: baseline one-shot learning model
(Marr, 1982) account of word learning whereby people
make use of biases to eliminate unlikely hypotheses when          In our simplest baseline one-shot architecture, a probe im-
inferring the meaning of new words. Other contrasting             age x̂ is given the label of the nearest neighbour from the
and complementary approaches to explaining word learn-               1
                                                                       Unlike Quine, we use a pragmatic definition of meaning - a
ing exist in the psychological literature, including associa-     human or model understands the meaning of a word if they assign
tion learning (Regier, 1996; Colunga & Smith, 2005) and           that word to new instances of objects in the correct category.

## Page 4

Cognitive Psychology for Deep Neural Networks: A Shape Bias Case Study

support set:                                                      curacy of the probe image x̂ given the support set. Pa-
                                                                  rameters are updated using stochastic gradient descent with
                  ŷ = y                                          a learning rate of 0.1; (3) After each update, the labels
           (x, y) = arg      min         d(h(xi ), h(x̂))   (2)   {yi : i ∈ [1, k]} in the training set are randomly re-assigned
                           (xi ,yi )∈S
                                                                  to new image classes (the label indices are randomly per-
where d is a distance function. The function h is parame-         muted, but the image labels are not changed). This is a
terised by Inception – one of the best performing ImageNet        critical step. It prevents MNs from learning a consistent
classification models (Szegedy et al., 2015a). Specifically,      mapping between a category and a label. Usually, in clas-
h returns features from the last layer (the softmax input) of     sification, this is what we want, but in one-shot learning we
a pre-trained Inception classifier, where the Inception clas-     want to train our model for classification after viewing a
sifier is trained using rms-prop, as described in Szegedy         single in-class example from the support set. Formally, our
et al. (2015b), section 8. With these features as input and       objective function is:
cosine distance as the distance function, the classifier in                                                            
equation 2 achieves 87.6% accuracy on one-shot classifica-                                           X
                                                                    L = EC∼T ES∼C,B∼C                    log P (y|x, S) (4)
tion on the ImageNet dataset (Vinyals et al., 2016). Hence-
                                                                                                (x,y)∈B
forth, we call the Inception classifier together with the
nearest-neighbor component the Inception Baseline (IB)            where T is the set of all possible labelings of our classes, S
model.                                                            is a support set sampled with a class labelling C ∼ T and
                                                                  B is a batch of probe images and labels, also with the same
4.3. Matching Nets model architecture and training                randomly chosen class labelling as the support set.
We also investigate a state-of-the-art one-shot learning          Next we will describe the probe datasets we used to test for
architecture called Matching Nets (MN) (Vinyals et al.,           the shape bias in the IB and MNs after ImageNet training.
2016). MNs are a fully differentiable neural network archi-
tecture with state-of-the-art one shot learning performance
on ImageNet (93.2% one-shot labelling accuracy).                  5. Data for bias discovery
MNs are trained to assign label ŷ to probe image x̂ accord-      5.1. Cognitive Psychology Probe Data
ing to equation 1 using an attention mechanism a acting on        The Cognitive Psychology Probe Data (CogPsyc data) that
image embeddings stored in the support set S:                     we use consists of 150 images of objects (Figure 1). The
                                                                  images are arranged in triples consisting of a probe im-
                             ed(f (x̂,S),g(xi ,S))
               a(x̂, xi ) = P d(f (x̂,S),g(x ,S)) ,         (3)   age, a shape-match image (that matches the probe in colour
                             je
                                               j
                                                                  but not shape), and a color-match image (that matches the
                                                                  probe in shape but not colour). In the dataset there are 10
where d is a cosine distance and where f and g provide            triples, each shown on 5 different backgrounds, giving a
context-dependent embeddings of x̂ and xi (with context           total of 50 triples.2
S). The embedding g(xi , S) is a bi-directional LSTM
(Hochreiter & Schmidhuber, 1997) with the support set S           The images were generously provided by cognitive psy-
provided as an input sequence. The embedding f (x̂, S) is         chologist Linda Smith. The images are photographs of
an LSTM with a read-attention mechanism operating over            stimuli used previously in shape bias experiments con-
the entire embedded support set. The input to the LSTM            ducted in the Cognitive Development Lab at Indiana Uni-
is given by the penultimate layer features of a pre-trained       versity. The potentially confounding variables of back-
deep convolutional network, specifically Inception, as in         ground content and object size are controlled in this dataset.
our baseline IB model described above (Szegedy et al.,
2015a).                                                           5.2. Probe Data from the wild
The training procedure for the one-shot learning task is crit-    We have also assembled a real-world dataset consisting of
ical if we want MNs to classify a probe image x̂ after view-      90 images of objects (30 triples) collected using Google
ing only a single example of this new image class in its          Image Search. Again, the images are arranged in triples
support set (Hochreiter et al., 2001; Santoro et al., 2016).      consisting of a probe, a shape-match and a colour-match.
                                                                  For the probe image, we chose images of real objects that
To train MNs we proceed as follows: (1) At each step of
                                                                  are unlikely to appear in standard image datasets such as
training, the model is given a small support set of images
                                                                  ImageNet. In this way, our data contains the irregularity
and associated labels. In addition to the support set, the
model is fed an unlabelled probe image x̂; (2) The model            2
                                                                      The CogPsyc dataset is available at http://www.
parameters are then updated to improve classification ac-         indiana.edu/˜cogdev/SB_testsets.html

## Page 5

Cognitive Psychology for Deep Neural Networks: A Shape Bias Case Study

   colour match         shape match                 probe             provide features for our nearest-neighbour one-shot clas-
                                                                      sifier, and probed the model using the CogPsyc dataset.
                                                                      Specifically, for a given probe image x̂, we loaded the
                                                                      shape-match image xs and corresponding label ys , along
                                                                      with the colour-match image xc and corresponding label
                                                                      yc into memory, as the support set S = {(xs , ys ), (xc , yc )}.
                                                                      We then calculated ŷ using Equation 2. Our model assigned
                                                                      either yc or ys to the probe image. To estimate the shape
                                                                      bias Bs , we calculated the proportion of shape labels as-
                                                                      signed to the probe:

                                                                                          Bs = E(δ(ŷ − ys )),                    (5)

                                                                      where E is an expectation across probe images and δ is the
                                                                      Dirac delta function.
                                                                      We ran all IB experiments using both Euclidean and cosine
                                                                      distance as the distance function. We found that the results
                                                                      for the two distance functions were qualitatively similar, so
Figure 1. Example images from the Cognitive Psychology                we only report results for Euclidean distance.
Dataset (see section 5). The data consists of image triples (rows),
each containing a colour match image (left column), a shape           We found the shape bias of IB to be Bs = 0.68. Simi-
match image (middle column) and a probe image (right column).         larly, the shape bias of IB using our real-world dataset was
We use these triples to calculate the shape bias by reporting the     Bs = 0.97. Together, these results strongly suggest that IB
proportion of times that a model assigns the shape match image        trained on ImageNet has a stronger bias towards shape than
class to the probe image. This dataset was supplied by cognitive      colour.
psychologist Linda Smith, and was designed to control for object
size and background.                                                  Note that, as expected, the shape bias of this model is qual-
                                                                      itatively similar across datasets while being quantitatively
of the real world while also probing our models’ properties           different - largely because the datasets themselves are quite
outside of the image space covered in our training data. For          different. Indeed, the datasets were chosen to be quite
the shape-match image, we chose an object with a similar              different so that we could explore a broad space of pos-
shape (but with a very different colour), and for the colour-         sibilities. In particular, our CogPsyc dataset backgrounds
match image, we chose an object with a similar colour (but            have much larger variability than our real-world dataset
with a very different shape). For example, one triple con-            backgrounds, and our real-world dataset objects have much
sists of a silver tuning fork as the probe, a silver guitar capo      greater variability than the CogPsyc dataset objects.
as the colour match, and a black tuning fork as the shape
match. Each photo in the dataset contains a single object             6.2. Shape bias in the Matching Nets Model
on a white background.                                                Next, we probed the MNs using a similar procedure. We
We collected this data to strengthen our confidence in the            used the IB trained in the previous section to provide the
results obtained for the CogPsych dataset and to demon-               input features for the MN as described in section 4.3.
strate the ease with which such probe datasets can be con-            Then, following the training procedure outlined in section
structed. One of the authors crafted this dataset solely us-          4.3 we trained MNs for one-shot word learning on Ima-
ing Google Image Search in the span of roughly two days’              geNet, achieving state-of-the-art performance, as reported
work. Our results with this dataset, especially the fact that         in (Vinyals et al., 2016). Then, repeating the analysis
the bias pattern over time matches the results from the well          above, we found that MNs have a shape of bias Bs = 0.7
established CogPsych dataset, support the contention that             using our CogPsyc dataset and a bias of Bs = 1 using the
DNN practitioners can collect effective probe datasets with           real-world dataset. It is interesting to note that these bias
minimal time expenditure using readily available tools.               values are very similar to the IB bias values.

6. Results                                                            6.3. Shape bias statistics: within models and across
                                                                           models
6.1. Shape bias in the Inception Baseline Model
                                                                      The observation of a shape bias immediately raises some
First, we measured the shape bias in IB: we used a pre-               important questions. In particular: (1) Does this bias de-
trained Inception classifier (with 94% top-5 accuracy) to             pend on the initial values of the parameters in our model?

## Page 6

Cognitive Psychology for Deep Neural Networks: A Shape Bias Case Study

                      ~Converged Performance   Training Epochs > 50000                                                          Training Epochs:
         ~90% Top-5                                                                                      Training Epochs:       175000-200000
                                                                                                          25000-50000


                                                                                           Training Epochs:
                                                                                               0-25000




                                                       (z-score)
                 (a)                                      (b)                                                   (c)


Figure 2. Shape bias across models with different initialization seeds, and within models during training calculated using the CogPsyc
dataset. (a) The shape bias Bs of 15 Inception models is calculated throughout training (yellow lines). A strong shape bias emerges
across all models. A bias value Bs > 0.5 indicates a shape bias and Bs < 0.5 indicates a colour bias. Two examples are highlighted here
(blue and red lines) for clarity. (b) The shape bias fluctuates strongly within models during training by up to three standard deviations.
(c) The distribution of bias values, calculated at the start (blue), middle (red) and end (yellow) of training. Bias variability is high at the
start and end of training. Here, these distributions are calculated using kernel density estimates from all shape bias measurements from
all models within the indicated window.




Figure 3. Classification accuracy of all 15 Inception models eval-
uated on a test set during training on ImageNet (same models as in
Figure 2) . All 15 Inception network seeds achieve near identical         Figure 4. Scatter plot showing Matching Network (MN) bias as
test accuracy (overlapping yellow lines).                                 a function of Inception bias. Each MN receives input through
                                                                          an Inception model. Each point in this scatter plot is the bias
                                                                          of a MN and the bias of the Inception model providing input to
                                                                          that particular MN. In total, the bias values of 45 MN models are
(2) Does the size of the shape bias depend on model perfor-               plotted (some dots are overlapping).
mance? (3) When does shape bias emerge during training
- before model convergence or afterwards? (4) How does
shape bias compare between models, and within models?
                                                                          lation between bias and classification accuracy was ρ =
To answer these questions, we extended the shape bias
                                                                          0.15, with tn=15 = 0.55, pone tail = 0.29, and for the
analysis described above to calculate the shape bias in a
                                                                          real-world dataset, the correlation was ρ = −0.06 with
population of IB models and in a population of MN models
                                                                          tn=15 = −0.22, pone tail = 0.42. Therefore, fluctuations
with different random initialization (Figs. 2 and 5).
                                                                          in the bias cannot be accounted for by fluctuations in clas-
(1) We first calculated the dependence of shape bias on the               sification accuracy. This is not surprising, because the clas-
initialization of IB (Fig. 2). Surprisingly, we observed a                sification accuracy of all models was similar at the end of
strong variability, depending on the initialization. For the              training, while the shape bias was variable. This demon-
CogPsyc dataset, the average shape bias was B s = 0.628                   strates that models can have variable behaviour along im-
with standard deviation σBs = 0.049 at the end of training                portant dimensions (e.g., bias) while having the same per-
and for the real-world dataset the average shape bias was                 formance measured by another (e.g., accuracy).
B s = 0.958 with σBs = 0.037.
                                                                          (3) Next we explored the emergence of the shape bias dur-
(2) Next, we calculated the dependence of shape bias on                   ing training (Fig. 2a,c; Fig. 5a,c). At the start of train-
model performance. For the CogPsych dataset, the corre-                   ing, the average shape bias of these models was B s =

## Page 7

Cognitive Psychology for Deep Neural Networks: A Shape Bias Case Study

                                                                                                                           Training Epochs:
                                                                                                                            25000-50000

                                                                                                                   Training Epochs:
                                                                                                                   175000-200000


                                                                                                        Training Epochs:
                                                                                                            0-25000




                (a)                                     (b)                                               (c)


Figure 5. Shape bias across models with different initialization seeds, and within models during training calculated using the real-world
dataset. (a) The shape bias Bs of 15 Inception models is calculated throughout training (yellow lines). A strong shape bias emerges
across all models. Two examples are highlighted here (blue and red lines) for clarity. (b) The shape bias fluctuates strongly within
models during training. (c) The distribution of bias values, calculated at the start (blue), middle (red) and end (yellow) of training. Bias
variability is high at the start and end of training.


0.448 with standard deviation σBs = 0.0835 on the Cog-                  In applications where a shape bias is desirable (as is more
Psyc dataset and B s = 0.593 with σBs = 0.073 on the                    often the case than not), this result provides reassurance
real-world dataset. We observe that a shape bias began                  that the models are behaving sensibly in the presence of
to emerge very early during training, long before conver-               ambiguity.
gence.
                                                                        The second surprising finding was the large variability in
(4) Finally, we compare shape bias within models during                 shape bias, both within models during training and across
training, and between models at the end of training. Dur-               models, depending on the randomly chosen initialisation
ing training, the shape bias within IB fluctuates signifi-              of our model. This variability can arise because our mod-
cantly (Fig. 2 b; Fig. 5b). In contrast, the shape bias does            els are not being explicitly optimised for shape biased cate-
not fluctuate during training of the MN. Instead, the MN                gorisation. This is an important result because it shows that
model inherits its shape bias characteristics at the start of           not all models are created equally - some models will have
training from the IB that provides it with input embeddings             a stronger preference for shape than others, even though
(Fig. 4) and this shape-bias remains constant throughout                they are architecturally identical and have almost identical
training. Moreover, there is no evidence that the MN and                classification accuracy.
corresponding IB bias values are different from each other
                                                                        Our third finding – that MNs retain the shape bias statis-
(paired t-test, p = 0.167). Note that we do not fine-tune the
                                                                        tics of the downstream Inception network – demonstrates
Inception model providing input while training the MN. We
                                                                        the possibility for biases to propagate across model com-
do this so that we can observe the shape-bias properties of
                                                                        ponents. In this case, the shape bias propagates from the
the MN independent of the IB model properties.
                                                                        Inception model through to the MN memory modules. This
                                                                        result is yet another cautionary observation; when combin-
7. Discussion                                                           ing multiple modules together, we must be aware of con-
                                                                        tamination by unknown properties across modules. Indeed,
7.1. A shape bias case study
                                                                        a bias that is benign in one module might only have a detri-
Our psychology-inspired approach to understanding DNNs                  mental effect when combined later with other modules.
produced a number of insights. Firstly, we found that both
                                                                        A natural question immediately arises from these results -
IB and MNs trained on ImageNet display a strong shape
                                                                        how can we remove an unwanted bias or induce a desir-
bias. This is an important result for practitioners who rou-
                                                                        able bias? The biases under consideration are properties of
tinely use these models - especially for applications where
                                                                        an architecture and dataset synthesized together by an op-
it is known a priori that colour is more important than
                                                                        timization procedure. As such, the observation of a shape-
shape. As an illustrative example, if a practitioner planned
                                                                        bias is partly a result of the statistics of natural image-
to build a one-shot fruit classification system, they should
                                                                        labellings as captured in the ImageNet dataset, and partly a
proceed with caution if they plan to use pre-trained Ima-
                                                                        result of the architecture attempting to extract these statis-
geNet models like Inception and MNs because fruit are of-
                                                                        tics. Therefore, on discovering an unwanted bias, a practi-
ten defined according to colour features rather than shape.
                                                                        tioner can either attempt to change the model architecture

## Page 8

Cognitive Psychology for Deep Neural Networks: A Shape Bias Case Study

to explicitly prevent the bias from emerging, or, they can at-   human word learning may be rapidly tested.
tempt to manipulate the training data. If neither of these are
possible - for example, if the appropriate data manipulation     7.3. Cognitive Psychology for Deep Neural Networks
is too expensive, or, if the bias cannot be easily suppressed
in the architecture, it may be possible to do zero-th order      Through the one-shot learning case study, we demonstrated
optimization of the models. For example, one may perform         the utility of leveraging techniques from cognitive psy-
post-hoc model selection either using early stopping or by       chology for understanding the computational properties of
selecting a suitable model from the set of initial seeds.        DNNs. There is a wide ranging literature in cognitive psy-
                                                                 chology describing techniques for probing a spectrum of
An important caveat to note is that behavioral tools often       behaviours in humans. Our work here leads the way to the
do not provide insight into the neural mechanisms. In our        study of artificial cognitive psychology - the application of
case, the DNN mechanism whereby model parameters and             these techniques to better understand DNNs.
input images interact to give rise to a shape bias have not
been elucidated, nor did we expect this to happen. Indeed,       For example, it would be useful to apply work from the
just as cognitive psychology often does for neuroscience,        massive literature on episodic memory (Tulving, 1985) to
our new computational level insights can provide a starting      the recent flurry of episodic memory architectures (Blun-
point for research at the mechanistic level. For example,        dell et al., 2016; Graves et al., 2016), and to apply tech-
in future work it would be interesting to use gradient-based     niques from the semantic cognition literature (Lamberts &
visualization or neuron ablation techniques to augment the       Shanks, 2013) to recent models of concept formation (Hig-
current results by identifying the mechanisms underlying         gins et al., 2016; Gregor et al., 2016; Raposo et al., 2017).
the shape bias. The convergence of evidence from such            More generally, the rich psychological literature will be-
introspective methods with the current behavioral method         come increasingly useful for understanding deep reinforce-
would create a richer account of these models’ solutions to      ment learning agents as they learn to solve increasingly
the one-shot word learning problem.                              complex tasks.

7.2. Modelling human word learning                               8. Conclusion
There have been previous attempts to model human word            In this work, we have demonstrated how techniques from
learning in the cognitive science literature (Colunga &          cognitive psychology can be leveraged to help us better un-
Smith, 2005; Xu & Tenenbaum, 2007; Schilling et al.,             derstand DNNs. As a case study, we measured the shape
2012; Mayor & Plunkett, 2010). However, none of these            bias in two powerful yet poorly understood DNNs - Incep-
models are capable of one-shot word learning on the scale        tion and MNs. Our analysis revealed previously unknown
of real-world images. Because MNs both solve the task            properties of these models. More generally, our work leads
at scale and emulate hallmark experimental findings, we          the way for future exploration of DNNs using the rich body
propose MNs as a computational-level account of human            of techniques developed in cognitive psychology.
one-shot word learning. Another feature of our results sup-
ports this contention: in our model the shape bias increases     Acknowledgements
dramatically early in training (Fig. 2a); similarly, humans
show the shape bias much more strongly as adults than as         We would like to thank Linda Smith and Charlotte Woz-
children, and older children show the bias more strongly         niak for providing the Cognitive Psychology probe dataset;
than younger children (Landau et al., 1988).                     Charles Blundell for reviewing our paper prior to submis-
                                                                 sion; Oriol Vinyals, Daan Wierstra, Peter Dayan, Daniel
As a good cognitive model should, our DNNs make testable
                                                                 Zoran, Ian Osband and Karen Simonyan for helpful discus-
predictions about word-learning in humans. Specifically,
                                                                 sions; James Besley for legal assistance; and the DeepMind
the current results predict that the shape bias should vary
                                                                 team for support.
across subjects as well as within a subject over the course
of development. They also predict that for humans with
adult-level one-shot word learning abilities, there should
be no correlation between shape bias magnitude and one-
shot-word learning capability.
Another promising direction for future cognitive research
would be to probe MNs for additional biases in order to
predict novel computational properties in humans. Probing
a model in this way is much faster than running human be-
havioural experiments, so a wider range of hypotheses for

## Page 9

Cognitive Psychology for Deep Neural Networks: A Shape Bias Case Study

References                                                     Karpathy, Andrej, Johnson, Justin, and Fei-Fei, Li. Vi-
                                                                 sualizing and understanding recurrent networks. arXiv
Bloom, Paul. How children learn the meanings of words.
                                                                 preprint arXiv:1506.02078, 2015.
  MIT press Cambridge, MA, 2000.
                                                               Kourou, Konstantina, Exarchos, Themis P, Exarchos, Kon-
Blundell, Charles, Uria, Benigno, Pritzel, Alexander, Li,        stantinos P, Karamouzis, Michalis V, and Fotiadis, Dim-
  Yazhe, Ruderman, Avraham, Leibo, Joel Z, Rae, Jack,            itrios I. Machine learning applications in cancer prog-
  Wierstra, Daan, and Hassabis, Demis. Model-free                nosis and prediction. Computational and structural
  episodic control. arXiv preprint arXiv:1606.04460,             biotechnology journal, 13:8–17, 2015.
  2016.
                                                               Lamberts, Koen and Shanks, David. Knowledge Concepts
Bornstein, Aaron. Is artificial intelligence permanently in-     and Categories. Psychology Press, 2013.
  scrutable? Despite new biology-like tools, some insist
  interpretation is impossible. Nautilus, 2016.                Landau, Barbara, Smith, Linda B, and Jones, Susan S. The
                                                                 importance of shape in early lexical learning. Cognitive
Caruana, Rich, Lou, Yin, Gehrke, Johannes, Koch, Paul,           development, 3(3):299–321, 1988.
  Sturm, Marc, and Elhadad, Noemie. Intelligible models
                                                               LeCun, Yann, Bengio, Yoshua, and Hinton, Geoffrey. Deep
  for healthcare: Predicting pneumonia risk and hospital
                                                                 learning. Nature, 521(7553):436–444, 2015.
  30-day readmission. In Proceedings of the 21th ACM
  SIGKDD International Conference on Knowledge Dis-            Li, Jiwei, Chen, Xinlei, Hovy, Eduard, and Jurafsky, Dan.
  covery and Data Mining, pp. 1721–1730. ACM, 2015.              Visualizing and understanding neural models in nlp.
                                                                 arXiv preprint arXiv:1506.01066, 2015.
Colunga, Eliana and Smith, Linda B. From the lexicon to
  expectations about kinds: a role for associative learning.   Lipton, Zachary C. The mythos of model interpretability.
  Psychological review, 112(2):347, 2005.                        arXiv preprint arXiv:1606.03490, 2016.

Goodfellow, Ian, Lee, Honglak, Le, Quoc V, Saxe, Andrew,       Macnamara, John. Cognitive basis of language learning in
  and Ng, Andrew Y. Measuring invariances in deep net-          infants. Psychological review, 79(1):1, 1972.
  works. In Advances in neural information processing          Mareschal, Denis, French, Robert M, and Quinn, Paul C. A
  systems, pp. 646–654, 2009.                                   connectionist account of asymmetric category learning
                                                                in early infancy. Developmental psychology, 2000.
Graves, Alex, Wayne, Greg, Reynolds, Malcolm, Harley,
  Tim, Danihelka, Ivo, Grabska-Barwińska, Agnieszka,          Markman, Ellen M. Constraints children place on word
  Colmenarejo, Sergio Gómez, Grefenstette, Edward, Ra-         meanings. Cognitive Science, 14(1):57–77, 1990.
  malho, Tiago, Agapiou, John, et al. Hybrid computing
  using a neural network with dynamic external memory.         Markman, Ellen M and Hutchinson, Jean E. Children’s
  Nature, 538(7626):471–476, 2016.                              sensitivity to constraints on word meaning: Taxonomic
                                                                versus thematic relations. Cognitive psychology, 16(1):
Gregor, Karol, Besse, Frederic, Rezende, Danilo Jimenez,        1–27, 1984.
  Danihelka, Ivo, and Wierstra, Daan. Towards concep-
                                                               Markman, Ellen M and Wachtel, Gwyn F. Children’s use of
  tual compression. In Advances In Neural Information
                                                                mutual exclusivity to constrain the meanings of words.
  Processing Systems, pp. 3549–3557, 2016.
                                                                Cognitive psychology, 20(2):121–157, 1988.
Higgins, Irina, Matthey, Loic, Glorot, Xavier, Pal, Arka,      Marr, David. Vision: A computational investigation into
  Uria, Benigno, Blundell, Charles, Mohamed, Shakir,            the human representation and processing of visual infor-
  and Lerchner, Alexander. Early visual concept learn-          mation, henry holt and co. Inc., New York, NY, 2:4–2,
  ing with unsupervised deep learning. arXiv preprint           1982.
  arXiv:1606.05579, 2016.
                                                               Mayor, Julien and Plunkett, Kim. A neurocomputational
Hochreiter, Sepp and Schmidhuber, Jürgen. Long short-          account of taxonomic responding and fast mapping in
  term memory. Neural computation, 9(8):1735–1780,              early word learning. Psychological review, 117(1):1,
  1997.                                                         2010.
Hochreiter, Sepp, Younger, A Steven, and Conwell, Pe-          Plaut, David C, McClelland, James L, Seidenberg, Mark S,
  ter R. Learning to learn using gradient descent. In Inter-     and Patterson, Karalyn. Understanding normal and im-
  national Conference on Artificial Neural Networks, pp.         paired word reading: computational principles in quasi-
  87–94, 2001.                                                   regular domains. Psychological review, 103(1):56, 1996.

## Page 10

Cognitive Psychology for Deep Neural Networks: A Shape Bias Case Study

Quine, Willard Van Orman. Word and object. MIT press,          Zeiler, Matthew D and Fergus, Rob. Visualizing and un-
  1960.                                                          derstanding convolutional networks. In European Con-
                                                                 ference on Computer Vision, pp. 818–833, 2014.
Raposo, David, Santoro, Adam, Barrett, David G.T., Pas-
  canu, Razvan, Lillicrap, Timothy, and Battaglia, Peter.      Zoran, Daniel, Isola, Phillip, Krishnan, Dilip, and Freeman,
  Discovering objects and their relations from entangled         William T. Learning ordinal relationships for mid-level
  scene representations. arXiv preprint arXiv:1702.05068,        vision. In Proceedings of the IEEE International Con-
  2017.                                                          ference on Computer Vision, pp. 388–396, 2015.

Regier, Terry. The human semantic potential: Spatial lan-
  guage and constrained connectionism. MIT Press, 1996.

Rogers, Timothy T and McClelland, James L. Semantic
  cognition: A parallel distributed processing approach.
  MIT press, 2004.

Rumelhart, David E, McClelland, James L, Group,
  PDP Research, et al. Parallel distributed processing, vol-
  ume 1. IEEE, 1988.

Santoro, Adam, Bartunov, Sergey, Botvinick, Matthew,
  Wierstra, Daan, and Lillicrap, Timothy. Meta-learning
  with memory-augmented neural networks. In Proceed-
  ings of The 33rd International Conference on Machine
  Learning, pp. 1842–1850, 2016.

Schilling, Savannah M, Sims, Clare E, and Colunga,
  Eliana. Taking development seriously: Modeling the in-
  teractions in the emergence of different word learning
  biases. In CogSci, 2012.

Szegedy, Christian, Liu, Wei, Jia, Yangqing, Sermanet,
  Pierre, Reed, Scott, Anguelov, Dragomir, Erhan, Du-
  mitru, Vanhoucke, Vincent, and Rabinovich, Andrew.
  Going deeper with convolutions. In Proceedings of
  the IEEE Conference on Computer Vision and Pattern
  Recognition, pp. 1–9, 2015a.

Szegedy, Christian, Vanhoucke, Vincent, Ioffe, Sergey,
  Shlens, Jonathon, and Wojna, Zbigniew. Rethinking
  the inception architecture for computer vision. arXiv
  preprint arXiv:1512.00567, 2015b.

Tulving, Endel. Elements of episodic memory. 1985.

Vinyals, Oriol, Blundell, Charles, Lillicrap, Timothy,
  Kavukcuoglu, Koray, and Wierstra, Daan. Match-
  ing networks for one shot learning. arXiv preprint
  arXiv:1606.04080, 2016.

Xu, Fei and Tenenbaum, Joshua B. Word learning as
  bayesian inference. Psychological review, 114(2):245,
  2007.

Yosinski, Jason, Clune, Jeff, Nguyen, Anh, Fuchs,
  Thomas, and Lipson, Hod.       Understanding neural
  networks through deep visualization. arXiv preprint
  arXiv:1506.06579, 2015.
