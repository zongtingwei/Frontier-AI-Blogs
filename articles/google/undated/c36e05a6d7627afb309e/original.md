# Synthesizing Programs for Images using Reinforced Adversarial Learning

Source: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/learning-to-write-programs-that-generate-images/SPIRAL.pdf

## Page 1

Synthesizing Programs for Images using Reinforced Adversarial Learning


              Yaroslav Ganin 1 Tejas Kulkarni 2 Igor Babuschkin 2 S. M. Ali Eslami 2 Oriol Vinyals 2


                         Abstract
     Advances in deep generative networks have led
     to impressive results in recent years. Neverthe-
     less, such models can often waste their capacity
     on the minutiae of datasets, presumably due to
     weak inductive biases in their decoders. This is
     where graphics engines may come in handy since
     they abstract away low-level details and represent
     images as high-level programs. Current methods
     that combine deep learning and renderers are lim-
     ited by hand-crafted likelihood or distance func-
     tions, a need for large amounts of supervision, or            Figure 1. SPIRAL takes as input either random noise or images
     difficulties in scaling their inference algorithms            and iteratively produces plausible samples or reconstructions via
     to richer datasets. To mitigate these issues, we              graphics program synthesis. The first row depicts an unconditional
     present SPIRAL, an adversarially trained agent                run given random noise. The second, third and fourth rows depict
     that generates a program which is executed by a               conditional execution given an image with a handwritten character,
     graphics engine to interpret and sample images.               the Mona Lisa, and objects arranged in a 3D scene.
     The goal of this agent is to fool a discriminator
     network that distinguishes between real and ren-
     dered data, trained with a distributed reinforce-             that character, and similarly, knowing the underlying layout
     ment learning setup without any supervision. A                of a room can aid with planning, navigation and interaction
     surprising finding is that using the discrimina-              in that room. Furthermore, this structure can be exploited
     tor’s output as a reward signal is the key to allow           for generalization, rapid learning, and even communication
     the agent to make meaningful progress at match-               with other agents. It is commonly believed that humans
     ing the desired output rendering. To the best of              exploit simulations to learn this skill (Lake et al., 2017).
     our knowledge, this is the first demonstration of             By experimenting with a pen and a piece of paper we learn
     an end-to-end, unsupervised and adversarial in-               how our hand movements lead to written characters, and
     verse graphics agent on challenging real world                via imagination we learn how architectural layouts manifest
     (MNIST, O MNIGLOT, C ELEBA) and synthetic                     themselves in reality.
     3D datasets. A video of the agent can be found at             In the visual domain, inversion of a renderer for the purposes
     https://youtu.be/iSyvwAwa7vk.                                 of scene understanding is typically referred to as inverse
                                                                   graphics (Mansinghka et al., 2013; Kulkarni et al., 2015a).
                                                                   Training vision systems using the inverse graphics approach
1. Introduction                                                    has remained a challenge. Renderers typically expect as in-
                                                                   put programs that have sequential semantics, are composed
Recovering structured representations from raw sensations          of discrete symbols (e.g., keystrokes in a CAD program),
is an ability that humans readily possess and frequently use.      and are long (tens or hundreds of symbols). Additionally,
Given a picture of a hand-written character, decomposing           matching rendered images to real data poses an optimization
it into strokes can make it easier to classify or re-imagine       problem as black-box graphics simulators are not differen-
   Work done while YG was an intern at DeepMind. 1 Montreal        tiable in general.
Institute for Learning Algorithms, Montrèal, Canada 2 DeepMind,   To address these problems, we present a new approach for
London, United Kingdom. Correspondence to: Yaroslav Ganin
<yaroslav.ganin@gmail.com>.                                        interpreting and generating images using Deep Reinforced
                                                                   Adversarial Learning. In this approach, an adversarially
                                                                   trained agent generates visual programs which are in turn

## Page 2

Synthesizing Programs for Images using Reinforced Adversarial Learning
                                                                                                                               Policy Learner

      Cond          π           π            π            π                                                                       D              LG
                                                                                                                     der
                                                                                                                na
                                                                       Actors                                     lR
                                                                                                      Queue         en
                   place       place        place      change to                                                Fi
                   small       small        large         large                                                                 Unrolled        Entropy
                    red        green        purple        blue            π           R                                           π              Loss
                    box       cylinder     capsule       sphere                                                 Trajectories
                at (8, 13)   at (2, 2)    at (8, 8)    at (13, 8)



                                                                          π           R                                           D
                   R            R            R            R                                                      Generated
                                                                                                      Replay       Data
                                                                                                                                                LD

                                                                                                                     Real
                                                                                                                                  D
                                                                                                      Dataset        Data
                                                                                                                               Discriminator Learner
                                (a)                                                                     (b)

Figure 2. The SPIRAL architecture. (a) An execution trace of the SPIRAL agent. The policy outputs program fragments which are
rendered into an image at each step via a graphics engine R. The agent can make use of these intermediate renders to adjust its policy. The
agent only receives a reward in the final step of execution. (b) Distributed training of SPIRAL. A collection of actors (in our experiments,
up to 64), asynchronously and continuously produce execution traces. This data, along with a training dataset of ground-truth renderings,
are passed to a Wasserstein discriminator on a separate GPU for adversarial training. The discriminator assesses the similarity of the final
renderings of the traces to the ground-truth. A separate off-policy GPU learner receives batches of execution traces and trains the agent’s
parameters via policy-gradients to maximize the reward assigned to them by the discriminator, i.e., to match the distribution of the ground
truth dataset.


executed by a graphics engine to generate images, either                2. Related Work
conditioned on data or unconditionally. The agent is re-
warded by fooling a discriminator network, and is trained               The idea of inverting simulators to interpret images has
with distributed reinforcement learning without any extra               been explored extensively in recent years (Nair et al., 2008;
supervision. The discriminator network itself is trained to             Paysan et al., 2009; Mansinghka et al., 2013; Loper & Black,
distinguish between rendered and real images.                           2014; Kulkarni et al., 2015a; Jampani et al., 2015). Struc-
                                                                        tured object-attribute based ‘de-rendering’ models have
