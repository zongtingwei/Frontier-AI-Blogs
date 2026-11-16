# Learning values across many orders of magnitude

Source: https://arxiv.org/pdf/1602.07714

## Page 1

Learning values across many orders of magnitude


                                             Hado van Hasselt     Arthur Guez         Matteo Hessel        Volodymyr Mnih          David Silver


                                                                                    Google DeepMind




arXiv:1602.07714v2 [cs.LG] 16 Aug 2016
                                                                                       Abstract

                                                  Most learning algorithms are not invariant to the scale of the function that is
                                                  being approximated. We propose to adaptively normalize the targets used in
                                                  learning. This is useful in value-based reinforcement learning, where the magnitude
                                                  of appropriate value approximations can change over time when we update the
                                                  policy of behavior. Our main motivation is prior work on learning to play Atari
                                                  games, where the rewards were all clipped to a predetermined range. This clipping
                                                  facilitates learning across many different games with a single learning algorithm,
                                                  but a clipped reward function can result in qualitatively different behavior. Using
                                                  the adaptive normalization we can remove this domain-specific heuristic without
                                                  diminishing overall performance.



                                         1    Introduction

                                         Our main motivation is the work by Mnih et al. [2015], in which Q-learning [Watkins, 1989] is
                                         combined with a deep convolutional neural network [cf. LeCun et al., 2015]. The resulting deep Q
                                         network (DQN) algorithm learned to play a varied set of Atari 2600 games from the Arcade Learning
                                         Environment (ALE) [Bellemare et al., 2013], which was proposed as an evaluation framework to
                                         test general learning algorithms on solving many different interesting tasks. DQN was proposed as
                                         a singular solution, using a single set of hyperparameters, but the magnitudes and frequencies of
                                         rewards vary wildly between different games. To overcome this hurdle, the rewards and temporal-
                                         difference errors were clipped to [−1, 1]. For instance, in Pong the rewards are bounded by −1 and
                                         +1 while in Ms. Pac-Man eating a single ghost can yield a reward of up to +1600, but DQN clips the
                                         latter to +1 as well. This is not a satisfying solution for two reasons. First, such clipping introduces
                                         domain knowledge. Most games have sparse non-zero rewards outside of [−1, 1]. Clipping then
                                         results in optimizing the frequency of rewards, rather than their sum. This is a good heuristic in Atari,
                                         but it does not generalize to other domains. More importantly, the clipping changes the objective,
                                         sometimes resulting in qualitatively different policies of behavior.
                                         We propose a method to adaptively normalize the targets used in the learning updates. If these
                                         targets are guaranteed to be normalized it is much easier to find suitable hyperparameters. The
                                         proposed technique is not specific to DQN and is more generally applicable in supervised learning
                                         and reinforcement learning. There are several reasons such normalization can be desirable. First,
                                         sometimes we desire a single system that is able to solve multiple different problems with varying
                                         natural magnitudes, as in the Atari domain. Second, for multi-variate functions the normalization can
                                         be used to disentangle the natural magnitude of each component from its relative importance in the
                                         loss function. This is particularly useful when the components have different units, such as when
                                         we predict signals from sensors with different modalities. Finally, adaptive normalization can help
                                         deal with non-stationary. For instance, in reinforcement learning the policy of behavior can change
                                         repeatedly during learning, thereby changing the distribution and magnitude of the values.


                                         29th Conference on Neural Information Processing Systems (NIPS 2016), Barcelona, Spain.

## Page 2

1.1   Related work

Many machine-learning algorithms rely on a-priori access to data to properly tune relevant hyper-
parameters [Bergstra et al., 2011, Bergstra and Bengio, 2012, Snoek et al., 2012]. However, it is
much harder to learn efficiently from a stream of data when we do not know the magnitude of the
function we seek to approximate beforehand, or if these magnitudes can change over time, as is for
instance typically the case in reinforcement learning when the policy of behavior improves over time.
Input normalization has long been recognized as important to efficiently learn non-linear approx-
imations such as neural networks [LeCun et al., 1998], leading to research on how to achieve
scale-invariance on the inputs [e.g., Ross et al., 2013, Ioffe and Szegedy, 2015, Desjardins et al.,
2015]. Output or target normalization has not received as much attention, probably because in super-
vised learning data is commonly available before learning commences, making it straightforward to
determine appropriate normalizations or to tune hyper-parameters. However, this assumes the data is
available a priori, which is not true in online (potentially non-stationary) settings.
Natural gradients [Amari, 1998] are invariant to reparameterizations of the function approximation,
thereby avoiding many scaling issues, but these are computationally expensive for functions with
many parameters such as deep neural networks. This is why approximations are regularly proposed,
typically trading off accuracy to computation [Martens and Grosse, 2015], and sometimes focusing
on a certain aspect such as input normalization [Desjardins et al., 2015, Ioffe and Szegedy, 2015].
Most such algorithms are not fully invariant to rescaling the targets.
In the Atari domain several algorithmic variants and improvements for DQN have been proposed
[van Hasselt et al., 2016, Bellemare et al., 2016, Schaul et al., 2016, Wang et al., 2016], as well as
alternative solutions [Liang et al., 2016, Mnih et al., 2016]. However, none of these address the
clipping of the rewards or explicitly discuss the impacts of clipping on performance or behavior.

1.2   Preliminaries

Concretely, we consider learning from a stream of data {(Xt , Yt )}∞       t=1 where the inputs Xt ∈ R
                                                                                                           n

and targets Yt ∈ R are real-valued tensors. The aim is to update parameters θ of a function
                        k

fθ : Rn → Rk such that the output fθ (Xt ) is (in expectation) close to the target Yt according to some
loss lt (fθ ), for instance defined as a squared difference: lt (fθ ) = 21 (fθ (Xt ) − Yt )> (fθ (Xt ) − Yt ).
A canonical update is stochastic gradient descent (SGD). For a sample (Xt , Yt ), the update is then
θt+1 = θt − α∇θ lt (fθ ), where α ∈ [0, 1] is a step size. The magnitude of this update depends on
both the step size and the loss, and it is hard to pick suitable step sizes when nothing is known about
the magnitude of the loss.
An important special case is when fθ is a neural network [McCulloch and Pitts, 1943, Rosenblatt,
1962], which are often trained with a form of SGD [Rumelhart et al., 1986], with hyperparameters
that interact with the scale of the loss. Especially for deep neural networks [LeCun et al., 2015,
Schmidhuber, 2015] large updates may harm learning, because these networks are highly non-linear
and such updates may ‘bump’ the parameters to regions with high error.

2     Adaptive normalization with Pop-Art
We propose to normalize the targets Yt , where the normalization is learned separately from the
approximating function. We consider an affine transformation of the targets
                                          Ỹt = Σ−1
                                                 t (Yt − µt ) ,                                           (1)
where Σt and µt are scale and shift parameters that are learned from data. The scale matrix Σt
can be dense, diagonal, or defined by a scalar σt as Σt = σt I. Similarly, the shift vector µt can
contain separate components, or be defined by a scalar µt as µt = µt 1. We can then define a loss
on a normalized function g(Xt ) and the normalized target Ỹt . The unnormalized approximation for
any input x is then given by f (x) = Σg(x) + µ, where g is the normalized function and f is the
unnormalized function.
At first glance it may seem we have made little progress. If we learn Σ and µ using the same algorithm
as used for the parameters of the function g, then the problem has not become fundamentally different
or easier; we would have merely changed the structure of the parameterized function slightly.


                                                      2

## Page 3

Conversely, if we consider tuning the scale and shift as hyperparameters then tuning them is not
fundamentally easier than tuning other hyperparameters, such as the step size, directly.
Fortunately, there is an alternative. We propose to update Σ and µ according to a separate objective
with the aim of normalizing the updates for g. Thereby, we decompose the problem of learning an
appropriate normalization from learning the specific shape of the function. The two properties that
we want to simultaneously achieve are

 (ART) to update scale Σ and shift µ such that Σ−1 (Y − µ) is appropriately normalized, and
 (POP) to preserve the outputs of the unnormalized function when we change the scale and shift.

We discuss these properties separately below. We refer to algorithms that combine output-preserving
updates and adaptive rescaling, as Pop-Art algorithms, an acronym for “Preserving Outputs Precisely,
while Adaptively Rescaling Targets”.

2.1   Preserving outputs precisely

