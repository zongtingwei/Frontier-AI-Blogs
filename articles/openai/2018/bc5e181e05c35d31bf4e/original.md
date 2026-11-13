# Domain Randomization and Generative Models for Robotic Grasping

Source: https://arxiv.org/pdf/1710.06425

## Page 1

Domain Randomization and Generative Models for Robotic Grasping
                                                                                    ∗                      ∗                                                      ∗                        ∗
                                           Josh Tobin12 , Lukas Biewald3 , Rocky Duan4 , Marcin Andrychowicz1 , Ankur Handa5 , Vikash Kumar2 ,
                                                                                                                             †                 †
                                             Bob McGrew1 , Alex Ray1 , Jonas Schneider1 , Peter Welinder1 , Wojciech Zaremba1 , Pieter Abbeel24




arXiv:1710.06425v2 [cs.RO] 3 Apr 2018
                                        Fig. 1. An overview of our approach. Since creating large numbers of realistic object models is challenging, we train our deep autoregressive model
                                        architecture on millions of unrealistic procedurally generated objects (indicated in blue above) and billions of unique grasp attempts. At test time, our
                                        model generalizes to realistic objects from the YCB dataset (indicated in green above) [4] with 92% success rate.


                                           Abstract— Deep learning-based robotic grasping has made                    grasp for an object [1], [31], [32], [38], [39], [45]. Assuming
                                        significant progress thanks to algorithmic improvements and                   a contact model and a heuristic for the likelihood of success
                                        increased data availability. However, state-of-the-art models                 of a grasp, analytical methods can provide guarantees about
                                        are often trained on as few as hundreds or thousands of
                                        unique object instances, and as a result generalization can be                grasp quality, but they often fail in the real world due to
                                        a challenge.                                                                  inconsistencies in the simplified object and contact models,
                                           In this work, we explore a novel data generation pipeline for              the need for accurate 3D models of the objects in question,
                                        training a deep neural network to perform grasp planning that                 and sensor inaccuracies [2].
                                        applies the idea of domain randomization to object synthesis. We                 As a result, significant research attention has been given
                                        generate millions of unique, unrealistic procedurally generated
                                        objects, and train a deep neural network to perform grasp                     to data-driven grasp synthesis methods [2], [8], [27]–[29],
                                        planning on these objects.                                                    [35], [43]. These algorithms avoid some of the challenges of
                                           Since the distribution of successful grasps for a given object             analytic methods by sampling potential grasps and ranking
                                        can be highly multimodal, we propose an autoregressive grasp                  them according to a learned function that maps sensor inputs
                                        planning model that maps sensor inputs of a scene to a                        to an estimate of a chosen heuristic.
                                        probability distribution over possible grasps. This model allows
                                        us to sample grasps efficiently at test time (or avoid sampling                  Recently, several works have explored using deep neural
                                        entirely).                                                                    networks to approximate the grasp heuristic function [14],
                                           We evaluate our model architecture and data generation                     [23], [24], [36]. The promise of deep neural networks for
                                        pipeline in simulation and the real world. We find we can                     learning grasp heuristics is that with diverse training data,
                                        achieve a >90% success rate on previously unseen realistic                    deep models can learn features that deal with the edge cases
                                        objects at test time in simulation despite having only been
                                        trained on random objects. We also demonstrate an 80%                         that make real-world grasping challenging.
                                        success rate on real-world grasp attempts despite having only                    A core challenge for deep learning grasp quality heuristics
                                        been trained on random simulated objects.                                     is data availability. Due to the difficulty and expense of
                                                                                                                      collecting real-world data and due to the limited availability
                                                               I. INTRODUCTION                                        of high-quality 3D object meshes, current approaches use
                                          Robotic grasping remains one of the core unsolved prob-                     as few as hundreds or thousands of unique object instances,
                                        lems in manipulation. The earliest robotic grasping methods                   which may limit generalization. In contrast, ImageNet [18],
                                        used analytical knowledge of a scene to compute an optimal                    the standard benchmark for image classification, has about
                                                                                                                      15M unique images from 22K categories.
                                          1 OpenAI        2 UC Berkeley        3 Weights and Biases, Inc
                                          4 Embodied Intelligence        5 NVIDIA                                        In order to increase the availability of training data in
                                          ∗ Work done while at OpenAI  † Equal advising                               simulation, we explore applying the idea of domain ran-
                                          Correspondence to josh@openai.com                                           domization [41], [46] to the creation of 3D object meshes.

## Page 2

Domain randomization is a technique for learning models           been employed in robotics since at least 1997, when Jakobi
that work in a test domain after only training on low-fidelity    proposed the “Radical Envelope of Noise Hypothesis”, the
simulated data by randomizing all non-essential aspects of        idea that evolved controllers can be made more robust by
the simulator. One of the core hypotheses of this work is         completely randomizing all aspects of the simulator that
that by training on a wide enough variety of unrealistic          do not have a basis in reality and slightly randomizing
procedurally generated object meshes, our learned models          all aspects of the simulator that do have a basis in reality
will generalize to realistic objects.                             [13]. Recently domain randomization has shown promise in
    Previous work in deep learning for grasping has focused       transferring deep neural networks for robotics tasks from
on learning a function that estimates the quality of a given      simulation to the real world by randomizing physics [30]
grasp given observations of the scene. Choosing grasps on         and appearance properties [41], [46], [54].
which to perform this estimate has received comparatively            In another work developed concurrently with this one [3],
little attention. Grasps are typically chosen using random        the authors reach a similar conclusion about the utility of
sampling or by solving a small optimization problem online.       procedurally generated objects for the purpose of robotic
The second goal of this paper is to propose a deep learning-      grasping. In contrast to this work, theirs focuses on how
based method for choosing grasps to evaluate. Our hypothe-        to combine simulated data with real grasping data to achieve
sis is that a learned model for grasp sampling will be more       successful transfer to the real world, but does not focus
likely to find high-quality grasps for challenging objects and    on achieving a high overall success rate. Our paper instead
will do so more efficiently.                                      focuses on how to achieve the best possible generalization to
    We use an autoregressive model architecture [20], [33],       novel objects. Ours also has a comparable real-world success
