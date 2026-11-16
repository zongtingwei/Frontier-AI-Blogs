# Robust Imitation of Diverse Behaviors

Source: https://arxiv.org/pdf/1707.02747

## Page 1

Robust Imitation of Diverse Behaviors


                                                  Ziyu Wang∗, Josh Merel∗ , Scott Reed, Greg Wayne, Nando de Freitas, Nicolas Heess
                                                                                      DeepMind
                                                     ziyu,jsmerel,reedscot,gregwayne,nandodefreitas,heess@google.com




arXiv:1707.02747v2 [cs.LG] 14 Jul 2017
                                                                                          Abstract
                                                      Deep generative models have recently shown great promise in imitation learning
                                                      for motor control. Given enough data, even supervised approaches can do one-shot
                                                      imitation learning; however, they are vulnerable to cascading failures when the
                                                      agent trajectory diverges from the demonstrations. Compared to purely supervised
                                                      methods, Generative Adversarial Imitation Learning (GAIL) can learn more robust
                                                      controllers from fewer demonstrations, but is inherently mode-seeking and more
                                                      difficult to train. In this paper, we show how to combine the favourable aspects
                                                      of these two approaches. The base of our model is a new type of variational
                                                      autoencoder on demonstration trajectories that learns semantic policy embeddings.
                                                      We show that these embeddings can be learned on a 9 DoF Jaco robot arm in
                                                      reaching tasks, and then smoothly interpolated with a resulting smooth interpolation
                                                      of reaching behavior. Leveraging these policy representations, we develop a new
                                                      version of GAIL that (1) is much more robust than the purely-supervised controller,
                                                      especially with few demonstrations, and (2) avoids mode collapse, capturing many
                                                      diverse behaviors when GAIL on its own does not. We demonstrate our approach
                                                      on learning diverse gaits from demonstration on a 2D biped and a 62 DoF 3D
                                                      humanoid in the MuJoCo physics environment.


                                         1       Introduction
                                         Building versatile embodied agents, both in the form of real robots and animated avatars, capable
                                         of a wide and diverse set of behaviors is one of the long-standing challenges of AI. State-of-the-art
                                         robots cannot compete with the effortless variety and adaptive flexibility of motor behaviors produced
                                         by toddlers. Towards addressing this challenge, in this work we combine several deep generative
                                         approaches to imitation learning in a way that accentuates their individual strengths and addresses
                                         their limitations. The end product of this is a robust neural network policy that can imitate a large and
                                         diverse set of behaviors using few training demonstrations.
                                         We first introduce a variational autoencoder (VAE) [15, 26] for supervised imitation, consisting of a
                                         bi-directional LSTM [13, 31, 9] encoder mapping demonstration sequences to embedding vectors,
                                         and two decoders. The first decoder is a multi-layer perceptron (MLP) policy mapping a trajectory
                                         embedding and the current state to a continuous action vector. The second is a dynamics model
                                         mapping the embedding and previous state to the present state, while modelling correlations among
                                         states with a WaveNet [38]. Experiments with a 9 DoF Jaco robot arm and a 9 DoF 2D biped walker,
                                         implemented in the MuJoCo physics engine [37], show that the VAE learns a structured semantic
                                         embedding space, which allows for smooth policy interpolation.
                                         While supervised policies that condition on demonstrations (such as our VAE or the recent approach
                                         of Duan et al. [6]) are powerful models for one-shot imitation, they require large training datasets in
                                         order to work for non-trivial tasks. They also tend to be brittle and fail when the agent diverges too
                                         much from the demonstration trajectories. These limitations of supervised learning for imitation, also
                                         known as behavioral cloning (BC) [24], are well known [27, 28].
                                             ∗
                                                 Joint First authors.

## Page 2

Recently, Ho and Ermon [12] showed a way to overcome the brittleness of supervised imitation using
another type of deep generative model called Generative Adversarial Networks (GANs) [8]. Their
technique, called Generative Adversarial Imitation Learning (GAIL) uses reinforcement learning,
allowing the agent to interact with the environment during training. GAIL allows one to learn more
robust policies with fewer demonstrations, but adversarial training introduces another difficulty called
mode collapse [7]. This refers to the tendency of adversarial generative models to cover only a subset
of modes of a probability distribution, resulting in a failure to produce adequately diverse samples.
This will cause the learned policy to capture only a subset of control behaviors (which can be viewed
as modes of a distribution), rather than allocating capacity to cover all modes.
Roughly speaking, VAEs can model diverse behaviors without dropping modes, but do not learn
robust policies, while GANs give us robust policies but insufficiently diverse behaviors. In section
3, we show how to engineer an objective function that takes advantage of both GANs and VAEs to
obtain robust policies capturing diverse behaviors. In section 4, we show that our combined approach
enables us to learn diverse behaviors for a 9 DoF 2D biped and a 62 DoF humanoid, where the VAE
policy alone is brittle and GAIL alone does not capture all of the diverse behaviors.