Unless care is taken, repeated updates to the normalization might make learning harder rather than
easier because the normalized targets become non-stationary. More importantly, whenever we adapt
the normalization based on a certain target, this would simultaneously change the output of the
unnormalized function of all inputs. If there is little reason to believe that other unnormalized outputs
were incorrect, this is undesirable and may hurt performance in practice, as illustrated in Section 3.
We now first discuss how to prevent these issues, before we discuss how to update the scale and shift.
The only way to avoid changing all outputs of the unnormalized function whenever we update the
scale and shift is by changing the normalized function g itself simultaneously. The goal is to preserve
the outputs from before the change of normalization, for all inputs. This prevents the normalization
from affecting the approximation, which is appropriate because its objective is solely to make learning
easier, and to leave solving the approximation itself to the optimization algorithm.
Without loss of generality the unnormalized function can be written as
              fθ,Σ,µ,W,b (x)     ≡    Σgθ,W,b (x) + µ       ≡    Σ(Whθ (x) + b) + µ ,                (2)
where hθ is a parametrized (non-linear) function, and gθ,W,b = Whθ (x) + b is the normalized
function. It is not uncommon for deep neural networks to end in a linear layer, and then hθ can be the
output of the last (hidden) layer of non-linearities. Alternatively, we can always add a square linear
layer to any non-linear function hθ to ensure this constraint, for instance initialized as W0 = I and
b0 = 0.
The following proposition shows that we can update the parameters W and b to fulfill the second
desideratum of preserving outputs precisely for any change in normalization.
Proposition 1. Consider a function f : Rn → Rk defined as in (2) as
                           fθ,Σ,µ,W,b (x)     ≡    Σ (Whθ (x) + b) + µ ,
where hθ : R → R is any non-linear function of x ∈ Rn , Σ is a k × k matrix, µ and b are
              n       m

k-element vectors, and W is a k × m matrix. Consider any change of the scale and shift parameters
from Σ to Σnew and from µ to µnew , where Σnew is non-singular. If we then additionally change
the parameters W and b to Wnew and bnew , defined by
          Wnew = Σ−1
                  new ΣW                    and           bnew = Σ−1
                                                                  new (Σb + µ − µnew ) ,

then the outputs of the unnormalized function f are preserved precisely in the sense that
                       fθ,Σ,µ,W,b (x) = fθ,Σnew ,µnew ,Wnew ,bnew (x) ,      ∀x .

This and later propositions are proven in the appendix. For the special case of scalar scale and
shift, with Σ ≡ σI and µ ≡ µ1, the updates to W and b become Wnew = (σ/σnew )W and
bnew = (σb + µ − µnew )/σnew . After updating the scale and shift we can update the output of
the normalized function gθ,W,b (Xt ) toward the normalized output Ỹt , using any learning algorithm.
Importantly, the normalization can be updated first, thereby avoiding harmful large updates just
before they would otherwise occur. This observation will be made more precise in Proposition 2 in
Section 2.2.


                                                   3

## Page 4

Algorithm 1 SGD on squared loss with Pop-Art
  For a given differentiable function hθ , initialize θ.
  Initialize W = I, b = 0, Σ = I, and µ = 0.
  while learning do
     Observe input X and target Y
     Use Y to compute new scale Σnew and new shift µnew
     W ← Σ−1  new ΣW ,     b ← Σ−1 new (Σb + µ − µnew )                              (rescale W and b)
     Σ ← Σnew ,            µ ← µnew                                              (update scale and shift)
     h ← hθ (X)                                                                     (store output of hθ )
     J ← (∇θ hθ,1 (X), . . . , ∇θ hθ,m (X))                                    (compute Jacobian of hθ )
     δ ← Wh + b − Σ−1 (Y − µ)                                                (compute normalized error)
     θ ← θ − αJ W> δ                                                        (compute SGD update for θ)
     W ← W − αδh>                                                         (compute SGD update for W)
     b ← b − αδ                                                              (compute SGD update for b)
  end while


Algorithm 1 is an example implementation of SGD with Pop-Art for a squared loss. It can be
generalized easily to any other loss by changing the definition of δ. Notice that W and b are updated
twice: first to adapt to the new scale and shift to preserve the outputs of the function, and then by
SGD. The order of these updates is important because it allows us to use the new normalization
immediately in the subsequent SGD update.

2.2   Adaptively rescaling targets

A natural choice is to normalize the targets to approximately have zero mean and unit variance. For
clarity and conciseness, we consider scalar normalizations. It is straightforward to extend to diagonal
or dense matrices. If we have data {(Xi , Yi )}ti=1 up to some time t, we then may desire
                         t                                                  t
                         X                                              1X
                                (Yi − µt )/σt = 0         and                 (Yi − µt )2 /σt2 = 1 ,
                          i=1
                                                                        t i=1
                                  t                                             t
                             1X                                             1X 2
       such that      µt =         Yi                     and        σt =        Y − µ2t .             (3)
                             t i=1                                          t i=1 i

This can be generalized to incremental updates
  µt = (1 − βt )µt−1 + βt Yt          and σt2   = νt − µ2t ,    where νt = (1 − βt )νt−1 + βt Yt2 . (4)
Here νt estimates the second moment of the targets and βt ∈ [0, 1] is a step size. If νt − µ2t is positive
initially then it will always remain so, although to avoid issues with numerical precision it can be
useful to enforce a lower bound explicitly by requiring νt − µ2t ≥  with  > 0. For full equivalence
to (3) we can use βt = 1/t. If βt = β is constant we get exponential moving averages, placing more
weight on recent data points which is appropriate in non-stationary settings.
A constant β has the additional benefit of never becoming negligibly small. Consider the first time a
target is observed that is much larger than all previously observed targets. If βt is small, our statistics
would adapt only slightly, and the resulting update may be large enough to harm the learning. If βt
is not too small, the normalization can adapt to the large target before updating, potentially making
learning more robust. In particular, the following proposition holds.
Proposition 2. When using updates (4) to adapt the normalization parameters σ and µ, the normal-
ized targets are bounded for all t by
                         p                               p
                       − (1 − βt )/βt ≤ (Yt − µt )/σt ≤ (1 − βt )/βt .

For instance, if βt = β = 10−4 for all t, then the normalized target is guaranteed to be in (−100, 100).
Note that Proposition 2 does not rely on any assumptions about the distribution of the targets. This is
an important result, because it implies we can bound the potential normalized errors before learning,
without any prior knowledge about the actual targets we may observe.


                                                      4

## Page 5

Algorithm 2 Normalized SGD
  For a given differentiable function hθ , initialize θ.
  while learning do
    Observe input X and target Y
    Use Y to compute new scale Σ
    h ← hθ (X)                                                                           (store output of hθ )
    J ← (∇hθ,1 (X), . . . , ∇hθ,m (X))>                                           (compute Jacobian of hθ )
    δ ← Wh + b − Y                                                            (compute unnormalized error)
    θ ← θ − αJ (Σ−1 W)> Σ−1 δ                                                   (update θ with scaled SGD)
    W ← W − αδg >                                                                    (update W with SGD)
    b ← b − αδ                                                                          (update b with SGD)
  end while


It is an open question whether it is uniformly best to normalize by mean and variance. In the
appendix we discuss other normalization updates, based on percentiles and mini-batches, and derive
correspondences between all of these.

2.3       An equivalence for stochastic gradient descent

We now step back and analyze the effect of the magnitude of the errors on the gradients when using
regular SGD. This analysis suggests a different normalization algorithm, which has an interesting
correspondence to Pop-Art SGD.
We consider SGD updates for an unnormalized multi-layer function of form fθ,W,b (X) =
Whθ (X) + b. The update for the weight matrix W is
                                      Wt = Wt−1 + αt δt hθt (Xt )> ,
where δt = fθ,W,b (X)−Yt is gradient of the squared loss, which we here call the unnormalized error.
The magnitude of this update depends linearly on the magnitude of the error, which is appropriate
when the inputs are normalized, because then the ideal scale of the weights depends linearly on the
magnitude of the targets.1
Now consider the SGD update to the parameters of hθ , θt = θt−1 − αJt Wt−1      >
                                                                                    δt where Jt =
(∇gθ,1 (X), . . . , ∇gθ,m (X)) is the Jacobian for hθ . The magnitudes of both the weights W and
                              >

the errors δ depend linearly on the magnitude of the targets. This means that the magnitude of the
update for θ depends quadratically on the magnitude of the targets. There is no compelling reason
for these updates to depend at all on these magnitudes because the weights in the top layer already
ensure appropriate scaling. In other words, for each doubling of the magnitudes of the targets, the
updates to the lower layers quadruple for no clear reason.
This analysis suggests an algorithmic solution, which seems to be novel in and of itself, in which
we track the magnitudes of the targets in a separate parameter σt , and then multiply the updates for
all lower layers with a factor σt−2 . A more general version of this for matrix scalings is given in
Algorithm 2. We prove an interesting, and perhaps surprising, connection to the Pop-Art algorithm.
Proposition 3. Consider two functions defined by
          fθ,Σ,µ,W,b (x) = Σ(Whθ (x) + b) + µ                and         fθ,W,b (x) = Whθ (x) + b ,