[34] that maps sensor inputs to a probability distribution over   rate despite not using any real-world training data.
grasps that corresponds to the model’s weighted estimate
of the likelihood of success of each grasp. After training,       B. Autoregressive models
highest probability grasp according to the distribution suc-         This paper uses an autoregressive architecture to model a
ceeds on 89% of test objects and the 20 highest probability       distribution over grasps conditioned on observations of an
grasps contain a successful grasp for 96% of test objects. In     object. Autoregressive models leverage the fact that an N -
order to determine which grasp to execute on the robot, we        dimensional
                                                                  QN           probability distribution p(X) can be factored as
collect a second observation in the form of an image from           n=1 p(xn | x1 , · · · , xn−1 ) for any choice of ordering of
the robot’s hand camera and train a second model to choose        1-dimensional variables xi . The task of modeling the distri-
the most promising grasp among those sampled from the             bution then consists of modeling each p(xn | x1 , · · · , xn−1 )
autoregressive model, resulting in a success rate of 92%.         [20]. In contrast to Generative Adversarial Networks [9],
    The contributions of this paper can be summarized as          another popular form for a deep generative model, au-
follows:                                                          toregressive models can directly compute the likelihood of
    • We explore the effect of training a model for grasping
                                                                  samples, which is advantageous for tasks like grasping in
      using unrealistic procedurally generated objects and        which finding the highest likelihood samples is important.
      show that such a model can achieve similar success to       Autoregressive models have been used for density estimation
      one trained on a realistic object distribution. (Another    and generative modeling in image domains [7], [10], [20] and
      paper [3] developed concurrently to this one explored a     have been shown to perform favorably on challenging image
      similar idea and reached similar conclusions.)              datasets like ImageNet [34], [48]. Autoregressive models
    • We propose a novel generative model architecture and
                                                                  have also been successfully applied to other forms of data
      training methodology for learning a sampling distribu-      including in topic modeling [19] and audio generation [33].
      tion for grasps to evaluate.                                C. Robotic grasping
    • We evaluate our object generation, training, and sam-
      pling algorithms in simulated scenes and find that we          Grasp planning methods fall into one of two categories:
      can achieve an 84% success rate on random objects           analytical methods and empirical methods [42].
      and 92% success rate on previously unseen real-world           Analytical methods use a contact model and knowledge
      objects despite training only on non-realistic randomly     of an object’s 3D shape to find grasps that maximize a
      generated objects.                                          chosen metric like the ability of the grasp to resist external
    • We demonstrate that we can deploy these models in
                                                                  wrenches [38] or constrain the object’s motion [39]. Some
      real-world grasping experiments with an 80% success         methods attempt to make these estimates more robust to
      rate despite having been trained entirely in simulation.    gripper and object pose uncertainty and sensor error by
                                                                  instead maximizing the expected value of a metric under
                  II. RELATED WORK                                uncertainty [15], [50].
                                                                     Most approaches use simplified Coulomb friction and rigid
A. Domain Randomization                                           body modeling for computational tractability [31], [38], but
   Domain randomization involves randomizing non-essential        some have explored more realistic object and friction models
aspects of the training distribution in order to better gener-    [1], [37], [40]. Typically, grasps for an object are selected
alize to a difficult-to-model test distribution. This idea has    based on sensor data by registering images to a known

## Page 3

database of 3D models using a traditional computer vision            Other approaches take a multi-step approach, starting with
pipeline [6], [12], [51] or a deep neural network [11], [53].     a coarse representation of the possible grasps for an object
   Empirical methods instead attempt to maximize the value        and then exhaustively searching using a learned heuristic [22]
of a quality metric through sampling [42]. Many approaches        or modeling the score function jointly for all possible coarse
use simulation to evaluate classical grasp quality metrics [8],   grasps [14]. Once a coarse grasp is sampled, it is then fine-
[26], [27], [35]. Others use human labeling or self-supervised    tuned using a separate network [22] or interpolation [14]. By
learning to measure success [28], [29], [43].                     using an autoregressive model architecture, we are able to
   Most techniques estimate the value of the quality metric       directly learn a high- dimensional (204 or 206 -dimensional)
in real-world trials using traditional computer vision and        multimodal probability distribution.
learning techniques [21], [35], [43], [44]. More recently, deep                              III. METHOD
learning has been employed to learn a mapping directly from
sensor observations to grasp quality or motor torques.               Our goal is to learn a mapping that takes one or more
                                                                  observations I = {Ij } of a scene and outputs a grasp g to
                                                                  attempt in the scene. The remainder of the section describes
D. Deep learning for robotic grasping
                                                                  the data generation pipeline, model architecture, and training
   Work in deep learning for grasping can be categorized by       procedure used in our method.
how training data is collected and how the model transforms
                                                                  A. Data collection
noisy observations into grasp candidates.
   Some approaches use hand-annotated real-world grasping
trials to provide training labels [22]. However, hand-labeling
is challenging to scale to large datasets. To alleviate this
problem, some work explores automated large-scale data
collection [23], [36]. Others have explored replacing real
data with synthetic depth data at training time [14], [24],
[25], [49], or combining synthetic RGB images with real
images [3]. In many cases, simulated data appears to be
effective in replacing or supplementing real-world data in
robotic grasping. Unlike our approach, previous work using
synthetic data uses small datasets of up to a few thousand
of realistic object meshes.
   One commonly used method for sampling grasps is to
                                                                  Fig. 3. Examples of objects used in our experiments. Left: procedurally