Our contributions are as follows:                                       been proposed for interpretation of images (Wu et al., 2017b)
                                                                        and videos (Wu et al., 2017a). Concurrent work has ex-
   • An adversarially trained reinforcement learning agent              plored the use of Constructive Solid Geometry primitives
     that interprets and generates images in the space of               for explaining binary images (Sharma et al., 2017). Loper
     visual programs. Crucially, the architecture of our                & Black (2014) proposed the idea of differentiable inverse
     agent is agnostic both to the semantics of the visual              graphics, which is efficient for optimizing continuous vari-
     program and to the domain.                                         ables but cannot handle discrete variables. Earlier work has
                                                                        also explored using reinforcement learning for automatic
   • Scaling inverse graphics to real world and procedural              generation of single brush strokes (Xie et al., 2013). How-
     datasets without the need for labels. In particular, our           ever, scaling these approaches to larger real-world datasets,
     model discovers pen strokes that give rise to MNIST                particularly at test-time, has remained a challenge.
     and O MNIGLOT characters, brush strokes that give rise
     to celebrity faces, and scene descriptions that, once ren-         Inferring motor programs for the reconstruction of MNIST
     dered, reconstruct an image of a 3D scene (Figure 1).              digits was first studied in (Nair & Hinton, 2006). The gen-
                                                                        erative model is parametrized by two pairs of opposing
   • Evidence that utilizing a discriminator’s output as the            springs whose stiffness is controlled by a motor program.
     reward signal for reinforcement learning is significantly          The training procedure involved starting with a prototype
     better at optimizing the pixel error between renderings            program and its corresponding observation. Random noise
     and data, compared to directly optimizing pixel error.             was then added to this prototype in order to produce new
                                                                        training examples until the generated distribution stretched
   • A showcase of state-of-the-art deep reinforcement                  to cover the manifold of the training digits. In contrast, our
     learning techniques, which can provide a scaling path              model automatically learns the training curriculum via the
     for inverse graphics, and could lead to broader implica-           discriminator and the same agent is suitable for a range of
     tions for program synthesis in future work.                        scene understanding problems, including those in 3D.

## Page 3

Synthesizing Programs for Images using Reinforced Adversarial Learning

Visual program induction has recently been studied in             Thus, our task is equivalent to recovering a distribution
the context of hand-written characters on the O MNIGLOT           pa such that pd ≈ R(pa ). We model pa with a recurrent
dataset (Lake et al., 2015). This model achieves impres-          neural network π which we call the policy network (or,
sive performance but requires parses from a hand-crafted          somewhat sloppily, the agent). The generation process G,
algorithm to initialize training and was not demonstrated         which consists of a policy π and a renderer R, is illustrated
to generalize beyond hand-written characters. Ellis et al.        in Figure 2a.
(2017) proposed a visual program induction model to infer
                                                                  In order to optimize π, we employ the adversarial framework
LATEXprograms for diagram understanding. More recently,
                                                                  (Goodfellow et al., 2014). In this framework, the generator
the sketch-rnn model (Ha & Eck, 2017) used sequence-
                                                                  (denoted as G) aims to maximally confuse a discrimina-
to-sequence learning (Sutskever et al., 2014) to produce
                                                                  tor network D which is trained to distinguish between the
impressive sketches both unconditionally and conditioned
                                                                  samples drawn from pd and the samples generated by the
on data. However, similar to the aforementioned works and
                                                                  model. As a result, the distribution defined by G (denoted
unlike SPIRAL, the model requires supervision in the form
                                                                  as pg ) gradually becomes closer to pd . Crucially, and unlike
of sketches and corresponding sequences of strokes.
                                                                  previous work, our training procedure does not require any
In the neural network community, there have been analogous        strong supervision in the form of aligned examples from pd
attempts at inferring and learning feed-forward or recurrent      and pa .
procedures for image generation (LeCun et al., 2015; Hinton
                                                                  We give the concrete training objectives for G and D below.
& Salakhutdinov, 2006; Goodfellow et al., 2014; Ackley
et al., 1987; Kingma & Welling, 2013; Oord et al., 2016;
Kulkarni et al., 2015b; Eslami et al., 2016; Reed et al., 2017;   3.2. Objectives
Gregor et al., 2015). These models demonstrate impressive         In our experiments, we found that the original minimax
image generation capabilities but generally lack the ability      objective from Goodfellow et al. (2014) was hard to opti-
to infer structured representations of images.                    mize in the context of our model, so we opted for using a
Our approach employs adversarial training techniques, first       variant that employs Wasserstein distance as a measure of
used for generative modeling (Goodfellow et al., 2014) and        divergence between distributions (Gulrajani et al., 2017), as
domain adaptation (Ganin & Lempitsky, 2015). Generative           it appears to handle vastly dissimilar pg and pd more grace-
Adversarial Networks (GANs) (Goodfellow et al., 2014)             fully. In this case, the discriminator is considered “confused”
were orignally used for image generation but have now             if it assigns the same scores (in expectation) to the inputs
been successfully applied to model audio, text and motor          coming both from pd and pg . We note that our approach can
behaviors (Ho & Ermon, 2016; Merel et al., 2017). Per-            be used in conjunction with other forms of GAN objectives
haps the most interesting extension in our context is their       as well.
use in domain transfer, where images from one domain              Discriminator. Following (Gulrajani et al., 2017), we de-
(e.g., segmentations) were mapped to another (e.g., pixels).      fine the objective for D as:
Models such as pix2pix (Isola et al., 2017), CycleGAN
(Zhu et al., 2017) and AIGN (Tung et al., 2017) fall in this             LD = −Ex∼pd [D(x)] + Ex∼pg [D(x)] + R,              (1)
category.
                                                                  where R is a regularization term softly constraining D to
The SPIRAL agent builds upon this literature, has minimal
                                                                  stay in the set of Lipschitz continuous functions (for some
hand-crafting in its design, requires no supervision in the
                                                                  fixed Lipschitz constant). It is worth noting that the solution
form of pairs of programs and corresponding images and,
                                                                  to (1) is defined up to an additive constant. Due to the nature
as we demonstrate in the following sections, is applicable
                                                                  of how we use discriminator outputs during training of π, we
across a wide range of domains.
                                                                  found it beneficial to resolve this ambiguity by encouraging
                                                                  D(x) to be close to 0 on average for x ∼ 12 pg + 12 pd .
3. The SPIRAL Agent
                                                                  Generator. We formally define π as a network that at every
3.1. Overview                                                     time step t predicts a distribution over all possible com-
                                                                  mands πt = π(at |st ; θ), where st is the recurrent state of
Our goal is to construct a generative model G capable             the network, and θ is a set of learnable parameters. Given
of sampling from some target data distribution pd . To            a sequence of samples (at | at ∼ πt , 1 ≤ t ≤ N ), a sample
that end, we propose using an external black-box render-          from pg is then computed as R(a1 , a2 , . . . , aN ). Since the
ing simulator R that accepts a sequence of commands               generator is an arbitrary non-differentiable function, we
a = (a1 , a2 , . . . , aN ) and transforms them into the domain   cannot optimize
of interest, e.g., a bitmap. For example, R could be a CAD
program rendering descriptions of primitives into 3D scenes.                         LG = −Ex∼pg [D(x)]                      (2)