where hθ is the same differentiable function in both cases, and the functions are initialized identically,
using Σ0 = I and µ = 0, and the same initial θ0 , W0 and b0 . Consider updating the first function
using Algorithm 1 (Pop-Art SGD) and the second using Algorithm 2 (Normalized SGD). Then, for
any sequence of non-singular scales {Σt }∞  t=1 and shifts {µt }t=1 , the algorithms are equivalent in
                                                                  ∞

the sense that 1) the sequences {θt }t=0 are identical, 2) the outputs of the functions are identical, for
                                     ∞

any input.
The proposition shows a duality between normalizing the targets, as in Algorithm 1, and changing the
updates, as in Algorithm 2. This allows us to gain more intuition about the algorithm. In particular,
      1
    In general care should be taken that the inputs are well-behaved; this is exactly the point of recent work on
input normalization [Ioffe and Szegedy, 2015, Desjardins et al., 2015].


                                                       5

## Page 6

unclipped         clipped          Pop-Art
           10000                                                                               106

                                                                                               105




                                                                   gradient norm (log scale)
                                                                                               104
                   1000




RMSE (log scale)
                                                                                               103

                                                                                               102

                                                                                               101
                    100
                                                                                               100
                              Pop-Art                                             10−1
                              Art
                     10       SGD                                                 10−2
                                                                                                     5 10 15 20 25    5 10 15 20 25     5 10 15 20 25
                          0               2500          5000
                                                                                                                 frames (x 1,000,000)
                                    number of samples
                                                               Fig. 1b. `2 gradient norms for DQN during learning
Fig. 1a. Median RMSE on binary regression for SGD
                                                               on 57 Atari games with actual unclipped rewards (left,
without normalization (red), with normalization but
                                                               red), clipped rewards (middle, blue), and using Pop-
without preserving outputs (blue, labeled ‘Art’), and
                                                               Art (right, green) instead of clipping. Shaded areas
with Pop-Art (green). Shaded 10–90 percentiles.
                                                               correspond to 95%, 90% and 50% of games.



in Algorithm 2 the updates in top layer are not normalized, thereby allowing the last linear layer
to adapt to the scale of the targets. This is in contrast to other algorithms that have some flavor of
adaptive normalization, such as RMSprop [Tieleman and Hinton, 2012], AdaGrad [Duchi et al.,
2011], and Adam [Kingma and Adam, 2015] that each component in the gradient by a square root of
an empirical second moment of that component. That said, these methods are complementary, and it
is straightforward to combine Pop-Art with other optimization algorithms than SGD.


3                   Binary regression experiments

We first analyze the effect of rare events in online learning, when infrequently a much larger target
is observed. Such events can for instance occur when learning from noisy sensors that sometimes
captures an actual signal, or when learning from sparse non-zero reinforcements. We empirically
compare three variants of SGD: without normalization, with normalization but without preserving
outputs precisely (i.e., with ‘Art’, but without ‘Pop’), and with Pop-Art.
The inputs are binary representations of integers drawn uniformly randomly between 0 and n =
210 −1. The desired outputs are the corresponding integer values. Every 1000 samples, we present the
binary representation of 216 − 1 as input (i.e., all 16 inputs are 1) and as target 216 − 1 = 65, 535. The
approximating function is a fully connected neural network with 16 inputs, 3 hidden layers with 10
nodes per layer, and tanh internal activation functions. This simple setup allows extensive sweeps over
hyper-parameters, to avoid bias towards any algorithm by the way we tune these. The step sizes α for
SGD and β for the normalization are tuned by a grid search over {10−5 , 10−4.5 , . . . , 10−1 , 10−0.5 , 1}.
Figure 1a shows the root mean squared error (RMSE, log scale) for each of 5000 samples, before
updating the function (so this is a test error, not a train error). The solid line is the median of 50
repetitions, and shaded region covers the 10th to 90th percentiles. The plotted results correspond to
the best hyper-parameters according to the overall RMSE (i.e., area under the curve). The lines are
slightly smoothed by averaging over each 10 consecutive samples.
SGD favors a relatively small step size (α = 10−3.5 ) to avoid harmful large updates, but this slows
learning on the smaller updates; the error curve is almost flat in between spikes. SGD with adaptive
normalization (labeled ‘Art’) can use a larger step size (α = 10−2.5 ) and therefore learns faster, but
has high error after the spikes because the changing normalization also changes the outputs of the
smaller inputs, increasing the errors on these. In comparison, Pop-Art performs much better. It
prefers the same step size as Art (α = 10−2.5 ), but Pop-Art can exploit a much faster rate for the
statistics (best performance with β = 10−0.5 for Pop-Art and β = 10−4 for Art). The faster tracking
of statistics protects Pop-Art from the large spikes, while the output preservation avoids invalidating


                                                               6

## Page 7

the outputs for smaller targets. We ran experiments with RMSprop but left these out of the figure as
the results were very similar to SGD.

4   Atari 2600 experiments
An important motivation for this work is reinforcement learning with non-linear function approxima-
tors such as neural networks (sometimes called deep reinforcement learning). The goal is to predict
and optimize action values defined as the expected sum of future rewards. These rewards can differ
arbitrarily from one domain to the next, and non-zero rewards can be sparse. As a result, the action
values can span a varied and wide range which is often unknown before learning commences.
Mnih et al. [2015] combined Q-learning with a deep neural network in an algorithm called DQN,
which impressively learned to play many games using a single set of hyper-parameters. However, as
discussed above, to handle the different reward magnitudes with a single system all rewards were
clipped to the interval [−1, 1]. This is harmless in some games, such as Pong where no reward is ever
higher than 1 or lower than −1, but it is not satisfactory as this heuristic introduces specific domain
knowledge that optimizing reward frequencies is approximately is useful as optimizing the total score.
However, the clipping makes the DQN algorithm blind to differences between certain actions, such as
the difference in reward between eating a ghost (reward >= 100) and eating a pellet (reward = 25)
in Ms. Pac-Man. We hypothesize that 1) overall performance decreases when we turn off clipping,
because it is not possible to tune a step size that works on many games, 2) that we can regain much
of the lost performance by with Pop-Art. The goal is not to improve state-of-the-art performance,
but to remove the domain-dependent heuristic that is induced by the clipping of the rewards, thereby
uncovering the true rewards.
We ran the Double DQN algorithm [van Hasselt et al., 2016] in three versions: without changes,
without clipping both rewards and temporal difference errors, and without clipping but additionally
using Pop-Art. The targets are the cumulation of a reward and the discounted value at the next state:
                          Yt = Rt+1 + γQ(St , argmax Q(St , a; θ); θ − ) ,                         (5)
                                                      a

where Q(s, a; θ) is the estimated action value of action a in state s according to current parameters
θ, and where θ − is a more stable periodic copy of these parameters [cf. Mnih et al., 2015, van
Hasselt et al., 2016, for more details]. This is a form of Double Q-learning [van Hasselt, 2010,
2011]. We roughly tuned the main step size and the step size for the normalization to 10−4 . It is not
straightforward to tune the unclipped version, for reasons that will become clear soon.
Figure 1b shows `2 norm of the gradient of Double DQN during learning as a function of number of
training steps. The left plot corresponds to no reward clipping, middle to clipping (as per original
DQN and Double DQN), and right to using Pop-Art instead of clipping. Each faint dashed lines
corresponds to the median norms (where the median is taken over time) on one game. The shaded
areas correspond to 50%, 90%, and 95% of games.
Without clipping the rewards, Pop-Art produces a much narrower band within which the gradients
fall. Across games, 95% of median norms range over less than two orders of magnitude (roughly
between 1 and 20), compared to almost four orders of magnitude for clipped Double DQN, and more
than six orders of magnitude for unclipped Double DQN without Pop-Art. The wide range for the
latter shows why it is impossible to find a suitable step size with neither clipping nor Pop-Art: the
updates are either far too small on some games or far too large on others.
After 200M frames, we evaluated the actual scores of the best performing agent in each game on 100
episodes of up to 30 minutes of play, and then normalized by human and random scores as described
by Mnih et al. [2015]. Figure 1 shows the differences in normalized scores between (clipped) Double
DQN and Double DQN with Pop-Art.
The main eye-catching result is that the distribution in performance drastically changed. On some
games (e.g., Gopher, Centipede) we observe dramatic improvements, while on other games (e.g.,
Video Pinball, Star Gunner) we see a substantial decrease. For instance, in Ms. Pac-Man the clipped
Double DQN agent does not care more about ghosts than pellets, but Double DQN with Pop-Art
learns to actively hunt ghosts, resulting in higher scores. Especially remarkable is the improved
performance on games like Centipede and Gopher, but also notable is a game like Frostbite which
went from below 50% to a near-human performance level. Raw scores can be found in the appendix.


                                                  7