learn a visuomotor control policy for the robot that allows       generated random objects. Middle: objects from the ShapeNet object dataset.
it to iteratively refine its grasp target as it takes steps in    Right: objects from the YCB object dataset.
the environment. Levine and co-authors learn a prediction
network g(It , vt ) that takes an observation It and motor           We will describe the process of generating training objects,
command vt and outputs a predicted probability of a success-      and then the process of sampling grasps for those objects.
ful grasp if vt is executed [23]. The cross-entropy method           1) Object generation: One of our core hypotheses is
is used to greedily select the vt that maximizes g. Viereck       that training on a diverse array of procedurally generated
and co-authors instead learn a function d(It , vt ) that maps     objects can produce comparable performance to training on
the current observation and an action to an estimate of the       realistic object meshes. Our procedurally generated objects
distance to the nearest successful grasp after performing vt      were formed as follows:
[49]. Directions are sampled and a constant step size is taken       1) Sample a random number np ∈ {1, · · · 15}
in the direction with the minimum value for d. In contrast to        2) Sample np primitive meshes from our object primitive
visuomotor control strategies, planning approaches like ours             dataset
avoid the local optima of greedy execution.                          3) Randomly scale each primitive so that all dimensions
   Another strategy to choose a grasp using a deep learning is           are between 1 and 15cm
to sample grasps and score them using a deep neural network          4) Place the meshes sequentially so that each mesh inter-
of the form f (I, g) → s, where I are the observation(s)                 sects with at least one of the preceding meshes
of the scene, g is a selected grasp, and s is the score for          5) Rescale the final object to approximate the size distri-
the selected grasp [14], [24], [25], [52]. These techniques              bution observed in our real object dataset
differ in terms of how they sample grasps to evaluate at             To build a diverse object primitive dataset, we took the
test time. Most commonly they directly optimize g using the       more than 40,000 object meshes found in the ShapeNet
cross-entropy method [24], [25], [52]. In contrast to these ap-   object dataset [5] and decomposed them into more than
proaches, our approach jointly learns a grasp scoring function    400,000 convex parts using V-HACD1 . Each primitive is one
and a sampling distribution, allowing for efficient sampling      convex part.
and avoiding exploitation by the optimization procedure of
under- or over-fit regions of the grasp score function.             1 https://github.com/kmammou/v-hacd

## Page 4

We compared this object generation procedure against a                        The flattened output of these convolutional layers are stacked
baseline of training using rescaled ShapeNet objects.                            and passed through several dense layers to produce s.
   2) Grasp sampling and evaluation: We sample grasps                               The neural network β(s) models a probability distribution
uniformly at random from a discretized 4- or 6-dimensional                       pβ (g|s) over possible grasps for the object that corresponds
grasp space (4-dimensional when attention is restricted to                       to the normalized probability of success of each grasp.
upright grasps) corresponding to the (x, y, z) coordinates of                    The model β consists of n submodules βi where n is the
the center of the gripper and an orientation of the gripper                      dimensionality of the grasp. For any grasp g, β and {βi }
about that point. We discretize each dimension into 20                           are related by
buckets. The buckets are the relative location of the grasp                                                    n
                                                                                                               Y
point within the bounding box of the object – e.g., an x-                                        β(s)(g) =           βi (g1 , · · · , gi−1 , s),
value of 0 corresponds to a grasp at the far left side of the                                                  i=1
object’s bounding box and a coordinate of 19 corresponds to
                                                                                 where gi are the dimensions of g.
a grasp at the far right.
                                                                                    Each βi is a small neural network taking s and
   Grasps that penetrate the object or for which the gripper
                                                                                 g1 , · · · , gi−1 as input and outputting a softmax over the 20
would not contact the object when closed can be instantly
                                                                                 possible values for gi , the next dimension of g. We found
rejected. The remainder are evaluated in a physics simulator.
                                                                                 that sharing weights between the βi hurts performance at
   For each grasp attempt, we also collect a depth image from
                                                                                 convergence.
the robot’s hand camera during the approach to be used to
                                                                                    The grasp evaluation model f takes as input a single
train the grasp evaluation function.
                                                                                 observation from the hand camera of the robot and outputs
B. Model architecture                                                            a single scalar value corresponding to the likelihood of
                                                                                 success of that grasp. The model f is parameterized by a
                                                                                 convolutional neural network with sigmoid output.

                                                                                 C. Training methodology
                                                                                    Since our method involves capturing depth images from
                                                                                 the hand of the robot corresponding to samples from γ(I) =
                                                                                 β ◦ α(I), the entire evaluation procedure is not differentiable
                                                                                 and we cannot train the model end-to-end using supervised
                                                                                 learning. As a result, our training procedure involves inde-
                                                                                 pendently training γ and f .
                                                                                    Given datasets of objects D = {D1 , · · · Dd }, obser-
                                                                                 vations I = {I 1 , · · · I d } and successful grasps G =
                                                                                 {g 11 , · · · g 1m1 , · · · g 21 , · · · g dmd }, γ can be optimized by min-
                                                                                 imizing the negative log-likelihood of G conditioned on the
                                                                                 observations I with respect to the parameters θ of γ, which
Fig. 4. An overview of sampling from our model architecture. Solid lines
represent neural networks, and dotted lines represent sampling operations.       is given by:
The model takes as input one or more observations of the target object in                                      d      i  m
the form of depth images. The images are passed to an image representation                                 1X 1 X
module α, which maps the images to an embedding s. The embedding s                             J(θ) = −                 log pθ (g ij | I i ).
is the input for the autoregressive module β, which outputs a distribution
                                                                                                           d i=1 mi j=1