## Page 4

Synthesizing Programs for Images using Reinforced Adversarial Learning

with naive gradient descent. Therefore we pose this prob-             • Actors are responsible for generating the training trajec-
lem as maximization of the expected return which can be                 tories through interaction between the policy network
solved using standard techniques from reinforcement learn-              and the rendering simulator. Each trajectory contains a
ing. Specifically, we employ a variant of the REINFORCE                 sequence ((πt , at ) | 1 ≤ t ≤ N ) as well as all interme-
(Williams, 1992) algorithm, advantage actor-critic (A2C):               diate renderings produced by R.
                 X                                                    • A policy learner receives trajectories from the actors,
       LG = −         log π(at | st ; θ) [Rt − V π (st )] ,   (3)
                                                                        combines them into a batch and updates π by perform-
                  t
                                                                        ing an SGD step on LG (2). Following common prac-
where V π is an approximation to the value function                     tice (Mnih et al., 2016), we augment LG with an en-
                                                   PN which
is considered to be independent of θ, and Rt = t rt is a                tropy penalty encouraging exploration.
1-sample Monte-Carlo estimate of the return. Optimizing
                                                                      • In contrast to the base IMPALA setup, we define an ad-
(3) recovers the solution to (2) if the rewards are set to:
                                                                        ditional discriminator learner. This worker consumes
              (                                                         random examples from pd , as well as generated data
                0,                            t<N,                      (final renders) coming from the actor workers, and
         rt =                                               (4)
                D(R(a1 , a2 , . . . , aN )) , t = N .                   optimizes LD (1).

One interesting aspect of this new formulation is that we           In the original paper introducing WGAN with gradient
can also bias the search by introducing intermediate rewards        penalty (Gulrajani et al., 2017), the authors note that in
which may depend not only on the output of R but also on            order to obtain better performance, the discriminator has
commands used to generate that output. We present several           to be updated more frequently than the generator. In our
examples of such rewards in Section 4.                              setting, generation of each model sample is expensive since
                                                                    it involves multiple invocations of an external simulator. We
3.3. Conditional Generation                                         therefore do not omit any trajectories in the policy learner.
                                                                    Instead, we decouple the D updates from the π updates
So far, we have described the case of unconditional gen-
                                                                    by introducing a replay buffer that serves as a communica-
eration, but in many situations it is useful to condition the
                                                                    tion layer between the actors and the discriminator learner.
model on auxiliary input (Mirza & Osindero, 2014). For
                                                                    That allows the latter to optimize D at a higher rate than
instance, one might be interested in finding a specific pro-
                                                                    the training of the policy network due to the difference in
gram that generates a given image xtarget . That could be
                                                                    network sizes (π is a multi-step RNN, while D is a plain
achieved by supplying xtarget both to the policy and to the
                                                                    CNN). We note that even though sampling from a replay
discriminator networks. In other words,
                                                                    buffer inevitably leads to smoothing of pg , we found this
                                                                    setup to work well in practice.
                  pg = R (pa (a|xtarget )) ,                  (5)

while pd becomes a Dirac δ-function centered at xtarget . The       4. Experiments
first two terms in (1) thus reduce to
                                                                    4.1. Datasets
        −D(xtarget | xtarget ) + Ex∼pg [D(x|xtarget )] .      (6)   We validate our approach on three real-world and one syn-
                                                                    thetic image dataset. The first, MNIST (LeCun et al., 1998),
It can be shown that for this particular setting of pg and          is regarded as a standard sanity check for newly proposed
pd , the `2 -distance is an optimal discriminator. However,         generative models. It contains 70,000 examples of hand-
in general it is not a unique solution to (1) and may be a          written digits, of which 10,000 constitute a test set. Each
poor candidate to be used as the generator’s reward signal          example is a 28 × 28 grayscale image. Although the dataset
(see Section A in the appendix for details). In Section 4, we       is often considered “solved” by neural decoder-based ap-
empirically evaluate both `2 and a dynamically learned D            proaches (including GANs and VAEs), these approaches do
and conclude that those two options are not equivalent in           not focus on recovering interpretable structure from the data.
practice (for example, see Figure 8a).                              We, therefore, choose not to discard MNIST from the em-
                                                                    pirical evaluation since it is likely that additional constraints
3.4. Distributed Learning                                           increase the difficulty of the modeling task.
Our training pipeline is outlined in Figure 2b. It is an ex-        The second dataset, O MNIGLOT (Lake et al., 2015), com-
tension of the recently proposed IMPALA architecture (Es-           prises 1623 handwritten characters from 50 alphabets. Com-
peholt et al., 2018). For training, we define three kinds of        pared to MNIST, this dataset introduces three additional
workers:                                                            challenges: higher data variability, higher complexity of

## Page 5

Synthesizing Programs for Images using Reinforced Adversarial Learning

 Control point, a1t = pc                                                     where τ ∈ [0, 1]. In our experiments, we define the valid
                                                                             range of locations as a 32 × 32 grid imposed on C. We
                                                End point,    a2t = lt+1
                                                Pressure,              a3t
                                                                             set l0 to the upper left corner of the canvas. The next 5
                                                Brush size,            a4t   components represent the appearance of the stroke: the
                                                Color,
                                                                  {5,6,7}
                                                                 at          pressure that the agent applies to the brush (10 levels), the
      Current location, lt
                                                                             brush size, and the stroke color characterized by mixture
                                                                             of red, green and blue (20 bins for each color component).
                                                                             The last element of at is a binary flag specifying the type of
Figure 3. Illustration of the agent’s action space in the                    action: the agent can choose either to produce a stroke or
libmypaint environment. We show three different strokes (red,                to jump right to lt+1 . For grayscale datasets (MNIST and
green, blue) that can result from a single instruction from the agent        O MNIGLOT), we omit the color components.
to the renderer. Starting from a position on the canvas, the agent
selects the coordinates of the next end point, the coordinates of the        In the M U J O C O S CENES experiment, we render images
intermediate control point, as well as the brush size, pressure and          using a MuJoCo-based environment (Todorov et al., 2012).
color. See Section 4.2 for details.                                          At each time step, the agent has to decide on the object
                                                                             type (4 options), its location on a 16 × 16 grid, its size
                                                                             (3 options) and the color (3 color components with 4 bins
symbols (e.g., disjoint subcurves) and fewer (only 20) data                  each). The resulting tuple is sent to the environment, which
points per symbol class.                                                     adds an object to the scene according to the specification.
                                                                             Additionally, the agent can decide to skip a move or change
Since both MNIST and O MNIGLOT represent a restricted
                                                                             the most recently emitted object. All three types of actions
line drawing domain, we diversify our set of experiments
                                                                             are illustrated in Figure 2a.
by testing the proposed method on C ELEBA (Liu et al.,
2015). The dataset contains over 200,000 color headshots
of celebrities with large variation in poses, backgrounds and                4.3. MNIST
lighting conditions.                                                         For the MNIST dataset, we conduct two sets of experiments.
Lastly, we are interested in evaluating our approach on the                  In the first set, we train an unconditional agent to model the
task of unsupervised 3D scene understanding which is a                       data distribution. Along with the reward provided by the
crucial precursor for manipulating and reasoning about ob-                   discriminator we also use auxiliary penalties expressing our
jects in the real world. To that end, we created a procedural                inductive biases for the particular type of data. To encourage
dataset called M U J O C O S CENES consisting of renders of                  the agent to draw a digit in a single continuous motion of the
simple 3D primitives (up to 5 objects) scattered around a                    brush, we provide a small negative reward for starting each
square platform (see Figure 10). The training set is com-                    continuous sequence of strokes. We also found it beneficial
prised of 50,000 RGB images generated by means of the                        to penalize our model for not producing any visible strokes
MuJoCo environment discussed in the next section.                            at all. The resulting agent manages to generate samples
                                                                             clearly recognizable as hand-written digits. Examples of
In each case, we rescale the images to 64 × 64, which                        such generations are shown in Figure 4a.
allows us to reuse the same network architectures in all the
experiments, demonstrating the generality of our method.                     In the second set of experiments, we train an agent to gener-
                                                                             ate the strokes for a given target digit, and we compare two
                                                                             kinds of rewards discussed in Section 3.3: fixed `2 -distance
4.2. Environments
                                                                             and the discriminator score. The results are summarized
We introduce two new rendering environments. For                             in Figure 8a (blue curves). We note that the discriminator-
MNIST, O MNIGLOT and C ELEBA generation we use an                            based approach significantly speeds up training of the model
open-source painting library libmypaint (libmypaint                          and achieves lower final `2 error. When no auxiliary rewards
contributors, 2018). The agent controls a brush and pro-                     were employed, `2 -based runs failed to learn reasonable
duces a sequence of (possibly disjoint) strokes on a canvas                  reconstructions. Figure 4b presents several conditional gen-
C. The state of the environment is comprised of the contents                 erations produced by our method.
of C as well as the current brush location lt . Each action
                                                                             Following (Sharma et al., 2017), we also train a “blind” ver-
at is a tuple of 8 discrete decisions (a1t , a2t , . . . , a8t ) (see
                                                                             sion of the agent, i.e., we do not feed intermediate canvas
Figure 3). The first two components are the control point pc
                                                                             states as an input to π. That means that the model cannot
and the end point lt+1 of the stroke, which is specified as a
                                                                             rely on reactive behaviour since it does not “see” the im-
quadratic Bézier curve:
                                                                             mediate consequences of its decisions. The training curve
                                                                             for this experiment is shown in Figure 8a (dotted blue line).
       p(τ ) = (1 − τ )2 lt + 2(1 − τ ) τ pc + τ 2 lt+1 ,             (7)    Although the agent does not reach the level of performance

## Page 6

Synthesizing Programs for Images using Reinforced Adversarial Learning




  0       Training frames    25 · 106         Final result               0       Training frames    25 · 106         Final result

               (a) MNIST unconditional generation                                    (a) Omniglot unconditional generation




                     (b) MNIST reconstruction                                              (b) Omniglot reconstruction

Figure 4. MNIST. (a) A SPIRAL agent is trained to draw MNIST           Figure 5. Omniglot. (a) A SPIRAL agent is trained to draw
digits via a sequence of strokes in the libmypaint environment.        MNIST digits via a sequence of strokes in the libmypaint
As training progresses, the quality of the generations increases.      environment. As training progresses, the quality of the genera-
The final samples capture the multi-modality of the dataset, varying   tions increase. The final samples capture the multi-modality of the
brush sizes and digit styles. (b) A conditional SPIRAL agent is        dataset, varying brush sizes and character styles. (b) A conditional
trained to reconstruct using the same action space. Reconstructions    SPIRAL agent is trained to reconstruct using the same action space.
(left) match ground-truth (right) accurately.                          Reconstructions (left) match ground-truth (right) accurately.


of the full model, it can still produce sensible reconstruc-           naı̈ve rewards like `2 do not result in sufficient exploration.
tions which suggests that our approach could be used in the
                                                                       Since O MNIGLOT contains a highly diverse set of symbols,