## Page 8

1600%
                               800%
                               400%




 Normalized differences
                               200%
                               100%
                                 0%
                              -100%
                              -200%
                              -400%
                              -800%
                          -1600%
                                             Video Pinball
                                               Star Gunner
                                               James Bond
                                              Double Dunk
                                                   Breakout
                                                 Time Pilot
                                            Wizard of Wor
                                                   Defender
                                                    Phoenix
                                       Chopper Command
                                                     Q*Bert
                                                Battle Zone
                                                     Amidar
                                                      Skiing
                                               Beam Rider
                                                Tutankham
                                                   H.E.R.O.
                                                 River Raid
                                                   Seaquest
                                                 Ice Hockey
                                                  Robotank
                                                       Alien
                                             Up and Down
                                                    Berzerk
                                                       Pong
                                      Montezuma’s Revenge
                                                Private Eye
                                                    Freeway
                                                      Pitfall
                                                    Gravitar
                                                   Surround
                                            Space Invaders
                                                   Asteroids
                                                  Kangaroo
                                            Crazy Climber
                                                Bank Heist
                                                      Solaris
                                             Yars Revenge
                                                     Asterix
                                          Kung-Fu Master
                                                    Bowling
                                              Ms. Pacman
                                                   Frostbite
                                                     Zaxxon
                                              Road Runner
                                             Fishing Derby
                                                     Boxing
                                                    Venture
                                         Name This Game
                                                     Enduro
                                                       Krull
                                                      Tennis
                                            Demon Attack
                                                  Centipede
                                                     Assault
                                                    Atlantis
                                                     Gopher


Figure 1: Differences between normalized scores for Double DQN with and without Pop-Art on 57
Atari games.


Some games fare worse with unclipped rewards because it changes the nature of the problem. For
instance, in Time Pilot the Pop-Art agent learns to quickly shoot a mothership to advance to a next
level of the game, obtaining many points in the process. The clipped agent instead shoots at anything
that moves, ignoring the mothership.2 However, in the long run in this game more points are scored
with the safer and more homogeneous strategy of the clipped agent. One reason for the disconnect
between the seemingly qualitatively good behavior combined with lower scores is that the agents
are fairly myopic: both use a discount factor of γ = 0.99, and therefore only optimize rewards that
happen within a dozen or so seconds into the future.
On the whole, the results show that with Pop-Art we can successfully remove the clipping heuristic
that has been present in all prior DQN variants, while retaining overall performance levels. Double
DQN with Pop-Art performs slightly better than Double DQN with clipped rewards: on 32 out of 57
games performance is at least as good as clipped Double DQN and the median (+0.4%) and mean
(+34%) differences are positive.

5                             Discussion
We have demonstrated that Pop-Art can be used to adapt to different and non-stationary target
magnitudes. This problem was perhaps not previously commonly appreciated, potentially because
in deep learning it is common to tune or normalize a priori, using an existing data set. This is not
as straightforward in reinforcement learning when the policy and the corresponding values may
repeatedly change over time. This makes Pop-Art a promising tool for deep reinforcement learning,
although it is not specific to this setting.
We saw that Pop-Art can successfully replace the clipping of rewards as done in DQN to handle
the various magnitudes of the targets used in the Q-learning update. Now that the true problem is
exposed to the learning algorithm we can hope to make further progress, for instance by improving
the exploration [Osband et al., 2016], which can now be informed about the true unclipped rewards.

References
S. I. Amari. Natural gradient works efficiently in learning. Neural computation, 10(2):251–276, 1998. ISSN
   0899-7667.
M. G. Bellemare, Y. Naddaf, J. Veness, and M. Bowling. The arcade learning environment: An evaluation
  platform for general agents. J. Artif. Intell. Res. (JAIR), 47:253–279, 2013.
                          2
                              A video is included in the supplementary material.


                                                                               8

## Page 9

M. G. Bellemare, G. Ostrovski, A. Guez, P. S. Thomas, and R. Munos. Increasing the action gap: New operators
  for reinforcement learning. In AAAI, 2016.

J. Bergstra and Y. Bengio. Random search for hyper-parameter optimization. The Journal of Machine Learning
   Research, 13(1):281–305, 2012.

J. S. Bergstra, R. Bardenet, Y. Bengio, and B. Kégl. Algorithms for hyper-parameter optimization. In Advances
   in Neural Information Processing Systems, pages 2546–2554, 2011.

G. Desjardins, K. Simonyan, R. Pascanu, and K. Kavukcuoglu. Natural neural networks. In Advances in Neural
   Information Processing Systems, pages 2062–2070, 2015.

J. Duchi, E. Hazan, and Y. Singer. Adaptive subgradient methods for online learning and stochastic optimization.
   The Journal of Machine Learning Research, 12:2121–2159, 2011.

B. Efron. Regression percentiles using asymmetric squared error loss. Statistica Sinica, 1(1):93–125, 1991.

S. Hochreiter. The vanishing gradient problem during learning recurrent neural nets and problem solutions.
   International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems, 6(2):107–116, 1998.

S. Ioffe and C. Szegedy. Batch normalization: Accelerating deep network training by reducing internal covariate
   shift. arXiv preprint arXiv:1502.03167, 2015.

D. P. Kingma and J. B. Adam. A method for stochastic optimization. In International Conference on Learning
  Representation, 2015.

D. P. Kingma and J. Ba. Adam: A method for stochastic optimization. arXiv preprint arXiv:1412.6980, 2014.

H. J. Kushner and G. Yin. Stochastic approximation and recursive algorithms and applications, volume 35.
  Springer Science & Business Media, 2003.

Y. LeCun, L. Bottou, Y. Bengio, and P. Haffner. Gradient-based learning applied to document recognition.
   Proceedings of the IEEE, 86(11):2278–2324, 1998.

Y. LeCun, Y. Bengio, and G. Hinton. Deep learning. Nature, 521(7553):436–444, 05 2015.

Y. Liang, M. C. Machado, E. Talvitie, and M. H. Bowling. State of the art control of atari games using shallow
   reinforcement learning. In International Conference on Autonomous Agents and Multiagent Systems, 2016.

J. Martens and R. B. Grosse. Optimizing neural networks with kronecker-factored approximate curvature. In
   Proceedings of the 32nd International Conference on Machine Learning, volume 37, pages 2408–2417, 2015.

W. S. McCulloch and W. Pitts. A logical calculus of the ideas immanent in nervous activity. The bulletin of
  mathematical biophysics, 5(4):115–133, 1943.

V. Mnih, K. Kavukcuoglu, D. Silver, A. A. Rusu, J. Veness, M. G. Bellemare, A. Graves, M. Riedmiller, A. K.
   Fidjeland, G. Ostrovski, S. Petersen, C. Beattie, A. Sadik, I. Antonoglou, H. King, D. Kumaran, D. Wierstra,
   S. Legg, and D. Hassabis. Human-level control through deep reinforcement learning. Nature, 518(7540):
   529–533, 2015.

V. Mnih, A. P. Badia, M. Mirza, A. Graves, T. Lillicrap, T. Harley, D. Silver, and K. Kavukcuoglu. Asynchronous
   methods for deep reinforcement learning. In International Conference on Machine Learning, 2016.

W. K. Newey and J. L. Powell. Asymmetric least squares estimation and testing. Econometrica: Journal of the
  Econometric Society, pages 819–847, 1987.

I. Osband, C. Blundell, A. Pritzel, and B. Van Roy. Deep exploration via bootstrapped DQN. CoRR,
   abs/1602.04621, 2016.

H. Robbins and S. Monro. A stochastic approximation method. The Annals of Mathematical Statistics, pages
  400–407, 1951.

F. Rosenblatt. Principles of Neurodynamics. Spartan, New York, 1962.

S. Ross, P. Mineiro, and J. Langford. Normalized online learning. In Proceedings of the 29th Conference on
   Uncertainty in Artificial Intelligence, 2013.