over possible grasps g for the object by modeling each dimension g i of the
grasp conditioned on the previous dimensions. We sample k high-likelihood        This can be decomposed as
grasps ~g 1 , · · · ~g k from the model using a beam search. For each of those
                                                                                                 d     mi Xn
grasps, a second observation is captured that corresponds to an aligned                       1X 1 X
                                                                                                             log βk α(I i ) (g il )l<k .
                                                                                                                                     
image in the plane of the potential grasp. A grasp scoring model f maps                   −
each aligned image to a score. The grasp with the highest score is selected                   d i=1 mi j=1
                                                                                                              k=1
for execution on the robot.
                                                                                 This function can be optimized using standard backpropoga-
   The model architecture used for our experiments is out-                       tion and minibatch SGD techniques. [20]
lined in Figure 4. The model consists of two separate neural                        In practice, α is usually a larger model than β and there
networks – a grasp planning module γ(I) = β ◦ α(I) and a                         are often tens or hundreds of successful grasp attempts {g ij }
grasp evaluation model f . The grasp planning module is used                     for a single observation I i . Therefore it is computationally
to sample grasps that are likely to be successful. The grasp                     advantageous to perform the forward pass and gradient
evaluation model takes advantage of more detailed data in                        calculations for each α(I i ) once for all {g ij }.
the form of a close-up image from a camera on the gripper of                        This can be achieved in standard neural network and
the robot to form a more accurate estimate of the likelihood                     backpropagation libraries by stacking all grasps for a given
of each sampled grasp to be successful.                                          object so that SGD minibatches consist of pairs (Ii , g i{j} )
   The image representation s = α(I) is formed by passing                        where g i{j} is the mi × n matrix consisting of all successful
each image through a separate convolutional neural network.                      grasps for object i. To deal with differing values for mi ,

## Page 5

we choose m = max({mi }) and form an m × n matrix by                             All executions were done using a Fetch robot in the
padding the mi × n matrix with arbitrary values. We can                       MuJoCo physics simulator [47]. When evaluating the model,
then write the gradient ∇θ J(θ) of our objective function as                  we sampled k = 20 likely grasps from the model using a
follows:                                                                      beam search with beam width 20. Among these grasps, only
       d                 m     n                                              the one with the highest score according to f is attempted
    1X 1                X      X
             ∇θ α(I i )          ∇θ log βk α(I i ) (g il )l<k
                                                             
−                           1j                                                on the robot. An attempt is considered successful if the robot
    d i=1 mi            j=1                                                   is able to use this grasp to lift the object by 30cm.
                                  k=1

where 1j is an indicator function corresponding to whether                    B. Performance using randomly generated training data
the entry in j was one of the mi successful grasps.                              Figure 5 describes the overall success rate of the algorithm
   This form of the gradient allows us to compute ∇θ α(I i )                  on previously seen and unseen data. The full version of our
once for each I i , which we found to increase training speed                 algorithm is able to achieve greater than 90% success rate on
by more than a factor of 10 in our experiments.                               previously unseen YCB objects even when training entirely
   The grasp evaluation function f is trained using super-                    on randomly generated objects. Training on 1M random
vised learning. Inputs are the hand camera images collected                   objects performs comparably to training on 1M instances
during the data collection process and labels are an indicator                of realistic objects.
function corresponding to whether the grasp was successful.
                                                                                                        ShapeNet      ShapeNet     Random     Random
                       IV. EXPERIMENTS                                         Training set                 Train          Test      Train       Test     Ycb
                                                                               ShapeNet-1M                   0.91         0.91        0.72       0.71     0.93
  The goal of our experiments is to answer the following                       Random-1M                     0.91         0.89        0.86       0.84     0.92
                                                                               ShapeNet-Random-1M            0.92         0.90        0.84       0.81     0.92
questions:
  1) Can grasping models trained on unrealistic randomly                      Fig. 5. Performance of the algorithm on different synthetic test sets. The
                                                                              full algorithm is able to achieve at least 90% success on previously unseen
      generated objects perform as well on novel realistic                    objects from the YCB dataset when trained on any of the three training sets.
      objects as those trained on realistic objects?
  2) How efficiently can we sample grasps from our pro-                          Note that these results were achieved by limiting the robot
      posed autoregressive model architecture?                                to grasps in which the gripper is upright. The success rate
  3) How important is using a large number of unique                          is around 10% lower across experiments when using full 6-
      objects for training grasping models?                                   dimensional grasps. Further experimentation could look into
  4) How well do models trained using our methodology                         whether significantly scaling the amount of training data or
      work in the real world?                                                 using a combination of the 4-dimensional training data and
                                                                              6-dimensional training data could improve performance.
A. Experimental setup
                                                                                 Figure 6 compares the success rate of our algorithm to
   We evaluated our approach by training grasping models                      several baselines. In particular, our full method performs
on three datasets:                                                            significantly better than sampling the highest likelihood grasp
   • ShapeNet-1M, a dataset of 1 Million scenes with a sin-                   from the autoregressive model alone.
     gle object from the ShapeNet dataset with randomized
                                                                                                      ShapeNet      ShapeNet      Random     Random
     orientation and object scale.                                              Training set              Train          Test       Train       Test    Ycb
   • Random-1M, a dataset of 1 Million scenes with a single                     Full Algorithm             0.91         0.89         0.86       0.84    0.92
                                                                                Autoregressive-Only        0.89         0.86         0.80       0.76    0.89
     object generated at random using the procedure above.                      Random                     0.22         0.21         0.10       0.11    0.26
   • ShapeNet-Random-1M, a dataset with 500,000 scenes                          Centroid                   0.30         0.25         0.10       0.12    0.54
     from each of the previous datasets.                                      Fig. 6. Performance of the algorithm compared to baseline approaches. The