more general setting of program synthesis, where access to
                                                                       over the course of training our model could learn a general
intermediate states of the execution pipeline is not assumed.
                                                                       notion of image reproduction rather than simply memorizing
                                                                       dataset-specific strokes. In order to test this, we feed a
4.4. O MNIGLOT                                                         trained agent with previously unseen line drawings. The
In the previous section, we showed that our approach works             resulting reconstructions are shown in Figure 6. The agent
reasonably well for handwritten digits. In this series of              handles out-of-domain images well, although it is slightly
experiments, we test our agent in a similar but more chal-             better at reconstructing the O MNIGLOT test set.
lenging setting of handwritten characters. The difficulty of
the dataset manifests itself in lower quality of unconditional         4.5. C ELEBA
generations (Figure 5a). Note that this task appears to be
                                                                       Since the libmypaint environment is also capable of
hard for other neural network based approaches as well:
                                                                       producing complex color paintings, we explore this direc-
models that do produce good samples, such as (Rezende
                                                                       tion by training a conditional agent on the C ELEBA dataset.
et al., 2016), do not do so in a manner that mimics actual
                                                                       As in previous experiments, we use 20-step episodes, and
strokes.
                                                                       as before, the agent does not receive any intermediate re-
The conditional agent, on the other hand, managed to reach             wards. In addition to the reconstruction reward (either `2 or
convincing quality of reconstructions (Figure 5b). Unfortu-            discriminator-based), we put a penalty on the earth mover’s
nately, we could not make the `2 -based model work well in             distance between the color histograms of the model’s output
this setting (Figure 8a; dashed red line). This suggests not           and xtarget . We found this relatively task-agnostic penalty
only that discriminator rewards speed up learning, but also            to slightly improve the performance of the method, but we
that they allow successful training of agents in cases where           would like to stress that it is by no means necessary.

## Page 7

Synthesizing Programs for Images using Reinforced Adversarial Learning

    I NPUT      R ECONSTRUCTION    R ECONSTRUCTION        T RACE
  64 × 64          64 × 64           256 × 256         256 × 256




Figure 6. Image parsing using the SPIRAL agent trained on Om-
niglot. All images from test sets. Given a rastered input (a), the
agent produces a reconstruction (b) that closely matches the input.     Figure 7. C ELEBA reconstructions. The SPIRAL agent recon-
(c) Having access to the underlying strokes, we can render the          structs human faces in 20 strokes. Although blurry, the recon-
character at a higher resolution, or in a different stroke style. (d)   structions closely match the high-level structure of each image,
The agent effectively parses the input image into strokes. Each         for instance the background color, the position of the face and the
stroke is depicted in a separate color (we show average across 100      color of the person’s hair. In some cases, shadows around eyes and
samples).                                                               the nose are visible.


Given that we made no effort whatsoever to adapt the ac-                As shown in Figure 8b, the agent trained to directly min-
tion space for this domain, it is not surprising that it takes          imize `2 is unable to solve the task and has significantly
significantly more time to discover the policy that produces            higher pixel-wise error. In comparison, the discriminator-
images resembling the target (Figure 7). As in the O M -                based variant solves the task and produces near-perfect re-
NIGLOT experiment, the `2 -based agent demonstrates some                constructions on a holdout set (Figure 10).
improvement over the random policy but gets stuck and, as
a result, fails to learn sensible reconstructions (Figure 8b).          We note that our agent has to deal with a high-cardinality
                                                                        action space intractable for a brute-force search. Indeed,
Although blurry, the model’s reconstruction closely matches             the total number of possible execution traces is M N , where
the high-level structure of each image. For instance the                M = 4 · 162 · 3 · 43 · 3 is the total number of attribute settings
background color, the position of the face and the color of             for a single object (see Section 4.2 for details) and N = 20
the person’s hair. In some cases, shadows around eyes and               is the length of an episode.1 In order to demonstrate the com-
the nose are visible. However, we observe that our model                putational hardness of the task, we ran a general-purpose
tends to generate strokes in the first half of the episode that         Metropolis-Hastings inference algorithm on a set of 100
are fully occluded by strokes in the second half. We hy-                images. The algorithm samples an execution trace defining
pothesize that this phenomenon is a consequence of credit               attributes for a maximum of 20 primitives. These attributes
assignment being quite challenging in this task. One pos-               are treated as latent variables. During each time step of infer-
sible remedy is to provide the agent with a mid-episode                 ence, a block of attributes (including the presence/absence
reward for reproducing a blurred version of the target image.           flag) corresponding to a single object is flipped uniformly
We leave this prospect for future work.                                 within appropriate ranges. The resulting trace is rendered
                                                                        by the environement into an output sample which is then
4.6. M U J O C O S CENES                                                accepted or rejected using the Metropolis-Hastings update
                                                                        rule, with a Gaussian likelihood centered around the test
For the M U J O C O S CENES dataset, we use our agent to con-
                                                                        image and a fixed diagonal covariance of 0.25. As shown in
struct simple CAD programs that best explain input images.
                                                                        Figure 9, the MCMC search baseline was unable to solve
Here we are only considering the case of conditional gener-
                                                                        the task even after a large number of evaluations.
ation. Like before, the reward function for the generator can
be either the `2 score or the discriminator output. We did not
provide any auxiliary reward signals. The model is unrolled             5. Discussion
for 20 time steps, so it has the capacity to infer and represent
                                                                        Scaling visual program synthesis to real world and combina-
up to 20 objects and their attributes. As we mentioned in
                                                                        torial datasets has been a challenge. We have shown that it is
Section 4.2, the training data consists of scenes with at most
5 objects. The agent does not have this knowledge a priori                  1
                                                                              The actual number of scene configurations is smaller but still
and needs to learn to place the right number of primitives.             intractable.

## Page 8

Synthesizing Programs for Images using Reinforced Adversarial Learning

                     0.12                                     MNIST, `2                           0.4                                 C ELEBA, `2
                                                              MNIST, D                                                                C ELEBA, D
                      0.1                                     MNIST, D (blind)                                                        M U J O C O S CENES, `2
                                                              O MNIGLOT, `2                       0.3                                 M U J O C O S CENES, D



      `2 -distance                                                                 `2 -distance
                     0.08
                                                              O MNIGLOT, D
                     0.06                                                                         0.2
                     0.04
                                                                                                  0.1
                     0.02

                           0                                                                       0
                               0       0.5           1            1.5                                   0           0.5          1            1.5
                                             Training frames             ·10   8                                          Training frames              ·108
                                   (a) MNIST and O MNIGLOT                                                  (b) C ELEBA and M U J O C O S CENES

Figure 8. `2 -distance between reconstructions and ground truth images over the course of training. Across all datasets, we observe
that training using a discriminator leads to significantly lower `2 -distances, than when directly minimizing `2 . We also show in (a) that the
SPIRAL agent is capable of reconstructing even when it does not have access to the renderer in intermediate steps, however this does lead
to a small degradation in performance.


                                                              SPIRAL
                     0.1                                      Blocked MCMC



 `2 -distance   0.05


                      0
                           0       2,000     4,000    6,000      8,000
                                               Iterations

Figure 9. Blocked Metropolis-Hastings (MCMC) vs SPIRAL.
The M U J O C O S CENES dataset has a large combinatorial search
space. We ran a general-purpose MCMC algorithm with object
based blocked proposals and SPIRAL on 100 holdout images
during inference time. SPIRAL reliably processes every image                       Figure 10. 3D scene reconstructions. The SPIRAL agent is
in a single pass. We ran the MCMC algorithm for thousands of                       trained to reconstruct 3D scenes by emitting sequences of com-
evaluations but it was unable to solve the task.                                   mands for the MuJoCo environment. In each pair, the left image
                                                                                   corresponds to the model’s output while the right one is the target.
                                                                                   Our method is capable of acurately inferring the number of objects,
possible to train an adversarial generative agent employing                        their locations, sizes and colors.
black-box rendering simulators. Our results indicate that
using the Wasserstein discriminator’s output as a reward
function with asynchronous reinforcement learning can pro-                         parametrize 3D surfaces, planes and learned texture models
vide a scaling path for visual program synthesis. The current                      to invert richer visual scenes. On the reward side, using
exploration strategy used in the agent is entropy-based, but                       a joint image-action discriminator similar to BiGAN/ALI
future work should address this limitation by employing so-                        (Donahue et al., 2016; Dumoulin et al., 2016) (in this case,
phisticated search algorithms for policy improvement. For                          the policy can viewed as an encoder, while the renderer be-
instance, Monte Carlo Tree Search can be used, analogous                           comes a decoder) could result in a more meaningful learning
to AlphaGo Zero (Silver et al., 2017). General-purpose                             signal, since D will be forced to focus on the semantics of
inference algorithms could also be used for this purpose.                          the image.

Future work should explore different parameterizations of                          We hope that this paper provides an avenue to further explore
action spaces. For instance, the use of two arbitrary control                      inverse simulation and program synthesis on applications
points is perhaps not the best way to represent strokes, as it                     ranging from vision, graphics, speech, music and scientific
is hard to deal with straight lines. Actions could also directly                   simulators.

## Page 9

Synthesizing Programs for Images using Reinforced Adversarial Learning

Acknowledgements                                              Ha, David and Eck, Douglas. A neural representation of
                                                                sketch drawings. arXiv preprint arXiv:1704.03477, 2017.
We would like to thank Mike Chrzanowski, Michael Fig-
urnov, David Warde-Farley, Pushmeet Kohli, Sasha Vezh-        He, Kaiming, Zhang, Xiangyu, Ren, Shaoqing, and Sun,
nevets and Suman Ravuri for helping with the manuscript         Jian. Deep residual learning for image recognition. In
preparation as well as Sergey Bartunov, Ian Goodfellow,         CVPR, 2016.
Jacob Menick, Lasse Espeholt, Ivo Danihelka, Junyoung
Chung, Çağlar Gülçehre, Dzmitry Bahdanau and Koray        Hinton, Geoffrey E and Salakhutdinov, Ruslan R. Reducing
Kavukcuoglu for insightful discussions and support.             the dimensionality of data with neural networks. Science,
                                                                2006.
References                                                    Ho, Jonathan and Ermon, Stefano. Generative adversarial
Ackley, David H, Hinton, Geoffrey E, and Sejnowski, Ter-        imitation learning. In NIPS, 2016.
  rence J. A learning algorithm for boltzmann machines.
  In Readings in Computer Vision. Elsevier, 1987.             Hochreiter, Sepp and Schmidhuber, Jürgen. Long short-term
                                                                memory. Neural computation, 1997.
Donahue, Jeff, Krähenbühl, Philipp, and Darrell,
 Trevor. Adversarial feature learning. arXiv preprint         Isola, Phillip, Zhu, Jun-Yan, Zhou, Tinghui, and Efros,
  arXiv:1605.09782, 2016.                                       Alexei A. Image-to-image translation with conditional
                                                                 adversarial networks. In CVPR, 2017.
Dumoulin, Vincent, Belghazi, Ishmael, Poole, Ben, Lamb,
 Alex, Arjovsky, Martin, Mastropietro, Olivier, and           Jaderberg, Max, Dalibard, Valentin, Osindero, Simon, Czar-
  Courville, Aaron. Adversarially learned inference. arXiv      necki, Wojciech M., Donahue, Jeff, Razavi, Ali, Vinyals,
  preprint arXiv:1606.00704, 2016.                              Oriol, Green, Tim, Dunning, Iain, Simonyan, Karen, Fer-
                                                                nando, Chrisantha, and Kavukcuoglu, Koray. Popula-
Ellis, Kevin, Ritchie, Daniel, Solar-Lezama, Armando,           tion based training of neural networks. arXiv preprint
  and Tenenbaum, Joshua B. Learning to infer graph-             arXiv:1711.09846, 2017.
  ics programs from hand-drawn images. arXiv preprint
  arXiv:1707.09627, 2017.                                     Jampani, Varun, Nowozin, Sebastian, Loper, Matthew, and
                                                                Gehler, Peter V. The informed sampler: A discriminative
Eslami, SM Ali, Heess, Nicolas, Weber, Theophane, Tassa,        approach to bayesian inference in generative computer
  Yuval, Szepesvari, David, Kavukcuoglu, Koray, and Hin-        vision models. CVIU, 2015.
  ton, Geoffrey E. Attend, infer, repeat: Fast scene under-
  standing with generative models. In NIPS, 2016.             Kingma, Diederik P and Ba, Jimmy. Adam: A method for
                                                                stochastic optimization. arXiv preprint arXiv:1412.6980,
Espeholt, Lasse, Soyer, Hubert, Munos, Remi, Simonyan,          2014.
  Karen, Mnih, Volodymir, Ward, Tom, Doron, Yotam,
  Firoiu, Vlad, Harley, Tim, Dunning, Iain, Legg, Shane,      Kingma, Diederik P and Welling, Max. Auto-encoding
  and Kavukcuoglu, Koray. IMPALA: Scalable distributed          variational bayes. arXiv preprint arXiv:1312.6114, 2013.
  deep-rl with importance weighted actor-learner architec-
  tures. arXiv preprint arXiv:1802.01561, 2018.               Kulkarni, Tejas D, Kohli, Pushmeet, Tenenbaum, Joshua B,
                                                                and Mansinghka, Vikash. Picture: A probabilistic pro-
Ganin, Yaroslav and Lempitsky, Victor. Unsupervised do-         gramming language for scene perception. In CVPR,
  main adaptation by backpropagation. In ICML, 2015.            2015a.

Goodfellow, Ian, Pouget-Abadie, Jean, Mirza, Mehdi, Xu,       Kulkarni, Tejas D, Whitney, William F, Kohli, Pushmeet,
  Bing, Warde-Farley, David, Ozair, Sherjil, Courville,         and Tenenbaum, Josh. Deep convolutional inverse graph-
 Aaron, and Bengio, Yoshua. Generative adversarial nets.        ics network. In NIPS, 2015b.
  In NIPS, 2014.
                                                              Lake, Brenden M, Salakhutdinov, Ruslan, and Tenenbaum,
Gregor, Karol, Danihelka, Ivo, Graves, Alex, Rezende,           Joshua B. Human-level concept learning through proba-
  Danilo, and Wierstra, Daan. Draw: A recurrent neural          bilistic program induction. Science, 2015.
  network for image generation. In ICML, 2015.
                                                              Lake, Brenden M, Ullman, Tomer D, Tenenbaum, Joshua B,
Gulrajani, Ishaan, Ahmed, Faruk, Arjovsky, Martin, Du-          and Gershman, Samuel J. Building machines that learn
  moulin, Vincent, and Courville, Aaron C. Improved             and think like people. Behavioral and Brain Sciences, 40,
  training of wasserstein gans. In NIPS, 2017.                  2017.

## Page 10

Synthesizing Programs for Images using Reinforced Adversarial Learning

LeCun, Yann, Bottou, Léon, Bengio, Yoshua, and Haffner,       Rezende, Danilo, Danihelka, Ivo, Gregor, Karol, Wierstra,
  Patrick. Gradient-based learning applied to document           Daan, et al. One-shot generalization in deep generative
  recognition. Proceedings of the IEEE, 86(11), 1998.            models. In ICML, 2016.

LeCun, Yann, Bengio, Yoshua, and Hinton, Geoffrey. Deep        Sharma, Gopal, Goyal, Rishabh, Liu, Difan, Kalogerakis,
  learning. Nature, 2015.                                        Evangelos, and Maji, Subhransu. CSGNet: Neural shape
                                                                 parser for constructive solid geometry. arXiv preprint
libmypaint contributors. libmypaint. https://github.             arXiv:1712.08290, 2017.
   com/mypaint/libmypaint, 2018.
                                                               Silver, David, Schrittwieser, Julian, Simonyan, Karen,
Liu, Ziwei, Luo, Ping, Wang, Xiaogang, and Tang, Xiaoou.         Antonoglou, Ioannis, Huang, Aja, Guez, Arthur, Hubert,
  Deep learning face attributes in the wild. In ICCV, 2015.      Thomas, Baker, Lucas, Lai, Matthew, Bolton, Adrian,
                                                                  et al. Mastering the game of go without human knowl-
Loper, Matthew M and Black, Michael J. Opendr: An                 edge. Nature, 2017.
  approximate differentiable renderer. In ECCV, 2014.
                                                               Sutskever, Ilya, Vinyals, Oriol, and Le, Quoc V. Sequence to
Mansinghka, Vikash K, Kulkarni, Tejas D, Perov, Yura N,          sequence learning with neural networks. In NIPS, 2014.
 and Tenenbaum, Josh. Approximate bayesian image in-
 terpretation using generative probabilistic graphics pro-     Todorov, Emanuel, Erez, Tom, and Tassa, Yuval. Mujoco: A
 grams. In NIPS, 2013.                                           physics engine for model-based control. In IROS, 2012.

Merel, Josh, Tassa, Yuval, Srinivasan, Sriram, Lemmon, Jay,    Tung, Hsiao-Yu Fish, Harley, Adam W, Seto, William, and
 Wang, Ziyu, Wayne, Greg, and Heess, Nicolas. Learn-             Fragkiadaki, Katerina. Adversarial inverse graphics net-
 ing human behaviors from motion capture by adversarial          works: Learning 2d-to-3d lifting and image-to-image
 imitation. arXiv preprint arXiv:1707.02201, 2017.               translation from unpaired supervision. In ICCV, 2017.

Mirza, Mehdi and Osindero, Simon. Conditional generative       Villani, Cédric. Optimal transport: old and new. Springer
 adversarial nets. arXiv preprint arXiv:1411.1784, 2014.         Science & Business Media, 2008.

Mnih, Volodymyr, Badia, Adria Puigdomenech, Mirza,             Williams, Ronald J. Simple statistical gradient-following
 Mehdi, Graves, Alex, Lillicrap, Timothy, Harley, Tim,          algorithms for connectionist reinforcement learning. In
 Silver, David, and Kavukcuoglu, Koray. Asynchronous            Reinforcement Learning. Springer, 1992.
 methods for deep reinforcement learning. In ICML, 2016.       Wu, Jiajun, Lu, Erika, Kohli, Pushmeet, Freeman, Bill, and
Nair, Vinod and Hinton, Geoffrey E. Inferring motor pro-        Tenenbaum, Josh. Learning to see physics via visual
  grams from images of handwritten digits. In NIPS, 2006.       de-animation. In NIPS, 2017a.

Nair, Vinod, Susskind, Josh, and Hinton, Geoffrey E.           Wu, Jiajun, Tenenbaum, Joshua B, and Kohli, Pushmeet.
  Analysis-by-synthesis by learning to invert generative        Neural scene de-rendering. In CVPR, 2017b.
  black boxes. In ICANN, 2008.                                 Xie, Ning, Hachiya, Hirotaka, and Sugiyama, Masashi.
                                                                 Artist agent: A reinforcement learning approach to auto-
Oord, Aaron van den, Kalchbrenner, Nal, and Kavukcuoglu,
                                                                 matic stroke generation in oriental ink painting. IEICE
  Koray. Pixel recurrent neural networks. In ICML, 2016.
                                                                 Transactions on Information and Systems, 2013.
Paysan, Pascal, Knothe, Reinhard, Amberg, Brian, Romd-
                                                               Zhu, Jun-Yan, Park, Taesung, Isola, Phillip, and Efros,
  hani, Sami, and Vetter, Thomas. A 3d face model for
                                                                 Alexei A. Unpaired image-to-image translation using
  pose and illumination invariant face recognition. In AVSS,
                                                                 cycle-consistent adversarial networks. In CVPR, 2017.
  2009.

Radford, Alec, Metz, Luke, and Chintala, Soumith. Un-
  supervised representation learning with deep convolu-
  tional generative adversarial networks. arXiv preprint
  arXiv:1511.06434, 2015.

Reed, Scott, Oord, Aäron, Kalchbrenner, Nal, Colmenarejo,
  Sergio Gómez, Wang, Ziyu, Chen, Yutian, Belov, Dan,
  and Freitas, Nando. Parallel multiscale autoregressive
  density estimation. In ICML, 2017.

## Page 11

Synthesizing Programs for Images using Reinforced Adversarial Learning

A. Optimal D for Conditional Generation                           not optimize the exact dual formulation of the Wasserstein
                                                                  distance and, on top of that, use stochastic gradient descent
It turns out that in the case of conditional generation (i.e.,    methods which we do not run until convergence. A toy
pd is a Dirac δ-function), we can derive an explicit form of      example illustrating that difference is presented in Figure 11.
the optimal (non-parametric) discriminator D. Indeed, (1)
corresponds to the dual representation of the Wasserstein-1
metric (Villani, 2008). The primal form of that metric is         B. Network Architectures
defined as                                                        The policy network (shown in Figure 12) takes the observa-
                                                                  tion (i.e., the current state of the canvas Ct ) and conditions
                               Z
    W1 (pg , pd ) =     inf       kx − yk2 dγ(x, y) , (8)         it on a tuple corresponding to the last performed action at .
                   γ∈Γ(pg ,pd )
                                                                  The resulting features are then downsampled to a lower-
where Γ(pg , pd ) is a set of all couplings between pg and pd .   dimensional spatial resolution by means of strided convo-
Taking into account that the data distribution is a point mass,   lutions and passed through a stack of ResNet blocks (He
we can simplify (8):                                              et al., 2016) followed by a fully-connected layer. This yields
                                                                  an embedding which we feed into an LSTM (Hochreiter &
           W1 (pg , pd ) = Ex∼pg kx − xtarget k2 .         (9)    Schmidhuber, 1997). The LSTM produces a hidden vec-
                                                                  tor z0 serving as a seed for the action sampling procedure
The expression above gives the optimal value for LD in (1).       described below.
Therefore D(x) = kx − xtarget k2 is a solution of (1):
                                                                  In order to obtain at+1 , we employ an autoregressive de-
    LD (kx − xtarget k2 ) = − kxtarget − xtarget k2               coder depicted in Figure 13. Each component ait+1 is sam-
                                                                  pled from a categorical distribution whose parameters are
                             + Ex∼pg kx − xtarget k2      (10)
                                                                  computed as a function of zi . We use two kinds of functions
                             + 0,                                 depending on whether ait+1 corresponds to a scalar (e.g.,
                                                                  brush size) or to a spatial location (e.g., a control point of
where the last term (R) is zero since the Euclidean distance
                                                                  a Bézier curve). In the scalar case, zi is transformed by a
belongs to the set of 1-Lipschitz functions.
                                                                  fully-connected layer, otherwise we process it using several
This result suggests that for inverse graphics, in (4), one may   ResNet blocks followed by a series of transpose convolu-
use a fixed image distance (like the Euclidean distance `2 )      tions and a final convolution. After ait+1 is sampled, we
instead of a parametric function optimized via the WGAN           obtain an updated hidden vector zi+1 by embedding ait+1
objective. Note, however, that `2 is not a unique solution to     into a 16-dimensional code and combining it with zi . The
(1). Consider, for example, the case where the model distri-      procedure is repeated until the entire action tuple has been
bution is also a Dirac delta centered at xg . The Wasserstein     generated.
distance is equal to d = kxg − xtarget k2 . In order to achieve
                                                                  For the discriminator network, we use a conventional archi-
that value in (1), we could take any D such that ∀ α ∈ [0, 1]
                                                                  tecture similar to DCGAN (Radford et al., 2015).
            D (α xg + (1 − α) xtarget ) = α · d ,         (11)
                                                                  C. Training Details
and Lip(D) ≤ 1. One example of such function would be
a hyperplane H containing the segment (11). Let us now            Following standard practice in the GAN literature, we op-
consider a set of points                                          timize the discriminator objective using Adam (Kingma &
                                                                  Ba, 2014) with a learning rate of 10−4 and β1 set to 0.5.
                                                   (12)           For generator training, we employ population-based explo-
         
    V = x | kx − xg k2 < ε, kx − xtarget k2 = d
                                                                  ration of hyperparameters (PBT) (Jaderberg et al., 2017)
in an ε-vicinity of xg . By definition, kx − xtarget k2 is con-   to find values for the entropy loss coefficient and learning
stant for any x ∈ V . That means that `2 expresses no             rate of the policy learner. A population contains 12 training
preference over points that are equidistant from xtarget even     instances with each instance running 64 CPU actor jobs
though some of them may be semantically closer to xtarget .       and 2 GPU jobs (1 for the policy learner and 1 for the dis-
This property may significantly slow down learning if we          criminator learner). We assume that discriminator scores
are relying on `2 (or similar distance) as our training signal.   are compatible across different instances and use them as a
Functions like H, on the other hand, have non-zero slope          measure of fitness in the exploitation phase of PBT.
in V and therefore can potentially shift the search towards
more promising subspaces.                                         The batch size is set to 64 on both the policy learner and dis-
                                                                  criminator learner. The generated data is sampled uniformly
One other reason why discriminator training is different          from a replay buffer with a capacity of 20 batches.
from using a fixed image distance is that in practice, we do

## Page 12

Synthesizing Programs for Images using Reinforced Adversarial Learning




                             ···

                 Input images (the set of x)




                            xtarget


                           (a) Data.                                 (b) `2 -distance to xtarget .                 (c) D(x, xtarget ).