D. E. Rumelhart, G. E. Hinton, and R. J. Williams. Learning internal representations by error propagation. In
  Parallel Distributed Processing, volume 1, pages 318–362. MIT Press, 1986.


                                                       9

## Page 10

T. Schaul, J. Quan, I. Antonoglou, and D. Silver. Prioritized experience replay. In International Conference on
   Learning Representations, Puerto Rico, 2016.
J. Schmidhuber. Deep learning in neural networks: An overview. Neural Networks, 61:85–117, 2015.
J. Snoek, H. Larochelle, and R. P. Adams. Practical bayesian optimization of machine learning algorithms. In
   Advances in neural information processing systems, pages 2951–2959, 2012.
T. Tieleman and G. Hinton. Lecture 6.5-rmsprop: Divide the gradient by a running average of its recent
   magnitude. COURSERA: Neural Networks for Machine Learning, 2012.
H. van Hasselt. Double Q-learning. Advances in Neural Information Processing Systems, 23:2613–2621, 2010.
H. van Hasselt. Insights in Reinforcement Learning. PhD thesis, Utrecht University, 2011.
H. van Hasselt, A. Guez, and D. Silver. Deep reinforcement learning with Double Q-learning. AAAI, 2016.
Z. Wang, N. de Freitas, T. Schaul, M. Hessel, H. van Hasselt, and M. Lanctot. Dueling network architectures for
   deep reinforcement learning. In International Conference on Machine Learning, New York, NY, USA, 2016.
C. J. C. H. Watkins. Learning from delayed rewards. PhD thesis, University of Cambridge England, 1989.


Appendix
In this appendix, we introduce and analyze several extensions and variations, including normalizing
based on percentiles or minibatches. Additionally, we prove all propositions in the main text and the
appendix.

Experiment setup

For the experiments described in Section 4 in the main paper, we closely followed the setup described
in Mnih et al. [2015] and van Hasselt et al. [2016]. In particular, the Double DQN algorithm is
identical to that described by van Hasselt et al. The shown results were obtained by running the
trained agent for 30 minutes of simulated play (or 108,000 frames). This was repeated 100 times,
where diversity over different runs was ensured by a small probability of exploration on each step
(-greedy exploration with  = 0.01), as well as by performing up to 30 ‘no-op’ actions, as also used
and described by Mnih et al. In summary, the evaluation setup was the same as used by Mnih et al.,
except that we allowed more evaluation time per game (30 minutes instead of 5 minutes), as also
used by Wang et al. [2016].
The results in Figure 2 were obtained by normalizing the raw scores by first subtracting the score by
a random agent, and then dividing by the absolute difference between human and random agents,
such that
                                                scoreagent − scorerandom
                            scorenormalized ≡                             .
                                              |scorehuman − scorerandom |
The raw scores are given below, in Table 1.

Generalizing normalization by variance

We can change the variance of the normalized targets to influence the magnitudes of the updates. For
a desired standard deviation of s > 0, we can use
                                                p
                                                   νt − µ2t
                                         σt =               ,
                                                      s
with the updates for νt and µt as normal. It is straightforward to show that then a generalization of
Proposition 2 holds with a bound of
                                  s                           s
                                    1 − βt      Yt − µt         1 − βt
                              −s            ≤            ≤s            .
                                      βt           σt             βt
This additional parameter is for instance useful when we desire fast tracking in non-stationary
problems. We then want a large step size α, but without risking overly large updates.


                                                      10

## Page 11

s = 1, changing β                                                  β = 0.1, changing s
                                                                                                                                                        1.1
                             3000                     actual targets                                3000                  actual targets
                                                                                                                                                              s=0
                                                                                                                                                                 .1
                                                                                                                                                                             s=0
                                                                                                                                                                                .5          β = 0.001
                                                      β = 0.1, s = 1                                                      β = 0.1, s = 1                1.0
                                                      β = 0.5, s = 1                                                      β = 0.1, s = 1/3                        β = 0.01                  s = 2.5
                                                                                                                                                        0.9
                                                                                                                                                                                β




counts per bin of size 0.2                                             counts per bin of size 0.2
                                                                                                                                                                                 =
                                                                                                                                                                                     0.02

                             2000                                                                   2000                                                0.8
                                                                                                                                                                    1

                                                                                                                                             (Var)/s2
                                                                                                                                                        0.7       s=

                                                                                                                                                        0.6
                             1000                                                                   1000                                                0.5
                                                                                                                                                        0.4       β = 0.5

                                                                                                                                                        0.3
                               0                                                                      0
                                    −4     −2     0      2      4                                          −4     −2     0      2      4                      1          3       10            30
                                         (normalized) targets                                                   (normalized) targets                                    upper bound

Figure 2: The left plot shows histograms for 10,000 normally distributed targets with mean 1 and
standard deviation 2 (blue) and for normalized targets for β = 0.1 (green) and β = 0.5 (red). The
middle plot shows the same histograms, except that the histogram for β = 0.5 and s = 1 is replaced
by a histogram for β = 0.1 and s = 1/3 p  (red). The right plot shows the variance of the normalized
targets as a function of the upper bound s (1 − β)/β when we either change β while keeping s = 1
fixed (magenta curve) or we change s while keeping β = 0.01 fixed (black straight line).


The new parameter s may seem superfluous because increasing the normalization step size β also
reduces the hard bounds on the normalized targets. However, β additionally influences the distribution
of the normalized targets. The histograms in the left-most plot in Figure 2 show what happens when
we try to limit the magnitudes using only β. The red histogram shows normalized targets where the
unnormalized targets come from a normal distribution, shown in blue. The normalized targets are
contained in [−1, 1], but the distribution is very non-normal even though the actual targets are normal.
Conversely, the red histogram in the middle plot shows that the distribution remains approximately
normal if we instead use s to reduce the magnitudes. The right plot shows the effect on the variance
of normalized targets for either approach. When we change β while keeping s = 1 fixed, the variance
of the normalized targets can drop far below the desired variance of one (magenta curve). When we
use change s while keeping β = 0.01 fixed, the variance remains predictably at approximately s
(black line). The difference in behavior of the resulting normalization demonstrates that s gives us a
potentially useful additional degree of freedom.
Sometimes, we can simply roll the additional scaling s into the step size, such that without loss
of generality we can use s = 1 and decrease the step size to avoid overly large updates. However,
sometimes it is easier to separate the magnitude of the targets, as influenced by s, from the magnitude
of the updates, for instance when using an adaptive step-size algorithm. In addition, the introduction
of an explicit scaling s allows us to make some interesting connections to normalization by percentiles,
in the next section.

Adaptive normalization by percentiles

Instead of normalizing by mean and variance, we can normalize such that a given ratio p of normalized
targets is inside the predetermined interval. The per-output objective is then

                                         Y −µ
                                                         
                                     P          ∈ [−1, 1] = p .
                                           σ
For normally distributed targets, there is a direct correspondence to normalizing by means and
variance.
Proposition 4. If scalar targets {Yt }∞t=1 are distributed according to a normal distribution with
arbitrary finite mean and variance, then the objective P((Y  − µ)/σ ∈ [−1, 1]) = p is equivalent to
the joint objective E [Y − µ] = 0 and E σ −2 (Y − µ)2 = s2 with
                                                         

                                                          
                                                       1
                                        p = erf √            .
                                                        2s


                                                                                                                    11

## Page 12

For example, percentiles of p = 0.99 and p = 0.95 correspond to s ≈ 0.4 and s ≈ 0.5, respecticely.
Conversely, s = 1 corresponds to p ≈ 0.68. The fact only applies when the targets are normal. For
other distributions the two forms of normalization differ even in terms of their objectives.
                                                                                                  (n)
We now discuss a concrete algorithm to obtain normalization by percentiles. Let Yt denote order
                                                        (1)                (t)
statistics of the targets up to time t,3 such that Yt = mini {Yi }ti=1 , Yt = maxi {Yi }ti=1 , and
   ((t+1)/2)
Yt           = mediani {Yi }ti=1 . For notational simplicity, define n+ ≡ t+1 2 + p 2 and n
                                                                                   t−1        −
                                                                                                ≡
t+1
  2   − p t−1
           2  . Then, for data up to time t, the goal is
                  (n+ )                                                      (n− )
                Yt        − µt                                             Yt        − µt
                                 = −1 ,                 and                         = 1.
                     σt                                                     σt
Solving for σt and µt gives
                 1  (n+ )      (n− )
                                                                      1  (n+ )      (n− )
                                                                                            
           µt =      Yt    + Yt         ,         and            σt =      Yt     − Yt        .
                 2                                                     2