For each object set, we recorded 2,000 grasp attempts per                     Full Algorithm and Autoregressive-Only numbers reported are using models
                                                                              trained on random data. The Autoregressive-Only baseline uses the model
object. This number of grasps was selected so that more                       γ to sample a single high-likelihood grasp, and executes that grasp directly
than 95% of objects sampled had at least one successful                       without evaluating it with the model f . The Random baseline samples a
grasp to avoid biasing the dataset to easier objects2 . For data              random grasp. The centroid baseline deterministically attempts to grasps the
                                                                              center of mass of the object, with the approach angle sampled randomly.
generation, we used a disembodied Fetch gripper to improve
execution speed.                                                                 We observed the following three main failure cases for the
   We trained the models using the Adam optimizer [17]                        learned model:
with a learning rate of 10−4 . We trained each model using
                                                                                 1) For objects that are close to the maximum size gras-
three random seeds, and report the average of the three seeds
                                                                                    pable by the gripper (10cm), the grasp chosen some-
unless otherwise noted.
                                                                                    times collides with the object.
   We evaluated the model on 300 training and hold-out
                                                                                 2) In some cases, the model chooses to grasp a curved
scenes from ShapeNet-1M and Random-1M, as well as 300
                                                                                    object at a narrower point to avoid wider points that
scenes generated from the 75 YCB objects with meshes
                                                                                    may cause collision, causing the gripper to slip off.
capable of being graseped by our robot’s gripper.
                                                                                 3) The model cannot find reasonable grasp candidates for
  2 This number is not closer to 100% because a small percentage of the             some highly irregular objects like a chain found in the
random objects in our training set are un-graspable with the Fetch gripper.         YCB dataset.

## Page 6

realistic data, with smaller training sets the more realistic
                                                                                   object distributions perform significantly better on the test
                                                                                   set than does the unrealistic random object distribution.
                                                                                      Note that performance does not appear to have saturated
                                                                                   yet in these examples. We conjecture that more training data
                                                                                   and more training data diversity could help reduce the effects
Fig. 7. Examples of three observed failure cases for our learned models.
Left: the model chooses a grasp for an object that is close to the maximum         of the first two failure cases above, but may not allow the
size of the gripper that collides with the object. Middle: the model chooses       model to overcome the third failure case.
a grasp for a large, highly curved object that causes it to slip off. Right: the
model fails to find a promising grasp for a highly irregular object.



The learned models primarily failed on objects for which
all features are close in size to the maximum allowed by
the gripper. Supplementing the training set with additional
objects on the edge of graspability or combining planning
with visual servoing could alleviate these cases.
   The model also failed for a small number of highly
irregular objects like a chain present in the YCB dataset.
These failure cases present a larger challenge for the use of
random objects in grasping, but additional diversity in the
random generation pipeline may mitigate the issue.

C. Efficiency of the autoregressive model
   To test how efficiently we are able to sample grasps from                       Fig. 9. Impact of number of unique training objects used on the perfor-
                                                                                   mance of the learned model on held out data at test time. Each line represents
our autoregressive model, we looked at the percentage of                           a different training set. The top chart indicates the performance of the models
objects for which the top k most likely grasps according to                        on held out data from the same distribution (i.e., held out ShapeNet or
γ contain at least one successful grasp. Figure 8 shows that                       Random objects depending on the training set), and the bottom chart shows
                                                                                   performance on out-of-sample objects from the ShapeNet dataset.
the most likely grasp according to the model succeeds close
to 90% of the time on YCB objects, and the incremental
likelihood of choosing a valid grasp saturates between 10                          E. Physical robot experiments
and 20 samples, motivating our choice of 20 for k. Note
that more objects have successful grasps among the 20 sam-                            We evaluated the ability of models learned on synthetic
pled than achieve success using our method, suggesting the                         data using our method to transfer to the real world by
performance of the grasp evaluator f could be a bottleneck                         attempting to grasp objects from the YCB dataset with
to the overall performance of the algorithm.                                       a Fetch robot. Figure 10 shows the objects used in our
                                                                                   experiments. Models executed in the real-world were the
                                                                                   Autoregressive-Only variant of our method trained on the
                                                                                   Random-1M dataset with a single depth image from directly
                                                                                   above the scene as input. Figure 11 depicts typical grasp
                                                                                   executions on the Fetch robot during our experiments.
                                                                                      At test time, the depth input was produced by an Intel
                                                                                   RealSense D435 [16]. To model the noise in real-world depth
                                                                                   images, we followed the method of Mahler et al. [24], who
                                                                                   propose the observation model I = αIˆ + , where Iˆ is the
Fig. 8. Percentage of objects that a trained model can grasp successfully          rendered depth image, α is a Gamma random variable and
as a function of number of the number of samples from the autoregressive            is a zero-mean Gaussian random variable.
model attempted. Here, we sample the 20 grasps from the autoregressive
model that have the highest likelihood according to a beam search and count           We tested the learned model on 30 previously unseen
the number of times success occurred on the nth attempt for n < 20.                objects chosen to capture the diversity of the YCB object
                                                                                   dataset. We observed an overall success rate of 80% (24 /
                                                                                   30), which is comparable to the success rate reported on
D. Effect of amount of training data                                               novel objects in other recent papers applying deep learning
  Figure 9 shows the impact of the number of unique objects                        to parallel jaw robotic grasping [23], [24].