2   Background and Related Work
We begin our brief review with generative models. One P    canonical way of training generative
models is to maximize the likelihood of the data: max i log pθ (xi ). This is equivalent to
minimizing the Kullback-Leibler divergence between the distribution of the data and the model:
DKL (pdata (·)||pθ (·)). For highly-expressive generative models, however, optimizing the log-
likelihood is often intractable.
One class of highly-expressive yet tractable
                                    P         models are the auto-regressive models which decompose
the log likelihood as log p(x) =       i log p θ (xi |x<i ). Auto-regressive models have been highly
effective in both image and audio generation [39, 38].
Instead of optimizing the log-likelihood directly, one can introduce a parametric inference model
over the latent variables, qφ (z|x), and optimize a lower bound of the log-likelihood:
                  Eqφ (z|xi ) [log pθ (xi |z)] − DKL (qφ (z|xi )||p(z)) ≤ log p(x).              (1)
For continuous latent variables, this bound can be optimized efficiently via the re-parameterization
trick [15, 26]. This class of models are often referred to as VAEs.
GANs, introduced by Goodfellow et al. [8], have become very popular. GANs use two networks:
a generator G and a discriminator D. The generator attempts to generate samples that are indistin-
guishable from real data. The job of the discriminator is then to tell apart the data and the samples,
predicting 1 with high probability if the sample is real and 0 otherwise. More precisely, GANs
optimize the following objective function
                  min max Epdata (x) [log D(x)] + Ep(z) [log(1 − D(G(z))] .                       (2)
                    G     D
Auto-regressive models, VAEs and GANs are all highly effective generative models, but have different
trade-offs. GANs were noted for their ability to produce sharp image samples, unlike the blurrier
samples from contemporary VAE models [8]. However, unlike VAEs and autoregressive models
trained via maximum likelihood, they suffer from the mode collapse problem [7]. Recent work has
focused on alleviating mode collapse in image modeling [2, 4, 19, 25, 41, 11], but so far these have
not been demonstrated in the control domain. Like GANs, autoregressive models produce sharp and
at times realistic image samples [39], but they tend to be slow to sample from and unlike VAEs do
not immediately provide a latent vector representation of the data. This is why we used VAEs to learn
representations of demonstration trajectories.
We turn our attention to imitation. Imitation is the problem of learning a control policy that mimics a
behavior provided via a demonstration. It is natural to view imitation learning from the perspective
of generative modeling. However, unlike in image and audio modeling, in imitation the generation
process is constrained by the environment and the agent’s actions, with observations becoming
accessible through interaction. Imitation learning brings its own unique challenges.
In this paper, we assume that we have been provided with demonstrations {τi }i where the i-th
trajectory of state-action pairs is τi = {xi1 , ai1 , · · · , xiTi , aiTi }. These trajectories may have been
produced by either an artificial or natural agent.


                                                     2

## Page 3

As in generative modeling, we can easily apply maximum likelihood to imitation learning. For
instance, if the dynamics are tractable, we can maximize the likelihood of the states directly:
      P PTi
maxθ i t=1       log p(xit+1 |xit , πθ (xit )). If a model of the dynamics is unavailable, we can instead
                                                      P PTi
maximize the likelihood of the actions: maxθ i t=1              log πθ (ait |xit ). The latter approach is what
we referred to as behavioral cloning (BC) in the introduction.
When demonstrations are plentiful, BC is effective [24, 29, 6]. Without abundant data, BC is known
to be inadequate [27, 28, 12]. The inefficiencies of BC stem from the sequential nature of the problem.
When using BC, even the slightest errors in mimicking the demonstration behavior can quickly
accumulate as the policy is unrolled. A good policy should correct for mistakes made previously, but
for BC to achieve this, the corrective behaviors have to appear frequently in the training data.
GAIL [12] avoids some of the pitfalls of BC by allowing the agent to interact with the environment and
learn from these interactions. It constructs a reward function using GANs to measure the similarity
between the policy-generated trajectories and the expert trajectories. As in GANs, GAIL adopts the
following objective function
                       min max EπE [log Dψ (x, a)] + Eπθ [log(1 − Dψ (x, a))] ,                            (3)
                        θ    ψ

where πE denotes the expert policy that generated the demonstration trajectories.
To avoid differentiating through the system dynamics, policy gradient algorithms are used to train
the policy by maximizing the discounted sum of rewards rψ (xt , at ) = − log(1 − Dψ (xt , at )).
Maximizing this reward, which may differ from the expert reward, drives πθ to expert-like regions
of the state-action space. In practice, trust region policy optimization (TRPO) is used to stabilize
the learning process [30]. GAIL has become a popular choice for imitation learning [16] and there
already exist model-based [3] and third-person [35] extensions. Two recent GAIL-based approaches
[17, 10] introduce additional reward signals that encourage the policy to make use of latent variables
which would correspond to different types of demonstrations after training. These approaches are
complementary to ours. Neither paper, however, demonstrates the ability to do one-shot imitation.
The literature on imitation including BC, apprenticeship learning and inverse reinforcement learning
is vast. We cannot cover this literature at the level of detail it deserves, and instead refer readers to
recent authoritative surveys on the topic [5, 1, 14]. Inspired by recent works, including [12, 35, 6],
we focus on taking advantage of the dramatic recent advances in deep generative modelling to learn
high-dimensional policies capable of learning a diverse set of behaviors from few demonstrations.
In graphics, a significant effort has been devoted to the design physics controllers that take advantage
of motion capture data, or key-frames and other inputs provided by animators [32, 34, 42, 22]. Yet,
as pointed out in a recent hierarchical control paper [23], the design of such controllers often requires
significant human insight. Our focus is on flexible, general imitation methods.

3     A Generative Modeling Approach to Imitating Diverse Behaviors
3.1   Behavioral cloning with variational autoencoders suited for control

In this section, we follow a similar approach to Duan et al. [6], but opt for stochastic VAEs as having
a distribution qφ (z|x1:T ) to better regularize the latent space.
In our VAE, an encoder maps a demonstration sequence to an embedding vector z. Given z, we
decode both the state and action trajectories as shown in Figure 1. To train the model, we minimize
the following loss:
                                 "T                                            #
                                  X i

                                      log πα (at |xt , z)+log pw (xt+1 |xt , z) +DKL qφ (z|xi1:Ti )||p(z)
                                               i i                 i     i
                                                                                                         
L(α, w, φ; τi ) = −Eqφ (z|xi1:T )
                               i
                                   t=1
Our encoder q uses a bi-directional LSTM. To produce the final embedding, it calculates the average
of all the outputs of the second layer of this LSTM before applying a final linear transformation to
generate the mean and standard deviation of an Gaussian. We take one sample from this Gaussian as
our demonstration encoding.
The action decoder is an MLP that maps both the state and the embedding to the parameters of
a Gaussian. The state decoder is similar to a conditional WaveNet model [38]. In particular, it


                                                      3

## Page 4

Autoregressive state model
                                                   Action decoder              (given ,         )
   Demonstration state encoder




                        ...                        State decoder

                        ...

                        ...

Figure 1: Schematic of the encoder decoder architecture. L EFT: Bidirectional LSTM on demonstra-
tion states, followed by action and state decoders at each time step. R IGHT: State decoder model
within a single time step, that is autoregressive over the state dimensions.


conditions on the embedding z and previous state xt−1 to generate the vector xt autoregressively.
That is, the autoregression is over the components of the vector xt . Wavenet lessens the load of the
encoder which no longer has to carry information that can be captured by modeling auto-correlations
between components of the state vector . Finally, instead of a Softmax, we use a mixture of Gaussians
as the output of the WaveNet.

3.2   Diverse generative adversarial imitation learning

As pointed out earlier, it is hard for BC policies to mimic experts under environmental perturbations.
Our solution to obtain more robust policies from few demonstrations, which are also capable of
diverse behaviors, is to build on GAIL. Specifically, to enable GAIL to produce diverse solutions,
we condition the discriminator on the embeddings generated by the VAE encoder and integrate out
the GAIL objective with respect to the variational posterior qφ (z|x1:T ). Specifically, we train the
discriminator by optimizing the following objective
                    (               "     Ti
                                                                                             #)
                                      1 X             i i
       max Eτi ∼πE Eq(z|xi1:T )              log Dψ (xt , at |z) + Eπθ [log(1 − Dψ (x, a|z))]  .   (4)
         ψ                       i    Ti t=1

A related work [20] introduces a conditional GAIL objective to learn controllers for multiple behaviors
from state trajectories, but the discriminator conditions on an annotated class label, as in conditional
GANs [21].
We condition on unlabeled trajectories, which have been passed through a powerful encoder, and
hence our approach is capable of one-shot imitation learning. Moreover, the VAE encoder enables us
to obtain a continuous latent embedding space where interpolation is possible, as shown in Figure 3.
                                                                                         t
Since our discriminator is conditional, the reward function is also conditional: rψ        (xt , at |z) =
− log(1 − Dψ (xt , at |z)). We also clip the reward so that it is upper-bounded. Conditioning on z
allows us to generate an infinite number of reward functions each of them tailored to imitating a
different trajectory. Policy gradients, though mode seeking, will not cause collapse into one particular
mode due to the diversity of reward functions.
To better motivate our objective, let us temporarily leave the context of imitation learning and consider
the following alternative value function for training GANs
                          Z         Z                        Z                               
   min max V (G, D) = p(y) q(z|y) log D(y|z) + G(ŷ|z) log(1 − D(ŷ|z))dŷ dydz.
      G   D                   y       z                        ŷ
This function is a simplification of our objective function. Furthermore, it satisfies the following
property.
Lemma 1. Assuming that q computes the true posterior distribution that is q(z|y) = p(y|z)p(z)
                                                                                      p(y)    , then
              Z       Z                          Z                               
   V (G, D) = p(z)         p(y|z) log D(y|z)dy + G(ŷ|z) log(1 − D(ŷ|z))dŷ dz.
                    z             y                       x̂


                                                   4

## Page 5

Algorithm 1 Diverse generative adversarial imitation learning.
    INPUT: Demonstration trajectories {τi }i and VAE encoder q.
    repeat
      for j ∈ {1, · · · , n} do
         Sample trajectory τj from the demonstration set and sample zj ∼ q(·|xj1:Tj ).
         Run policy πθ (·|zj ) to obtain the trajectory τbj .
      end for
      Update policy parameters via TRPO with rewards rtj (xjt , ajt |zj ) = − log(1 − Dψ (xjt , ajt |zj )).
      Update discriminator parameters from ψi to ψi+1 with gradient:
                                                                                                 
                             n       Tj                                 T
                                                                        bj
                          1       1                                  1
                       X            X                                  X                               
                                                    j  j                                j    j
                ∇ψ                      log Dψ (xt , at |zj ) +         log(1 − Dψ (b    at |zj ))
                                                                                       xt , b
                      n          Tj                                Tbj                                 
                          j=1        t=1                               t=1

    until Max iteration or time reached.


If we further assume an optimal discriminator [8], the cost optimized by the generator then becomes
                               Z
                    C(G) = 2 p(z)JSD [p( · |z) || G( · |z)] dz − log 4,                          (5)
                                       z
where JSD stands for the Jensen-Shannon divergence. We know that GANs approximately optimize
this divergence, and it is well documented that optimizing it leads to mode seeking behavior [36].
The objective defined in (5) alleviates this problem. Consider an example where p(x) is a mixture
of Gaussians and p(z) describes the distribution over the mixture components. In this case, the
conditional distribution p(x|z) is not multi-modal, and therefore minimizing the Jensen-Shannon
divergence is no longer problematic. In general, if the latent variable z removes most of the ambiguity,
we can expect the conditional distributions to be close to uni-modal and therefore our generators to
be non-degenerate. In light of this analysis, we would like q to be as close to the posterior as possible
and hence our choice of training q with VAEs.
We now turn our attention to some algorithmic considerations. We can use the VAE policy πα (at |xt , z)
to accelerate the training of πθ (at |xt , z). One possible route is to initialize the weights θ to α.
However, before the policy behaves reasonably, the noise injected into the policy for exploration
(when using stochastic policy gradients) can cause poor initial performance. Instead, we fix α and
structure the conditional policy as follows
                             πθ ( · |x, z) = N ( · |µθ (x, z) + µα (x, z), σθ (x, z)) ,
where µα is the mean of the VAE policy. Finally, the policy parameterized by θ is optimized with
TRPO [30] while holding parameters α fixed, as shown in Algorithm 1.

4     Experiments
The primary focus of our experimental evaluation is to demonstrate that the architecture allows
learning of robust controllers capable of producing the full spectrum of demonstration behaviors for
a diverse range of challenging control problems. We consider three bodies: a 9 DoF robotic arm,
a 9 DoF planar walker, and a 62 DoF complex humanoid (56-actuated joint angles, and a freely
translating and rotating 3d root joint). While for the reaching task BC is sufficient to obtain a working
controller, for the other two problems our full learning procedure is critical.
We analyze the resulting embedding spaces and demonstrate that they exhibit rich and sensible
structure that an be exploited for control. Finally, we show that the encoder can be used to capture
the gist of novel demonstration trajectories which can then be reproduced by the controller.
All experiments are conducted with the MuJoCo physics engine [37]. For details of the simulation
and the experimental setup please see appendix.
4.1 Robotic arm reaching
We first demonstrate the effectiveness of our VAE architecture and investigate the nature of the
learned embedding space on a reaching task with a simulated Jaco arm. The physical Jaco is a
robotics arm developed by Kinova Robotics.


                                                          5

## Page 6

Policy                                      Interpolated policies                                                    Policy
                 1                                                                                                                    2




 Time




Figure 3: Interpolation in the latent space for the Jaco arm. Each column shows three frames of a
target-reach trajectory (time increases across rows). The left and right most columns correspond to the
demonstration trajectories in between which we interpolate. Intermediate columns show trajectories
generated by our VAE policy conditioned on embeddings which are convex combinations of the
embeddings of the demonstration trajectories. Interpolating in the latent space indeed correspond to
interpolation in the physical dimensions.


To obtain demonstrations, we trained 60 independent policies to reach to random target locations2 in
the workspace starting from the same initial configuration. We generated 30 trajectories from each of
the first 50 policies. These serve as training data for the VAE model (1500 training trajectories in
total). The remaining 10 policies were used to generate test data.
The reaching task is relatively simple, so with this amount
of data the VAE policy is fairly robust. After training,                                                                                         0.5
                                                                                                                                                 0.4
the VAE encodes and reproduces the demonstrations as
                                                                                                                                                 0.3
shown in Figure 2. Representative examples can be found
                                                                                                                                                0.2
in the video in the supplemental material.
                                                                                                                                                0.1
To further investigate the nature of the embedding space                                                                                        0.0

we encode two trajectories. Next, we construct the em-                                                                                    0.4
                                                                                                                                    0.2
beddings of interpolating policies by taking convex com-                            0.4                                       0.0
                                                                                          0.2                           0.2
                                                                                                0.0
binations of the embedding vectors of the two trajectories.                                           0.2         0.4
                                                                                                            0.4
We condition the VAE policy on these interpolating em-
beddings and execute it. The results of this experiment                      Figure 2: Trajectories for the Jaco arm’s
are illustrated with a representative pair in Figure 3. We                   end-effector on test set demonstrations.
observe that interpolating in the latent space indeed cor-                   The trajectories produced by the VAE pol-
responds to interpolation in task (trajectory endpoint)                      icy and corresponding demonstration are
space, highlighting the semantic meaningfulness of the                       plotted with the same color, illustrating
discovered latent space.                                                     that the policy can imitate well.
4.2 2D Walker
We found reaching behavior to be relatively easy to imitate, presumably because it does not involve
much physical contact. As a more challenging test we consider bipedal locomotion. We train 60
neural network policies for a 2d walker to serve as demonstrations3 . These policies are each trained
to move at different speeds both forward and backward depending on a label provided as additional
input to the policy. Target speeds for training were chosen from a set of four different speeds (m/s):
-1, 0, 1, 3. For the distribution of speeds that the trained policies actually achieve see Figure 4, top
right). Besides the target speed the reward function imposes few constraints on the behavior. The
resulting policies thus form a diverse set with several rather idiosyncratic movement styles. While for
most purposes this diversity is undesirable, for the present experiment we consider it a feature.
        2
            See appendix for details
        3
            See section A.2 in the appendix for details.


                                                                 6

## Page 7

21.21%       Speed Distribution of the Demonstration
                                                                                      18.18%

                                                                                      15.15%




                                                                         Percentage
                                                                                      12.12%

                                                                                       9.09%

                                                                                       6.06%

                                                                                       3.03%

                                                                                       0.00%
                                                                                                      4          2          0         2          4
                                                                                                                          Speed
                                                                                      68.18%       Speed Difference from the Demonstration
                                                                                      60.61%
                                                                                                                                  With Fine Tuning
                                                                                                                                  Without Fine Tuning
                                                                                      53.03%

                                                                                      45.45%



                                                                         Percentage
                                                                                      37.88%

                                                                                      30.30%

                                                                                      22.73%

                                                                                      15.15%

                                                                                       7.58%

                                                                                       0.00%
                                                                                               0          1           2           3          4          5
                                                                                                              Absolute Difference in Speed


Figure 4: L EFT: t-SNE plot of the embedding vectors of the training trajectories; marker color
indicates average speed. The plot reveals a clear clustering according to speed. Insets show pairs
of frames from selected example trajectories. Trajectories nearby in the plot tend to correspond to
similar movement styles even when differing in speed (e.g. see pair of trajectories on the right hand
side of plot). R IGHT, TOP: Distribution of walker speeds for the demonstration trajectories. R IGHT,
BOTTOM : Difference in speed between the demonstration and imitation trajectories. Measured
against the demonstration trajectories, we observe that the fine-tuned controllers tend to have less
difference in speed compared to controllers without fine-tuning.




We trained our model with 20 episodes per policy (1200 demonstration trajectories in total, each
with a length of 400 steps or 10s of simulated time). In this experiment our full approach is required:
training the VAE with BC alone can imitate some of the trajectories, but it performs poorly in general,
presumably because our relatively small training set does not cover the space of trajectories sufficiently
densely. On this generated dataset, we also train policies with GAIL using the same architecture and
hyper-parameters. Due to the lack of conditioning, GAIL does not reproduce coherently trajectories.
Instead, it simply meshes different behaviors together. In addition, the policies trained with GAIL
also exhibit dramatically less diversity; see video.
A general problem of adversarial training is that there is no easy way to quantitatively assess the
quality of learned models. Here, since we aim to imitate particular demonstration trajectories that
were trained to achieve particular target speed(s) we can use the difference between the speed of the
demonstration trajectory the trajectory produced by the decoder as a surrogate measure of the quality
of the imitation (cf. also [12]).
The general quality of the learned model and the improvement achieved by the adversarial stage of
our training procedure are quantified in Fig. 4. We draw 660 trajectories (11 trajectories each for all
60 policies) from the training set, compute the corresponding embedding vectors using the encoder,
and use both the VAE policy as well as the improved policy from the adversarial stage to imitate
each of the trajectories. We determine the absolute values of the difference between the average
speed of the demonstration and the imitation trajectories (measured in m/s). As shown in Fig. 4 the
adversarial training greatly improves reliability of the controller as well as the ability of the model
to accurately match the speed of the demonstration. Video of our agent imitating a diverse set of
behaviors can be found in the supplemental material.
To assess generalization to novel trajectories we encode and subsequently imitate trajectories not
contained in the training set. The supplemental video contains several representative examples,
demonstrating that the style of movement is successfully imitated for previously unseen trajectories.
Finally, we analyze the structure of the embedding space. We embed training trajectories and perform
dimensionality reduction with t-SNE [40]. The result is shown in Fig. 4. It reveals a clear clustering
according to movement speeds thus recovering the nature of the task context for the demonstration
trajectories. We further find that trajectories that are nearby in embedding space tend to correspond
to similar movement styles even when differing in speed.

                                                    7

## Page 8

Time                          Time




Demo




 Imitation



                                    Train                         Test

Figure 5: Left: examples of the demonstration trajectories in the CMU humanoid domain. The
top row shows demonstrations from both the training and test set. The bottom row shows the
corresponding imitation. Right: Percentage of falling down before the end of the episode with and
without fine tuning.

4.3 Complex humanoid
We consider a humanoid body of high dimensionality that poses a hard control problem. The
construction of this body and associated control policies is described in [20], and is briefly summarized
in the appendix (section A.3) for completness. We generate training trajectories with the existing
controllers, which can produce instances of one of six different movement styles (see section A.3).
Examples of such trajectories are shown in Fig. 5 and in the supplemental video.
The training set consists of 250 random trajectories from 6 different neural network controllers that
were trained to match 6 different movement styles from the CMU motion capture data base4 . Each
trajectory is 334 steps or 10s long. We use a second set of 5 controllers from which we generate
trajectories for evaluation (3 of these policies were trained on the same movement styles as the
policies used for generating training data).
Surprisingly, despite the complexity of the body, supervised learning is quite effective at producing
sensible controllers: The VAE policy is reasonably good at imitating the demonstration trajectories,
although it lacks the robustness to be practically useful. Adversarial training dramatically improves
the stability of the controller. We analyze the improvement quantitatively by computing the percentage
of the humanoid falling down before the end of an episode while imitating either training or test
policies. The results are summarized in Figure 5 right. The figure further shows sequences of frames
of representative demonstration and associated imitation trajectories. Videos of demonstration and
imitation behaviors can be found in the supplemental video.
For practical purposes it is desirable to allow the controller to transition from one behavior to another.
We test this possibility in an experiment similar to the one for the Jaco arm: We determine the
embedding vectors of pairs of demonstration trajectories, start the trajectory by conditioning on
the first embedding vector, and then transition from one behavior to the other half-way through the
episode by blending their embeddings over a window of 20 control steps. Although not always
successful the learned controller often transitions robustly, despite not having been trained to do so.
Representative examples of these transitions can be found in the supplemental video.


5                Conclusions

We have proposed an approach for imitation learning that combines the favorable properties of
techniques for density modeling with latent variables (VAEs) with those of GAIL. The result is a
model that learns, from a moderate number of demonstration trajectories (1) a semantically well
structured embedding of behaviors, (2) a corresponding multi-task controller that allows to robustly
execute diverse behaviors from this embedding space, as well as (3) an encoder that can map new
trajectories into the embedding space and hence allows for one-shot imitation.
Our experimental results demonstrate that our approach can work on a variety of control problems,
and that it scales even to very challenging ones such as the control of a simulated humanoid with a
large number of degrees of freedoms.

             4
                 See appendix for details.


                                                    8

## Page 9

References
 [1] B. D. Argall, S. Chernova, M. Veloso, and B. Browning. A survey of robot learning from demonstration.
     Robotics and Autonomous Systems, 57(5):469–483, 2009.
 [2] M. Arjovsky, S. Chintala, and L. Bottou. Wasserstein GAN. Preprint arXiv:1701.07875, 2017.
 [3] N. Baram, O. Anschel, and S. Mannor.             Model-based adversarial imitation learning.         Preprint
     arXiv:1612.02179, 2016.
 [4] D. Berthelot, T. Schumm, and L. Metz. BEGAN: Boundary equilibrium generative adversarial networks.
     Preprint arXiv:1703.10717, 2017.
 [5] A. Billard, S. Calinon, R. Dillmann, and S. Schaal. Robot programming by demonstration. In Springer
     handbook of robotics, pages 1371–1394. 2008.
 [6] Y. Duan, M. Andrychowicz, B. Stadie, J. Ho, J. Schneider, I. Sutskever, P. Abbeel, and W. Zaremba.
     One-shot imitation learning. Preprint arXiv:1703.07326, 2017.
 [7] I. Goodfellow. NIPS 2016 tutorial: Generative adversarial networks. Preprint arXiv:1701.00160, 2016.
 [8] I. Goodfellow, J. Pouget-Abadie, M. Mirza, B. Xu, D. Warde-Farley, S. Ozair, A. Courville, and Y. Bengio.
     Generative adversarial nets. In NIPS, pages 2672–2680, 2014.
 [9] A. Graves, S. Fernández, and J. Schmidhuber. Bidirectional LSTM networks for improved phoneme
     classification and recognition. Artificial Neural Networks: Formal Models and Their Applications–ICANN
     2005, pages 753–753, 2005.
[10] K. Hausman, Y. Chebotar, S. Schaal, G. Sukhatme, and J. Lim. Multi-modal imitation learning from
     unstructured demonstrations using generative adversarial nets. arXiv preprint arXiv:1705.10479, 2017.
[11] R. D. Hjelm, A. P. Jacob, T. Che, K. Cho, and Y. Bengio. Boundary-seeking generative adversarial
     networks. Preprint arXiv:1702.08431, 2017.
[12] J. Ho and S. Ermon. Generative adversarial imitation learning. In NIPS, pages 4565–4573, 2016.
[13] S. Hochreiter and J. Schmidhuber. Long short-term memory. Neural computation, 9(8):1735–1780, 1997.
[14] A. Hussein, M. M. Gaber, E. Elyan, and C. Jayne. Imitation learning: A survey of learning methods. ACM
     Computing Surveys, 50(2):21, 2017.
[15] D. Kingma and M. Welling. Auto-encoding variational bayes. Preprint arXiv:1312.6114, 2013.
[16] A. Kuefler, J. Morton, T. Wheeler, and M. Kochenderfer. Imitating driver behavior with generative
     adversarial networks. Preprint arXiv:1701.06699, 2017.
[17] Y. Li, J. Song, and S. Ermon. Inferring the latent structure of human decision-making from raw visual
     inputs. arXiv preprint arXiv:1703.08840, 2017.
[18] T. Lillicrap, J. Hunt, A. Pritzel, N. Heess, T. Erez, Y. Tassa, D. Silver, and D. Wierstra. Continuous control
     with deep reinforcement learning. arXiv:1509.02971, 2015.
[19] X. Mao, Q. Li, H. Xie, R. Y. K. Lau, Z. Wang, and S. P. Smolley. Least squares generative adversarial
     networks. Preprint ArXiv:1611.04076, 2016.
[20] J. Merel, Y. Tassa, TB. Dhruva, S. Srinivasan, J. Lemmon, Z. Wang, G. Wayne, and N. Heess. Learning
     human behaviors from motion capture by adversarial imitation. Preprint arXiv:1707.02201, 2017.
[21] M. Mirza and S. Osindero. Conditional generative adversarial nets. Preprint arXiv:1411.1784, 2014.
[22] U. Muico, Y. Lee, J. Popović, and Z. Popović. Contact-aware nonlinear control of dynamic characters. In
     SIGGRAPH, 2009.
[23] X. B. Peng, G. Berseth, K. Yin, and M. van de Panne. DeepLoco: Dynamic locomotion skills using
     hierarchical deep reinforcement learning. In SIGGRAPH, 2017.
[24] D. A. Pomerleau. Efficient training of artificial neural networks for autonomous navigation. Neural
     Computation, 3(1):88–97, 1991.
[25] G. J. Qi. Loss-sensitive generative adversarial networks on Lipschitz densities. Preprint arXiv:1701.06264,
     2017.
[26] D. Rezende, S. Mohamed, and D. Wierstra. Stochastic backpropagation and approximate inference in deep
     generative models. In ICML, 2014.
[27] S. Ross and A. Bagnell. Efficient reductions for imitation learning. In AIStats, 2010.
[28] S. Ross, G. J. Gordon, and D. Bagnell. A reduction of imitation learning and structured prediction to
     no-regret online learning. In AIStats, 2011.
[29] A. Rusu, S. Colmenarejo, C. Gulcehre, G. Desjardins, J. Kirkpatrick, R. Pascanu, V. Mnih, K. Kavukcuoglu,
     and R. Hadsell. Policy distillation. Preprint arXiv:1511.06295, 2015.


                                                        9

## Page 10

[30] J. Schulman, S. Levine, P. Abbeel, M. I. Jordan, and P. Moritz. Trust region policy optimization. In ICML,
     2015.
[31] M. Schuster and K. K. Paliwal. Bidirectional recurrent neural networks. IEEE Transactions on Signal
     Processing, 45(11):2673–2681, 1997.
[32] D. Sharon and M. van de Panne. Synthesis of controllers for stylized planar bipedal walking. In ICRA,
     pages 2387–2392, 2005.
[33] D. Silver, G. Lever, N. Heess, T. Degris, D. Wierstra, and M. Riedmiller. Deterministic policy gradient
     algorithms. In ICML, 2014.
[34] K. W. Sok, M. Kim, and J. Lee. Simulating biped behaviors from human motion data. 2007.
[35] B. C. Stadie, P. Abbeel, and I. Sutskever. Third-person imitation learning. Preprint arXiv:1703.01703,
     2017.
[36] L. Theis, A. van den Oord, and M. Bethge. A note on the evaluation of generative models. Preprint
     arXiv:1511.01844, 2015.
[37] E. Todorov, T. Erez, and Y. Tassa. MuJoCo: A physics engine for model-based control. In IROS, pages
     5026–5033, 2012.
[38] A. van den Oord, S. Dieleman, H. Zen, K. Simonyan, O. Vinyals, A. Graves, N. Kalchbrenner, A. Senior,
     and K. Kavukcuoglu. WaveNet: A generative model for raw audio. Preprint arXiv:1609.03499, 2016.
[39] A. van den Oord, N. Kalchbrenner, L. Espeholt, O. Vinyals, and A. Graves. Conditional image generation
     with pixelCNN decoders. In NIPS, 2016.
[40] L. van der Maaten and G. Hinton. Visualizing data using t-SNE. Journal of Machine Learning Research,
     9:2579–2605, 2008.
[41] R. Wang, A. Cully, H. Jin Chang, and Y. Demiris. MAGAN: Margin adaptation for generative adversarial
     networks. Preprint arXiv:1704.03817, 2017.
[42] K. Yin, K. Loken, and M. van de Panne. SIMBICON: Simple biped locomotion control. In SIGGRAPH,
     2007.




                                                     10

## Page 11

Table 1: VAE network specifications.
                                                  Action decoder     No. of         No. of
    Environment     LSTM size       latent size
                                                       sizes        channels    WaveNet Layers
    Jaco                    500             30    (400, 300, 200)          32                  10
    Walker                  200             20         (200, 200)          32                   6
    Humanoid                500             30    (400, 300, 200)          32                  14


A     Details of the experiments
A.1   Jaco

We trained the random reaching policies with deep deterministic policy gradients (DDPG, [33, 18])
to reach to random positions in the workspace. Simulations were ran for 2.5 secs or 50 steps. For
more details on the hyper-parameters and network configuration, please refer to Table 1.

A.2   Walker

The demonstration policies were trained to reach different speeds. Target speeds were chosen from
a set of four different speeds (m/s) -1, 0, 1, 3. For each target speed in {−1, 0, 1, 3}, we trained 12
policies. Another 12 policies are each trained to achieve three target speeds -1, 0, and 1 depending
on a context label. Finally 12 policies are each trained to achieve three target speeds -1, 0, and 3
depending on a context label. For each target speed group, a grid search over two parameters are
performed: the initial log sigma for the policy and random seeds. We use 4 initial log sigma values:
0, -1, -2, -3 and three seeds.
For more details on the hyper-parameters and network configurations used see Tables 1 3, and 4.

A.3   Humanoid

The model of the humanoid body was generated from subject 8 from the CMU database, also used in
[20]. It has 56 actuated joint-angles and a freely translating and rotating root. The actions specified
for the body correspond to torques of the joint angles.
We generate training trajectories from six different neural network controllers trained to imitate six
different movement styles (simple walk, cat style, chicken style, drunk style, and old style). Policies
were produced which demonstrate robust, generalized behavior in the style of a simple walk or single
motion capture clip from various styles [20]. For evaluation we use a second set of five different
policies that had been independently trained on a partially overlapping set of movement styles (drunk
style, normal style, old style, sexy-swagger style, strong style).
For more details on the hyper-parameters and network configurations used see Tables 1 3, and 4. To
assist the training of the discriminator, we only use a subset of features as inputs to our discriminator
following [20]. This subset includes mostly features pertaining to end-effector positions.


                  Table 2: CMU database motion capture clips per behavior style.
                                Type           Subject clips
                                    simple walk      8          1-11
                                    cat              137        4
                                    chicken          137        8
                                    drunk            137        16
                                    graceful         137        24
                                    normal           137        29
                                    old              137        33
                                    sexy swagger     137        38
                                    strong           137        42


                                                   11

## Page 12

Table 3: Fine tuning phase network specifications.
   Environment       Policy sizes Discriminator sizes Critic Network sizes
   Walker                (200, 100)                 (100, 64)           (200, 100)
   Humanoid         (300, 200, 100)                (300, 200)      (300, 200, 100)




              Table 4: Fine tuning phase hyper-parameter specifications.
                  No. of                           Discriminator   No. of discriminator
Environment                  Initial policy std.
                iterations                         learning rate       update steps
Walker             30000              exp(−1)               1e-4                     10
Humanoid          100000                   0.1              1e-4                     10




                                           12