In the special case where p = 1 we get µt = 21 (maxi Yi + mini Yi ) and σt = 21 (maxi Yi − mini Yi ).
We are then guaranteed that all normalized targets fall in [−1, 1], but this could result in an overly
conservative normalization that is sensitive to outliers and may reduce the overall magnitude of the
updates too far. In other words, learning will then be safe in the sense that no updates will be too big,
but it may be slow because many updates may be very small. In general it is probably typically better
to use a ratio p < 1.
Exact order statistics are hard to compute online, because we would need to store all previous targets.
To obtain more memory-efficient online updates for percentiles we can store two values ytmin and
ytmax , which should eventually have the property that a proportion of (1 − p)/2 values is larger than
ytmax and a proportion of (1 − p)/2 values is smaller than ytmin , such that
                             P (Y > ytmax ) = P Y < ytmin = (1 − p)/2 .                             (6)
                                                           

This can be achieved asymptotically by updating ytmin and ytmax according to
                                                     1−p
                                                         
                 ytmax = yt−1
                          max               max
                              + βt I(Yt > yt−1  )−                                          and             (7)
                                                       2
                                                     1−p
                                                          
                 ytmin = yt−1
                          min               min
                              − βt I(Yt < yt−1  )−           ,                                              (8)
                                                       2
where the indicator function I(·) is equal to one when its argument is true and equal to zero otherwise.
                    P∞             P∞
Proposition 5. If t=1 βt and t=1 βt2 , and the distribution of targets is stationary, then the
updates in (7) converge to values such that (6) holds.
If the step size βt is too small it will take long for the updates to converge to appropriate values. In
practice, it might be better to let the magnitude of the steps depend on the actual errors, such that
the update takes the form of an asymmetrical least-squares update [Newey and Powell, 1987, Efron,
1991].

Online learning with minibatches

Online normalization by mean and variance with minibatches {Yt,1 , . . . , Yt,B } of size B can be
achieved by using the updates
                                                       B
                                                  1 X
                     µt = (1 − βt )µt−1 + βt          Yt,b , and
                                                  B
                                                      b=1
                             p
                                 νt − µ2t
                     σt =                   , where
                                   s
                                                      B
                                                  1 X 2
                     νt = (1 − βt )νt−1 + βt         Yt,b .
                                                  B
                                                      b=1
   3
     For non-integer x we can define Y     by either rounding x to an integer or, perhaps more appropriately, by
                                          (x)

linear interpolation between the values for the nearest integers.


                                                       12

## Page 13

Another interesting possibility is to update ytmin and ytmax towards the extremes of the minibatch such
that
                              ytmin = (1 − βt )yt−1
                                                min
                                                    + βt minb Yt,b ,     and                            (9)
                               max              max
                              yt = (1 − βt )yt−1 + βt maxb Yt,b ,
and then use
                    1 max                                                 1
             µt =     (y   + ytmin ) ,             and             σt = (ytmax − ytmin ) .
                    2 t                                                   2
The statistics of this normalization depend on the size of the minibatches, and there is an interesting
correspondence to normalization by percentiles.
Proposition 6. Consider minibatches {{Yt,1 , . . . , Yt,B }}∞t=1 ofP size B ≥ 2 whose
                                                                                   P elements are
drawn i.i.d. from a uniform distribution with support on [a, b]. If t βt = ∞ and t βt2 < ∞, then
in the limit the updates (9) converge to values such that (6) holds, with p = (B − 1)/(B + 1).

This fact connects the online minibatch updates (9) to normalization by percentiles. For instance, a
minibatch size of B = 20 would correspond roughly to online percentile updates with p = 19/21 ≈
0.9 and, by Proposition 4, to a normalization by mean and variance with a s ≈ 0.6. These different
normalizations are not strictly equivalent, but may behave similarly in practice.
Proposition 6 quantifies an interesting correspondence between minibatch updates and normalizing by
percentiles. Although the fact as stated holds only for uniform targets, the proportion of normalized
targets in the interval [−1, 1] more generally becomes larger when we increase the minibatch size,
just as when we increase p or decrease s, potentially resulting in better robustness to outliers at the
possible expense of slower learning.

A note on initialization

When using constant step sizes it is useful to be aware of the start of learning, to trust the data rather
than arbitrary initial values. This can be done by using a step size as defined in the following fact.
Proposition 7. Consider a recency-weighted running average z̄t updated from a stream of data
     t=1 using z̄t = (1 − βt )z̄t−1 + βt Zt , with βt defined by
{Zt }∞
                                       βt = β(1 − (1 − β)t )−1 .                                       (10)
Then 1) the relative weights of the data in Zt are the same as when using a constant step size β, and
2) the estimate z̄t does not depend on the initial value z̄0 .

A similar result was derived to remove the effect of the initialization of certain parameters by Kingma
and Ba [2014] for a stochastic optimization algorithm called Adam. In that work, the initial values are
assumed to be zero and a standard exponentially weighted average is explicitly computed and stored,
and then divided by a term analogous to 1 − (1 − β)t . The step size (10) corrects for any initialization
in place, without storing auxiliary variables, but for the rest the method and its motivation are very
similar.
Alternatively, it is possible to initialize the normalization safely, by choosing a scale that is relatively
high initially. This can be beneficial when at first the targets are relatively small and noisy. If we
would then use the step size in (10), the updates would treat these initial observations as important,
and would try to fit our approximating function to the noise. A high initialization (e.g., ν0 = 104
or ν0 = 106 ) would instead reduce the effect of the first targets on the learning updates, and would
instead use these only to find an appropriate normalization. Only after finding this normalization the
actual learning would then commence.

Deep Pop-Art

Sometimes it makes sense to apply the normalization not to the output of the network, but at a lower
level. For instance, the ith output of a neural network with a soft-max on top can be written
                                                 e[Whθ (X)+b]i
                                     gθ,i (X) = P [Wh (X)+b] ,
                                                 je
                                                        θ      j




                                                    13

## Page 14

where W is the weight matrix of the last linear layer before the soft-max. The actual outputs are
already normalized by using the soft-max, but the outputs Whθ (X) + b of the layer below the
soft-max may still benefit from normalization. To determine the targets to be normalized, we can
either back-propagate the gradient of our loss through the soft-max or invert the function.
More generally, we can consider applying normalization at any level of a hierarchical non-linear
function. This seems a promising way to counteract undesirable characteristics of back-propagating
gradients, such as vanishing or exploding gradients [Hochreiter, 1998].
In addition, normalizing gradients further down in a network can provide a straightforward way
to combine gradients from different sources in more complex network graphs than a standard
feedforward multi-layer network. First, the normalization allows us to normalize the gradient
from each source separately before merging gradients, thereby avoiding one source to fully drown
out any others and allowing us to weight the gradients by actual relative importance, rather than
implicitly relying on the current magnitude of each as a proxy for this. Second, the normalization can
prevent undesirably large gradients when many gradients come together at one point of the graph, by
normalizing again after merging gradients.


Proofs

Proposition 1. Consider a function f : Rn → Rk defined by

                          fθ,Σ,µ,W,b (x)      ≡   Σ (Whθ (x) + b) + µ ,

where hθ : Rn → Rm is any non-linear function of x ∈ Rn , Σ is a k × k matrix, µ and b are
k-element vectors, and W is a k × m matrix. Consider any change of the scale and shift parameters
from Σ to Σ2 and from µ to µ2 , where Σ2 is non-singular. If we then additionally change the
parameters W and b to W2 and b2 , defined by

            W2 = Σ−1
                  2 ΣW                      and             b2 = Σ−1
                                                                  2 (Σb + µ − µ2 ) ,


then the outputs of the unnormalized function f are preserved precisely in the sense that

                          fθ,Σ,µ,W,b (x) = fθ,Σ2 ,µ2 ,W2 ,b2 (x) ,         ∀x .



Proof. The stated result follows from

             fθ,Σ2 ,µ2 ,W2 ,b2 (x) = Σ2 gθ,W2 ,b2 (x) + µ2
                                   = Σ2 (W2 hθ (x) + b2 ) + µ2
                                = Σ2 Σ−1            −1
                                                                    
                                      2 ΣWhθ (x) + Σ2 (Σb + µ − µ2 ) + µ2
                                = (ΣWhθ (x) + Σb + µ − µ2 ) + µ2
                                = ΣWhθ (x) + Σb + µ
                                = Σgθ,W,b (x) + µ
                                = fθ,Σ,µ,W,b (x) .