in the training set on the performance of our models in                               In addition to the failure modes described above, we saw
validation data held out from the same distribution and                            two additional failure modes in real-world experiments. The
out-of-sample test data from the YCB dataset. Although                             first was an inability to deal with highly translucent objects
with enough data the model trained entirely using randomly                         like the clear lid in our object dataset. This likely results from
generated data performs as well as the models trained using                        the inability of the RealSense to provide accurate readings for

## Page 7

such objects. The second is objects with highly nonuniform           planning module with work on visual servoing for grasping,
densities like the hammer in our dataset. One reason for             and incorporating additional sensor modalities like haptic
this failure is likely that our training data pipeline does not      feedback.
generate objects with components of different densities.                Another exciting direction is to explore using domain
   A video of our real-world experiments is available on the         randomization for generalization in other robotic tasks. If
website for this paper.3                                             realistic object models are not needed, tasks like pick-and-
                                                                     place, grasping in clutter, and tool use may benefit from
                                                                     the ability to randomly generate hundreds of thousands or
                                                                     millions of 3D scenes.

                                                                                           ACKNOWLEDGEMENTS
                                                                        We thank Lukas Biewald and Rocky Duan for helpful
                                                                     discussions, brainstorming, and support. The project could
                                                                     not have happened without the help of Rachel Fong, Alex
                                                                     Ray, Jonas Schneider, Peter Welinder, and the rest of the
                                                                     engineering team at OpenAI.
        Fig. 10.   The objects used in our real-world experiments.
                                                                                                 R EFERENCES
                                                                      [1] Antonio Bicchi and Vijay Kumar. Robotic grasping and contact: A
                                                                          review. In Robotics and Automation, 2000. Proceedings. ICRA’00.
                                                                          IEEE International Conference on, volume 1, pages 348–353. IEEE,
                                                                          2000.
                                                                      [2] Jeannette Bohg, Antonio Morales, Tamim Asfour, and Danica Kragic.
                                                                          Data-driven grasp synthesisa survey. IEEE Transactions on Robotics,
                                                                          30(2):289–309, 2014.
                                                                      [3] Konstantinos Bousmalis, Alex Irpan, Paul Wohlhart, Yunfei Bai,
                                                                          Matthew Kelcey, Mrinal Kalakrishnan, Laura Downs, Julian Ibarz,
                                                                          Peter Pastor, Kurt Konolige, et al. Using simulation and domain
                                                                          adaptation to improve efficiency of deep robotic grasping. arXiv
                                                                          preprint arXiv:1709.07857, 2017.
                                                                      [4] Berk Calli, Arjun Singh, Aaron Walsman, Siddhartha Srinivasa, Pieter
                                                                          Abbeel, and Aaron M Dollar. The ycb object and model set: Towards
                                                                          common benchmarks for manipulation research. In Advanced Robotics
                                                                          (ICAR), 2015 International Conference on, pages 510–517. IEEE,
                                                                          2015.
                                                                      [5] Angel X Chang, Thomas Funkhouser, Leonidas Guibas, Pat Hanrahan,
                                                                          Qixing Huang, Zimo Li, Silvio Savarese, Manolis Savva, Shuran Song,
                                                                          Hao Su, et al. Shapenet: An information-rich 3d model repository.
                                                                          arXiv preprint arXiv:1512.03012, 2015.
                                                                      [6] Matei Ciocarlie, Kaijen Hsiao, Edward Gil Jones, Sachin Chitta,
                                                                          Radu Bogdan Rusu, and Ioan A Şucan. Towards reliable grasping and
        Fig. 11.   Typical grasp executions on the physical robot.
                                                                          manipulation in household environments. In Experimental Robotics,
                                                                          pages 241–252. Springer, 2014.
                                                                      [7] Mathieu Germain, Karol Gregor, Iain Murray, and Hugo Larochelle.
                         V. CONCLUSION                                    Made: masked autoencoder for distribution estimation. In Proceedings
                                                                          of the 32nd International Conference on Machine Learning (ICML-
   We demonstrated that a grasping model trained entirely us-             15), pages 881–889, 2015.
ing non-realistic procedurally generated objects can achieve          [8] Corey Goldfeder, Peter K Allen, Claire Lackner, and Raphael Pelossof.
                                                                          Grasp planning via decomposition trees. In Robotics and Automation,
a high success rate on realistic objects despite no training on           2007 IEEE International Conference on, pages 4679–4684. IEEE,
a realistic objects. Our grasping model architecture allows               2007.
for efficient sampling of high-likelihood grasps at evaluation        [9] Ian Goodfellow, Jean Pouget-Abadie, Mehdi Mirza, Bing Xu, David
                                                                          Warde-Farley, Sherjil Ozair, Aaron Courville, and Yoshua Bengio.
time, with a successful grasp being found for 96% of objects              Generative adversarial nets. In Z. Ghahramani, M. Welling, C. Cortes,
in the first 20 samples. By scoring those samples, we can                 N. D. Lawrence, and K. Q. Weinberger, editors, Advances in Neural
achieve an overall success rate of 92% on realistic objects on            Information Processing Systems 27, pages 2672–2680. Curran Asso-
                                                                          ciates, Inc., 2014.
the first attempt. We also demonstrated that models learned          [10] Karol Gregor, Ivo Danihelka, Andriy Mnih, Charles Blundell, and
using our method can be transferred successfully to the real              Daan Wierstra. Deep autoregressive networks. arXiv preprint
world.                                                                    arXiv:1310.8499, 2013.
                                                                     [11] Saurabh Gupta, Pablo Arbeláez, Ross Girshick, and Jitendra Malik.
   Future directions that could improve the success rate of               Aligning 3d models to rgb-d images of cluttered scenes. In Pro-