Figure 11. A toy experiment illustrating the difference between `2 and discriminator training in practice. (a) We collect a dataset of
images with a single solid circle in all possible locations (top) and pick one of them as a target image (bottom). (b) The `2 -distance (in the
pixel space) from the input images to the target as a function of the circle location; the surface is flat around the borders since the circles
do not overlap. (c) We train a discriminative model D that takes a pair of images and tells whether they match or not; just like `2 , the
resulting function has a pit centered at the target location, but unlike (b), the surface now has better behaved gradients.


                                                                                                                   zi
                                                                                                                 [256]
                       Ct                           at
                    [64,64,3]                       [1]                                              scalar                  location

                                                                                                       FC                    Reshape
                                                                                                      [N]                    [4,4,16]
                  Conv 5x5                           MLP
                 [64,64,32]                         [16]

                                                                                                                           ResBlock 3x3
                                                                                                                                            ×8
                                                                                                                             [8,8,32]
                     Add                          Concat+FC
                 [64,64,32]                         [32]

                                                                                                                            Deconv 4x4
                                                                                                                            (stride=2)     ×2
                                  Conv 4x4                                                                                 [·*2,·*2,32]
                       3×        (stride=2)
                                [·/2,·/2,32]

                                                                                                                             Conv 3x3
                                                                                                                            [32,32,1]
                              ResBlock 3x3
                      8×
                                [8,8,32]

                                                                                                                             Reshape
                                                                                                                             [32*32]
                                Flatten+FC
                                  [256]

                                                                                                                Sample                    ait+1
                                                                                                                 [1]                       [1]
                                   LSTM
       Last state                                             Next state
                                   [256]

                                                                                                                 MLP
                                                                                                                 [16]
                                  Decoder
                                (see Figure 13)

                                                                                                               Concat+FC
                                                                                                                 [256]
                                      at+1
                                       [1]

                                                                                                                 zi+1
                                                                                                                 [256]
Figure 12. The architecture of the policy network for a single
step. FC refers to a fully-connected layer, MLP is a multilayer
perceptron, Conv is a convolutional layer and ResBlock is a                           Figure 13. The architecture of the autoregressive decoder for
residual block. We give the dimensions of the output tensors in the                   sampling an element ait+1 of the action tuple. The initial hid-
square brackets. ReLU activations between the layers have been                        den vector z0 is provided by an upstream LSTM. Depending on
omitted for brevity.                                                                  the type of the subaction to be sampled, we use either the scalar
                                                                                      or the location branch of the diagram.