Proposition 2. When using updates (4) to adapt the normalization parameters σ and µ, the normal-
ized target σt−1 (Yt − µt ) is bounded for all t by
                                   s                        s
                                       1 − βt   Yt − µt         1 − βt
                               −              ≤         ≤              .
                                         βt        σt             βt


                                                  14

## Page 15

Proof.
                            2                                    2
                  Yt − µt            Yt − (1 − βt )µt−1 − βt Yt
                                    
                                 =
                     σt                           σt
                                   (1 − βt )2 (Yt − µt−1 )2
                                 =
                                           νt − µ2t
                                                 (1 − βt )2 (Yt − µt−1 )2
                                 =                                                  2
                                   (1 − βt )νt−1 + βt Yt2 − ((1 − βt )µt−1 + βt Yt )
                                                    (1 − βt )2 (Yt − µt−1 )2
                                 =
                                   (1 − βt ) νt−1 + βt Yt2 − (1 − βt )µ2t−1 − 2βt µt−1 Yt
                                                                                          

                                                (1 − βt )(Yt − µt−1 )2
                                 =
                                     νt−1 + βt Yt2 − (1 − βt )µ2t−1 − 2βt µt−1 Yt
                                               (1 − βt )(Yt − µt−1 )2
                                 ≤
                                   µt−1 + βt Yt2 − (1 − βt )µ2t−1 − 2βt µt−1 Yt
                                    2

                                       (1 − βt )(Yt − µt−1 )2
                                 =
                                   βt Yt2 + βt µ2t−1 − 2βt µt−1 Yt
                                   (1 − βt )(Yt − µt−1 )2
                                 =
                                      βt (Yt − µt−1 )2
                                   (1 − βt )
                                 =           ,
                                      βt
The inequality follows from the fact that νt−1 ≥ µ2t−1 .

Proposition 3. Consider two functions defined by
                             fθ,Σ,µ,W,b (x) = Σ(Whθ (x) + b) + µ , and
                                 fθ,W,b (x) = Whθ (x) + b ,
where hθ is the same differentiable function in both cases, and the functions are initialized identically,
using Σ0 = I and µ = 0, and the same initial θ0 , W0 and b0 . Consider updating the first function
using Algorithm 1 and the second using Algorithm 2. Then, for any sequence of non-singular scales
{Σt }∞t=1 and shifts {µt }t=1 , the algorithms are equivalent in the sense that 1) the sequences {θt }t=0
                          ∞                                                                           ∞

are identical, 2) the outputs of the functions are identical, for any input.

Proof. Let θt1 and θt2 denote the parameters of hθ for Algorithms 1 and 2, respectively. Similarly,
let W1 and b1 be parameters of the first function, while W2 and b2 are parameters of the second
function. It is enough to show that single updates of both Algorithms 1 and 2 from the same starting
points have equivalent results. That is, if
                                           2      1
                                         θt−1  = θt−1  , and
                        fθt−1
                          2     2
                              ,Wt−1 ,b2t−1 (x) = fθt−1
                                                   1                 1
                                                       ,Σt−1 ,µt−1 ,Wt−1 ,b1t−1 (x) ,

then it must follow that
                                                     θt2 = θt1 , and
                                     fθt2 ,Wt2 ,b2t (x) = fθt1 ,Σt ,µt ,Wt1 ,b1t (x) ,

where the quantities θ 2 , W2 , and b2 are updated with Algorithm 2 and quantities θ 1 , W1 , and b1
are updated with Algorithm 1. We do not require Wt2 = Wt1 or b2t = b1t , and indeed these quantities
will generally differ.
We use the shorthands ft1 and ft2 for the first and second function, respectively. First, we show that
Wt1 = Σ−1t Wt , for all t. For t = 0, this holds trivially because W0 = W0 = W0 , and Σ0 = I.
              2                                                        1       2
                             −1
Now assume that Wt−1 = Σt−1 Wt−1 . Let δt = Yt − ft (Xt ) be the unnormalized error at time t.
                    1                2                     1



                                                           15

## Page 16

Then, Algorithm 1 results in
                           Wt1 = Σ−1      1         −1
                                  t Σt−1 Wt−1 + αΣt δt gθt−1 (Xt )
                                                                    >

                               = Σ−1        1
                                               + αδt gθt−1 (Xt )>
                                                                  
                                  t  Σt−1 Wt−1
                               = Σ−1   2
                                          + αδt gθt−1 (Xt )>
                                                             
                                  t  Wt−1
                                = Σ−1 2
                                   t Wt .

Similarly, b10 = Σ−1                          −1
                  0 (b0 − µ0 ) and if bt−1 = Σt−1 (bt−1 − µt−1 ) then
                      2                1            2


                           b1t = Σ−1       1                     −1
                                  t (Σt−1 bt−1 + µt−1 − µt ) + αΣt δt
                               = Σ−1  2              −1
                                  t (bt−1 − µt ) + αΣt δt
                               = Σ−1  2
                                  t (bt−1 − µt + αδt )
                               = Σ−1  2
                                  t (bt − µt ) .

Now, assume that θt−1
                  1      2
                      = θt−1 . Then,

                               θt1 = θt−1
                                      1           1
                                          + αJt (Wt−1 )> Σ−1
                                                          t δ
                                      2
                                   = θt−1 + αJt (Σ−1   2    > −1
                                                  t−1 Wt−1 ) Σt δ
                                   = θt2 .

As θ01 = θ02 by assumption, θt1 = θt2 for all t.
Finally, we put everything together and note that f01 = f02 and that
                        ft1 (x) = Σt (Wt1 hθt1 (x) + b1t ) + µt
                               = Σt (Σ−1 2             −1 2
                                      t Wt hθt2 (x) + Σt (bt − µt )) + µt

                               = Wt2 hθt2 (x) + b2t
                               = ft2 (x) ∀x, t .
Proposition 4. If the targets {Yt }∞
                                   t=1 are distributed according to a normal distribution with arbitrary
finite mean and variance, then the  objective P(σ  −1
                                                   (Y   − µ) ∈ [−1, 1]) = p is equivalent to the joint
objective E [Y − µ] = 0 and E σ (Y − µ) = s2 for
                                 −2            2

                                                            
                                                         1
                                          p = erf √
                                                          2s

Proof. For any µ and σ, the normalized targets are distributed according to a normal distribution
because the targets themselves are normally distributed and the normalization is an affine transforma-
tion.
   √ For a normal distribution with mean zero and variance v, the values 1 and −1 are both exactly
1/ v√standard deviations
                     √     from the mean, implying that the ratio of data between these points is
Φ(1/ v) − Φ(−1/ v), where
                                                            
                                            1              x
                                   Φ(x) =       1 + erf   √
                                            2               2
is the standard normal cumulative distribution. The normalization by mean and variance is then
equivalent to a normalization by percentiles with a ratio p defined by
                                   √              √
                      p = Φ(1/ v) − Φ(−1/ n)
                                                                     
                            1              1          1                1
                       =        1 + erf   √        −      1 + erf −   √
                            2               2v        2                 2v
                                     
                                   1
                       = erf √           ,
                                   2v
where we used the fact that erf is odd, such that erf(x) = − erf(−x).


                                                   16

## Page 17

P∞              P∞
Proposition 5. If      t=1 βt and      t=1 βt , and the distribution of targets is stationary, then the
                                            2

updates
                                                          1−p
                                                             
                         ytmax = yt−1
                                  max              max
                                      + βt I(Yt > yt−1 )−         and
                                                           2
                                                          1−p
                                                             
                         ytmin = yt−1
                                  min              min
                                      − βt I(Yt < yt−1 )−       ,
                                                           2
converge to values such that
                                                            1−p
                               P (Y > ytmax ) = P Y < ytmin =    .
                                                              2

Proof. Note that
                        E ytmax = yt−1
                                   max
                                         ⇐⇒ E [I(Y > ytmax )] = (1 − p)/2
                                      

                                           ⇐⇒ P (Y > ytmax ) = (1 − p)/2 ,
so this is a fixed point of the update. Note further that the variance of the stochastic update is finite,
and that the expected direction of the updates is towards the fixed point, so that this P
                                                                                        fixed point is an
                                                                                            ∞
attractor. The conditions on the step sizes P ensure that the fixed point is reachable ( t=1 βt = ∞)
                                                ∞
and that we converge upon it in the limit ( t=1 βt < ∞). For more detail and weaker conditions,
                                                      2

we refer to reader to the extensive literature on stochastic approximation [Robbins and Monro, 1951,
Kushner and Yin, 2003]. The proof for the update for ytmin is exactly analogous.
Proposition 6. Consider minibatches {{Yt,1 , . . . , Yt,B }}∞
                                                            t=1 ofP size B ≥ 2 whose
                                                                                 P elements are