the trained models include scaling up to larger training                  ceedings of the IEEE Conference on Computer Vision and Pattern
sets, providing the model with feedback from failed grasps                Recognition, pages 4731–4740, 2015.
                                                                     [12] Stefan Hinterstoisser, Stefan Holzer, Cedric Cagniart, Slobodan Ilic,
to influence further grasp selection, combining our grasp                 Kurt Konolige, Nassir Navab, and Vincent Lepetit. Multimodal
                                                                          templates for real-time detection of texture-less objects in heavily
  3 https://sites.google.com/openai.com/domainrandomization-              cluttered scenes. In Computer Vision (ICCV), 2011 IEEE International
grasping/home                                                             Conference on, pages 858–865. IEEE, 2011.

## Page 8

[13] Nick Jakobi. Evolutionary robotics and the radical envelope-of-noise            Automation, 2004. Proceedings. ICRA’04. 2004 IEEE International
     hypothesis. Adaptive behavior, 6(2):325–368, 1997.                              Conference on, volume 4, pages 3512–3518. IEEE, 2004.
[14] Edward Johns, Stefan Leutenegger, and Andrew J Davison. Deep               [36] Lerrel Pinto, James Davidson, and Abhinav Gupta. Supervision via
     learning a grasp function for grasping under gripper pose uncertainty.          competition: Robot adversaries for learning tasks. arXiv preprint
     In Intelligent Robots and Systems (IROS), 2016 IEEE/RSJ Interna-                arXiv:1610.01685, 2016.
     tional Conference on, pages 4461–4468. IEEE, 2016.                         [37] Domenico Prattichizzo, Monica Malvezzi, Marco Gabiccini, and An-
[15] Ben Kehoe, Akihiro Matsukawa, Sal Candido, James Kuffner, and                   tonio Bicchi. On the manipulability ellipsoids of underactuated
     Ken Goldberg. Cloud-based robot grasping with the google object                 robotic hands with compliance. Robotics and Autonomous Systems,
     recognition engine. In Robotics and Automation (ICRA), 2013 IEEE                60(3):337–346, 2012.
     International Conference on, pages 4263–4270. IEEE, 2013.                  [38] Domenico Prattichizzo and Jeffrey C Trinkle. Grasping. In Springer
[16] Leonid Keselman, John Iselin Woodfill, Anders Grunnet-Jepsen, and               handbook of robotics, pages 955–988. Springer, 2016.
     Achintya Bhowmik. Intel realsense stereoscopic depth cameras. arXiv        [39] Alberto Rodriguez, Matthew T Mason, and Steve Ferry. From
     preprint arXiv:1705.05548, 2017.                                                caging to grasping. The International Journal of Robotics Research,
[17] Diederik Kingma and Jimmy Ba. Adam: A method for stochastic                     31(7):886–900, 2012.
     optimization. arXiv preprint arXiv:1412.6980, 2014.                        [40] Carlos Rosales, Raúl Suárez, Marco Gabiccini, and Antonio Bicchi.
[18] Alex Krizhevsky, Ilya Sutskever, and Geoffrey E Hinton. Imagenet                On the synthesis of feasible and prehensile robotic grasps. In Robotics
     classification with deep convolutional neural networks. In Advances             and Automation (ICRA), 2012 IEEE International Conference on,
     in neural information processing systems, pages 1097–1105, 2012.                pages 550–556. IEEE, 2012.
[19] Hugo Larochelle and Stanislas Lauly. A neural autoregressive topic         [41] Fereshteh Sadeghi and Sergey Levine. (cad) 2 rl: Real single-image
     model. In Advances in Neural Information Processing Systems, pages              flight without a single real image. arXiv preprint arXiv:1611.04201,
     2708–2716, 2012.                                                                2016.
[20] Hugo Larochelle and Iain Murray. The neural autoregressive dis-            [42] Anis Sahbani, Sahar El-Khoury, and Philippe Bidaud. An overview
     tribution estimator. In Proceedings of the Fourteenth International             of 3d object grasp synthesis algorithms. Robotics and Autonomous
     Conference on Artificial Intelligence and Statistics, pages 29–37, 2011.        Systems, 60(3):326–336, 2012.
[21] Quoc V Le, David Kamm, Arda F Kara, and Andrew Y Ng. Learning              [43] Ashutosh Saxena, Justin Driemeyer, and Andrew Y Ng. Robotic
     to grasp objects with multiple contact points. In Robotics and                  grasping of novel objects using vision. The International Journal of
     Automation (ICRA), 2010 IEEE International Conference on, pages                 Robotics Research, 27(2):157–173, 2008.
     5062–5069. IEEE, 2010.                                                     [44] Ashutosh Saxena, Lawson LS Wong, and Andrew Y Ng. Learning
[22] Ian Lenz, Honglak Lee, and Ashutosh Saxena. Deep learning for                   grasp strategies with partial shape information. In AAAI, volume 3,
     detecting robotic grasps. The International Journal of Robotics                 pages 1491–1494, 2008.
     Research, 34(4-5):705–724, 2015.                                           [45] John D Schulman, Ken Goldberg, and Pieter Abbeel. Grasping and
[23] Sergey Levine, Peter Pastor, Alex Krizhevsky, Julian Ibarz, and                 fixturing as submodular coverage problems. In Robotics Research,
     Deirdre Quillen. Learning hand-eye coordination for robotic grasping            pages 571–583. Springer, 2017.
     with deep learning and large-scale data collection. The International      [46] Josh Tobin, Rachel Fong, Alex Ray, Jonas Schneider, Wojciech
     Journal of Robotics Research, page 0278364917710318, 2016.                      Zaremba, and Pieter Abbeel. Domain randomization for transferring