drawn i.i.d. from a uniform distribution with support on [a, b]. If t βt = ∞ and t βt2 < ∞, then
in the limit the updates
                               ytmin = (1 − βt )yt−1
                                                 min
                                                     + βt minb Yt,b ,    and
                                max              max
                               yt = (1 − βt )yt−1 + βt maxb Yt,b
converge to values such that
                            P (Y > ytmax ) = P Y < ytmin = (1 − p)/2 ,
                                                        

with p = (B − 1)/(B + 1).

Proof. Because of the conditions on the step size, the quantities ytmin and ytmax will converge to the
expected value for the minimum and maximum of a set of B i.i.d. random variables. The cumulative
distribution function (CDF) for the maximum of B i.i.d. random variables with CDF F (x) is F (x)B ,
since
                                                 YB
                         P (x < max1≤b≤B Yb ) =       P (x < Yb ) = F (x)B
                                                       b=1
The CDF for a uniform random variables with support on [a, b] is
                                                if x < a,
                                       
                                        0
                              F (x) =     x−a
                                                if a ≤ x ≤ b,
                                        1b−a if x > b.

Therefore,
                                                                     if x < a,
                                                   
                                                    0
                                                               B
                       P (x ≤ max1≤b≤B Yb ) =             x−a
                                                          b−a        if a ≤ x ≤ b,
                                                                     if x > b.
                                                   
                                                  1
                                                   
The associated expected value can then be calculated to be
                                                              B
                                E [max1≤b≤B Yb ] = a +           (b − a) ,
                                                             B+1
so that a fraction of B+1
                       1
                           of samples will be larger than this value. Through a similar reasoning, an
additional fraction of B+1
                         1
                            will be smaller than the minimum, and a ratio of p = B−1
                                                                                 B+1 will on average
fall between these values.


                                                    17

## Page 18

Proposition 7. Consider a weighted running average xt updated from a stream of data {Zt }∞      t=1
using
                                        (1 − βt )xt−1 + βt Zt ,
with
                                                    β
                                         βt ≡               ,
                                               1 − (1 − β)t
where β is a constant. Then 1) the relative weights of the data in xt are the same as when only the
constant step size β is used, and 2) the average does not depend on the initial value x0 .

Proof. The point of the fact is to show that
                                             µβt − (1 − β)t µ0
                                      µt =                     ,     ∀t ,                      (11)
                                                1 − (1 − β)t
where
                                     µβt = (1 − β)µβt−1 + βZt ,       ∀t ,
and where µ0 = µβ0 . Note that µt as defined by (11) exactly removes the contribution of the initial
value µ0 , which at time t have weight (1 − β)t in the exponential moving average µβt , and then
renormalizes the remaining value by dividing by 1 − (1 − β) , such that the relative weights of the
                                                              t

observed samples {Zt }∞
                      t=1 is conserved.
If (11) holds for µt−1 , then
                                                   
                                          β                           β
                      µt = 1 −                          µt−1 +                Yt
                                     1 − (1 − β)t                1 − (1 − β)t
                                                  β
                                                  µt−1 − (1 − β)t−1 µ0
                            
                                         β
                        =       1−
                                   1 − (1 − β) t     1 − (1 − β)t−1
                                       β
                                +              Yt
                                  1 − (1 − β)t
                                                    β
                            1 − (1 − β)t − β µt−1 − (1 − β)t−1 µ0
                        =
                              1 − (1 − β)t      1 − (1 − β)t−1
                                      β
                              +              Yt
                                1 − (1 − β)t
                                                      β
                            (1 − β)(1 − (1 − β)t−1 ) µt−1 − (1 − β)t−1 µ0
                        =
                                  1 − (1 − β)t          1 − (1 − β)t−1
                                      β
                              +              Yt
                                1 − (1 − β)t
                            (1 − β)(µβt−1 − (1 − β)t−1 µ0 )        β
                        =                                   +              Yt
                                    1 − (1 − β)t              1 − (1 − β)t
                            (1 − β)µβt−1 + βYt − (1 − β)t µ0
                        =
                                      1 − (1 − β)t
                            µβt − (1 − β)t µ0
                        =                     ,
                               1 − (1 − β)t
so that then (11) holds for µt . Finally, verify that µ1 = Y1 . Therefore, (11) holds for all t by
induction.




                                                        18

## Page 19

Game                     Random      Human     Double DQN    Double DQN with Pop-Art
    Alien                     227.80    7127.70       3747.70                   3213.50
    Amidar                      5.80    1719.50       1793.30                     782.50
    Assault                   222.40     742.00        5393.20                 9011.60
    Asterix                   210.00    8503.30       17356.50               18919.50
    Asteroids                 719.10   47388.70         734.70                 2869.30
    Atlantis                12850.00   29028.10     106056.00               340076.00
    Bank Heist                 14.20     753.10        1030.60                 1103.30
    Battle Zone              2360.00   37187.50     31700.00                    8220.00
    Beam Rider                363.90   16926.50     13772.80                    8299.40
    Berzerk                   123.70    2630.40       1225.40                   1199.60
    Bowling                    23.10     160.70          68.10                   102.10
    Boxing                      0.10      12.10          91.60                    99.30
    Breakout                    1.70      30.50        418.50                     344.10
    Centipede                2090.90   12017.00        5409.40               49065.80
    Chopper Command           811.00    7387.80       5809.00                     775.00
    Crazy Climber           10780.50   35829.40     117282.00               119679.00
    Defender                 2874.50   18688.90     35338.50                   11099.00
    Demon Attack              152.10    1971.00       58044.20               63644.90
    Double Dunk              −18.60     −16.40          −5.50                    −11.50
    Enduro                      0.00     860.50        1211.80                 2002.10
    Fishing Derby            −91.70     −38.70           15.50                    45.10
    Freeway                     0.00      29.60          33.30                    33.40
    Frostbite                  65.20    4334.70        1683.30                 3469.60
    Gopher                    257.60    2412.50       14840.80               56218.20
    Gravitar                  173.00    3351.40         412.00                   483.50
    H.E.R.O.                 1027.00   30826.40     20130.20                   14225.20
    Ice Hockey               −11.20        0.90         −2.70                     −4.10
    James Bond                 29.00     302.80       1358.00                     507.50
    Kangaroo                   52.00    3035.00       12992.00               13150.00
    Krull                    1598.00    2665.50        7920.50                 9745.10
    Kung-Fu Master            258.50   22736.30       29710.00               34393.00
    Montezuma’s Revenge         0.00    4753.30           0.00                      0.00
    Ms. Pacman                307.30    6951.60        2711.40                 4963.80
    Name This Game           2292.30    8049.00       10616.00               15851.20
    Phoenix                   761.40    7242.60     12252.50                    6202.50
    Pitfall                 −229.40     6463.70        −29.90                     −2.60
    Pong                     −20.70       14.60         20.90                      20.60
    Private Eye                24.90   69571.30         129.70                   286.70
    Q*Bert                    163.90   13455.00     15088.50                    5236.80
    River Raid               1338.50   17118.00     14884.50                   12530.80
    Road Runner                11.50    7845.00       44127.00               47770.00
    Robotank                    2.20      11.90         65.10                      64.30
    Seaquest                   68.40   42054.70     16452.70                   10932.30
    Skiing                 −17098.10   −4336.90     −9021.80                 −13585.10
    Solaris                  1236.30   12326.70        3067.80                 4544.80
    Space Invaders            148.00    1668.70        2525.50                 2589.70
    Star Gunner               664.00   10250.00     60142.00                      589.00
    Surround                 −10.00        6.50          −2.90                    −2.50
    Tennis                   −23.80      −8.30         −22.80                     12.10
    Time Pilot               3568.00    5229.20       8339.00                   4870.00
    Tutankham                  11.40     167.60        218.40                     183.90
    Up and Down               533.40   11693.20     22972.20                   22474.40
    Venture                     0.00    1187.50          98.00                 1172.00
    Video Pinball           16256.90   17667.90    309941.90                   56287.00
    Wizard of Wor             563.50    4756.50       7492.00                     483.00
    Yars Revenge             3092.90   54576.90       11712.60               21409.50
    Zaxxon                     32.50    9173.30       10163.00               14402.00
Table 1: Raw scores for a random agent, a human tested, Double DQN as described by van Hasselt
et al. [2016], and Double DQN with Pop-Art and no reward clipping on 30 minutes of simulated
play (108,000 frames). The random, human, and Double DQN scores are all taken from Wang et al.
[2016].



                                             19