[24] Jeffrey Mahler, Jacky Liang, Sherdil Niyaz, Michael Laskey, Richard             deep neural networks from simulation to the real world. arXiv preprint
     Doan, Xinyu Liu, Juan Aparicio Ojea, and Ken Goldberg. Dex-net                  arXiv:1703.06907, 2017.
     2.0: Deep learning to plan robust grasps with synthetic point clouds       [47] Emanuel Todorov, Tom Erez, and Yuval Tassa. Mujoco: A physics
     and analytic grasp metrics. arXiv preprint arXiv:1703.09312, 2017.              engine for model-based control. In Intelligent Robots and Systems
[25] Jeffrey Mahler, Matthew Matl, Xinyu Liu, Albert Li, David Gealy, and            (IROS), 2012 IEEE/RSJ International Conference on, pages 5026–
     Ken Goldberg. Dex-net 3.0: Computing robust robot suction grasp                 5033. IEEE, 2012.
     targets in point clouds using a new analytic model and deep learning.      [48] Aaron van den Oord, Nal Kalchbrenner, Lasse Espeholt, koray
     arXiv preprint arXiv:1709.06670, 2017.                                          kavukcuoglu, Oriol Vinyals, and Alex Graves. Conditional image
[26] Andrew T Miller and Peter K Allen. Graspit! a versatile simulator for           generation with pixelcnn decoders. In D. D. Lee, M. Sugiyama,
     robotic grasping. IEEE Robotics & Automation Magazine, 11(4):110–               U. V. Luxburg, I. Guyon, and R. Garnett, editors, Advances in
     122, 2004.                                                                      Neural Information Processing Systems 29, pages 4790–4798. Curran
[27] Andrew T Miller, Steffen Knoop, Henrik I Christensen, and Peter K               Associates, Inc., 2016.
     Allen. Automatic grasp planning using shape primitives. In Robotics        [49] Ulrich Viereck, Andreas ten Pas, Kate Saenko, and Robert Platt.
     and Automation, 2003. Proceedings. ICRA’03. IEEE International                  Learning a visuomotor controller for real world robotic grasping using
     Conference on, volume 2, pages 1824–1829. IEEE, 2003.                           easily simulated depth images. arXiv preprint arXiv:1706.04652,
                                                                                     2017.
[28] Luis Montesano, Manuel Lopes, Alexandre Bernardino, and José
                                                                                [50] Jonathan Weisz and Peter K Allen. Pose error robust grasping from
     Santos-Victor. Learning object affordances: from sensory–motor
                                                                                     contact wrench space metrics. In Robotics and Automation (ICRA),
     coordination to imitation. IEEE Transactions on Robotics, 24(1):15–
                                                                                     2012 IEEE International Conference on, pages 557–562. IEEE, 2012.
     26, 2008.
                                                                                [51] Ziang Xie, Arjun Singh, Justin Uang, Karthik S Narayan, and Pieter
[29] Antonio Morales, Eris Chinellato, Andrew H Fagg, and Angel P
                                                                                     Abbeel. Multimodal blending for high-accuracy instance recognition.
     Del Pobil. Using experience for assessing grasp reliability. Inter-
                                                                                     In Intelligent Robots and Systems (IROS), 2013 IEEE/RSJ Interna-
     national Journal of Humanoid Robotics, 1(04):671–691, 2004.
                                                                                     tional Conference on, pages 2214–2221. IEEE, 2013.
[30] Igor Mordatch, Kendall Lowrey, and Emanuel Todorov. Ensemble-
                                                                                [52] Xinchen Yan, Mohi Khansari, Yunfei Bai, Jasmine Hsu, Arkanath
     cio: Full-body dynamic motion planning that transfers to physical
                                                                                     Pathak, Arbhinav Gupta, James Davidson, and Honglak Lee. Learning
     humanoids. In Intelligent Robots and Systems (IROS), 2015 IEEE/RSJ
                                                                                     grasping interaction with geometry-aware 3d representations. arXiv
     International Conference on, pages 5307–5314. IEEE, 2015.
                                                                                     preprint arXiv:1708.07303, 2017.
[31] Richard M Murray, Zexiang Li, S Shankar Sastry, and S Shankara
                                                                                [53] Andy Zeng, Kuan-Ting Yu, Shuran Song, Daniel Suo, Ed Walker, Al-
     Sastry. A mathematical introduction to robotic manipulation. CRC
                                                                                     berto Rodriguez, and Jianxiong Xiao. Multi-view self-supervised deep
     press, 1994.
                                                                                     learning for 6d pose estimation in the amazon picking challenge. In
[32] Van-Duc Nguyen. Constructing force-closure grasps. The Interna-                 Robotics and Automation (ICRA), 2017 IEEE International Conference
     tional Journal of Robotics Research, 7(3):3–16, 1988.                           on, pages 1386–1383. IEEE, 2017.
[33] Aaron van den Oord, Sander Dieleman, Heiga Zen, Karen Simonyan,            [54] Fangyi Zhang, Jürgen Leitner, Michael Milford, and Peter Corke. Sim-
     Oriol Vinyals, Alex Graves, Nal Kalchbrenner, Andrew Senior, and                to-real transfer of visuo-motor policies for reaching in clutter: Domain
     Koray Kavukcuoglu. Wavenet: A generative model for raw audio.                   randomization and adaptation with modular networks. arXiv preprint
     arXiv preprint arXiv:1609.03499, 2016.                                          arXiv:1709.05746, 2017.
[34] Aaron van den Oord, Nal Kalchbrenner, and Koray Kavukcuoglu.
     Pixel recurrent neural networks. arXiv preprint arXiv:1601.06759,
     2016.
[35] Raphael Pelossof, Andrew Miller, Peter Allen, and Tony Jebara.
     An svm learning approach to robotic grasping. In Robotics and
