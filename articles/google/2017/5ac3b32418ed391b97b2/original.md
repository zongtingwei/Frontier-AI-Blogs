# The Predictron: End-To-End Learning and Planning

Source: https://arxiv.org/pdf/1612.08810

## Page 1

The Predictron: End-To-End Learning and Planning


                                                David Silver * 1 Hado van Hasselt * 1 Matteo Hessel * 1 Tom Schaul * 1 Arthur Guez * 1 Tim Harley 1
                                                  Gabriel Dulac-Arnold 1 David Reichert 1 Neil Rabinowitz 1 Andre Barreto 1 Thomas Degris 1


                                                                  Abstract                              (Oh et al., 2015; Chiappa et al., 2016); but are yet to sur-
                                               One of the key challenges of artificial intelli-         pass state-of-the-art model-free methods in challenging RL
                                                                                                        domains with raw inputs (e.g., Mnih et al., 2015; 2016; Lil-




arXiv:1612.08810v3 [cs.LG] 20 Jul 2017
                                               gence is to learn models that are effective in the
                                               context of planning. In this document we intro-          licrap et al., 2016).
                                               duce the predictron architecture. The predictron         In this paper we introduce a new architecture, which we
                                               consists of a fully abstract model, represented by       call the predictron, that integrates learning and planning
                                               a Markov reward process, that can be rolled for-         into one end-to-end training procedure. At every step, a
                                               ward multiple “imagined” planning steps. Each            model is applied to an internal state, to produce a next
                                               forward pass of the predictron accumulates in-           state, reward, discount, and value estimate. This model
                                               ternal rewards and values over multiple plan-            is completely abstract and its only goal is to facilitate ac-
                                               ning depths. The predictron is trained end-to-           curate value prediction. For example, to plan effectively
                                               end so as to make these accumulated values ac-           in a game, an agent must be able to predict the score. If
                                               curately approximate the true value function. We         our model makes accurate predictions, then an optimal plan
                                               applied the predictron to procedurally generated         with respect to our model will also be optimal for the un-
                                               random mazes and a simulator for the game of             derlying game – even if the model uses a different state
                                               pool. The predictron yielded significantly more          space (e.g., abstract representations of enemy positions, ig-
                                               accurate predictions than conventional deep neu-         noring their shapes and colours), action space (e.g., high-
                                               ral network architectures.                               level actions to move away from an enemy), rewards (e.g.,
                                                                                                        a single abstract step could have a higher value than any
                                                                                                        real reward), or even time-step (e.g., a single abstract step
                                         1. Introduction                                                could “jump” the agent to the end of a corridor). All we re-
                                                                                                        quire is that trajectories through the abstract model produce
                                         The central idea of model-based reinforcement learning is
                                                                                                        scores that are consistent with trajectories through the real
                                         to decompose the RL problem into two subproblems: learn-
                                                                                                        environment. This is achieved by training the predictron
                                         ing a model of the environment, and then planning with this
                                                                                                        end-to-end, so as to make its value estimates as accurate as
                                         model. The model is typically represented by a Markov
                                                                                                        possible.
                                         reward process (MRP) or decision process (MDP). The
                                         planning component uses this model to evaluate and se-         An ideal model could generalise to many different predic-
                                         lect among possible strategies. This is typically achieved     tion tasks, rather than overfitting to a single task; and could
                                         by rolling forward the model to construct a value func-        learn from a rich variety of feedback signals, not just a
                                         tion that estimates cumulative reward. In prior work, the      single extrinsic reward. We therefore train the predictron
                                         model is trained essentially independently of its use within   to predict a host of different value functions for a variety
                                         the planner. As a result, the model is not well-matched        of pseudo-reward functions and discount factors. These
                                         with the overall objective of the agent. Prior deep rein-      pseudo-rewards can encode any event or aspect of the en-
                                         forcement learning methods have successfully constructed       vironment that the agent may care about, e.g., staying alive
                                         models that can unroll near pixel-perfect reconstructions      or reaching the next room.
                                           *
                                             Equal contribution 1 DeepMind, London.   Correspon-        We focus upon the prediction task: estimating value func-
                                         dence to: David Silver <davidsilver@google.com>, Hado          tions in MRP environments with uncontrolled dynamics.
                                         van Hasselt <hado@google.com>, Matteo Hessel <mt-              In this case, the predictron can be implemented as a deep
                                         thss@google.com>, Tom Schaul <schaul@google.com>,              neural network with an MRP as a recurrent core. The pre-
                                         Arthur Guez <aguez@google.com>.
                                                                                                        dictron unrolls this core multiple steps and accumulates re-
                                         Proceedings of the 34 th International Conference on Machine   wards into an overall estimate of value.
                                         Learning, Sydney, Australia, PMLR 70, 2017. Copyright 2017
                                         by the author(s).                                              We applied the predictron to procedurally generated ran-

## Page 2

The Predictron: End-To-End Learning and Planning

dom mazes, and a simulated pool domain, directly from            model s0 , r, γ = m(s, β) that maps from internal state s to
pixel inputs. In both cases, the predictron significantly out-   subsequent internal state s0 , internal rewards r, and inter-
performed model-free algorithms with conventional deep           nal discounts γ . Third, a value function v that outputs in-
network architectures; and was much more robust to archi-        ternal values v = v(s) representing the remaining internal
tectural choices such as depth.                                  return from internal state s onwards. The predictron is ap-
                                                                 plied by unrolling its model m multiple “planning” steps to
2. Background                                                    produce internal rewards, discounts and values. We use su-
                                                                 perscripts •k to indicate internal steps of the model (which
We consider environments defined by an MRP with states           have no necessary connection to time steps •t of the en-
s ∈ S. The MRP is defined by a function, s0 , r, γ =             vironment). Finally, these internal rewards, discounts and
p(s, α), where s0 is the next state, r is the reward, and γ      values are combined together by an accumulator into an
is the discount factor, which can for instance represent the     overall estimate of value g. The whole predictron, from
non-termination probability for this transition. The process     input state s to output, may be viewed as a value function
may be stochastic, given IID noise α.                            approximator for external targets (i.e., the returns in the real
                                                                 environment). We consider both k-step and λ-weighted ac-
The return of an MRP is the cumulative discounted re-
                                                                 cumulators.
ward over a single trajectory, gt = rt+1 + γt+1 rt+2 +
γt+1 γt+2 rt+3 + ... , where γt can vary per time-step. We       The k-step predictron rolls its internal model forward k
consider a generalisation of the MRP setting that includes       steps (Figure 1a). The 0-step predictron return (henceforth
vector-valued rewards r, diagonal-matrix discounts γ , and       abbreviated as preturn) is simply the first value g0 = v0 ,
vector-valued returns g; definitions are otherwise identi-       the 1-step preturn is g1 = r1 +γ 1 v1 . More generally, the k-
cal to the above. We use this bold font notation to closely      step predictron return gk is the internal return obtained by
match the more familiar scalar MRP case; the majority of         accumulating k model steps, plus a discounted final value
the paper can be comfortably understood by reading all re-       vk from the kth step:
wards as scalars, and all discount factors as scalar and con-
stant, i.e., γt = γ.
The value function of an MRP p is the expected return from          gk = r1 + γ 1 (r2 + γ 2 (. . . + γ k−1 (rk + γ k vk ) . . .))
state s, vp (s) = Ep [gt | st = s]. In the vector case, these
are known as general value functions (Sutton et al., 2011).      The λ-predictron combines together many k-step preturns.
We will say that a (general) value function v(·) is consistent   Specifically, it computes a diagonal weight matrix λ k from
with environment p if and only if v = vp which satisfies the     each internal state sk . The accumulator uses weights
following Bellman equation (Bellman, 1957),                      λ 0 , ..., λ K to aggregate over k-step preturns g0 , ..., gK and
                                                                 output a combined value that we call the λ-preturn gλ ,
               vp (s) = Ep [r + γ vp (s0 ) | s] .         (1)
                                                                                                  K
                                                                                                  X
In model-based reinforcement learning (Sutton & Barto,                                   gλ =           w k gk                  (2)
1998), an approximation m ≈ p to the environment is                                               k=0
learned. In the uncontrolled setting this model is normally
an MRP s0 , r, γ = m(s, β) that maps from state s to sub-                         
                                                                                         k
                                                                                           Qk−1 j
sequent state s0 and additionally outputs rewards r and dis-                      (1 − λ ) j=0 λ
                                                                                                                if k < K
                                                                          wk =                                                  (3)
counts γ ; the model may be stochastic given an IID source                        QK−1
                                                                                  
of noise β. A (general) value function vm (·) is consistent                            j=0   λj
                                                                                             λ                   otherwise.
with model m (or valid, (Sutton, 1995)), if and only if it
                                                                 where 1 is the identity matrix. This λ-preturn is analogous
satisfies a Bellman equation vm (s) = Em [r + γ vm (s0 ) | s]
                                                                 to the λ-return in the forward-view TD(λ) algorithm (Sut-
with respect to model m. Conventionally, model-based RL
                                                                 ton, 1988; Sutton & Barto, 1998). It may also be com-
methods focus on finding a value function v that is consis-
                                                                 puted by a backward accumulation through intermediate
tent with a separately learned model m.
                                                                 steps gk,λ ,

                                                                    gk,λ = (1 − λ k )vk + λ k rk+1 + γ k+1 gk+1,λ , (4)
                                                                                                                    
3. Predictron architecture
The predictron is composed of four main components.              where gK,λ = vK , and then using gλ = g0,λ . Com-
First, a state representation s = f (s) that encodes raw in-     putation in the λ-predictron operates in a sweep, iterating
put s (this could be a history of observations, in partially     first through the model from k = 0 . . . K and then back
observed settings, for example when f is a recurrent net-        through the accumulator from k = K . . . 0 in a single “for-
work) into an internal (abstract, hidden) state s. Second, a     ward” pass of the network (see Figure 1b). Each λ k weight

## Page 3

The Predictron: End-To-End Learning and Planning
                                            a) k-step predictron
                                                                                                                                 b) λ-predictron
                                                                                                                                                           
                                                                               ...
                                                                                 O                                       ...
                                                                                                                           O                              ...

                                                                                           9                                           9r
                                                                                                                                            2
                                                                                                                                                                γ 2 λ2
                                                                                                                                                 λ2
                                                                                          / v2        /+                               / v2             &/ 
                                      ...
                                        O                                      sO2                                       sO2                          2
                                                                                                                                                          +
                                                                                                                                                1−λ
                                                     9                                    9r
                                                                                               1
                                                                                                           γ   1
                                                                                                                                       9r
                                                                                                                                            1
                                                                                                                                                                γ 1 λ1
                                                                                                                                                 λ1
                                                   / v1         /+                         /          %                               / v1               &/ 
          ...
            O                          sO1                                     sO1                     +                 sO1                          1
                                                                                                                                                            +
                                                                                                                                                1−λ
                     9                              9r
                                                      0
                                                                     γ0                   9r
                                                                                            0
                                                                                                           γ0                          9r
                                                                                                                                          0
                                                                                                                                                                γ 0 λ0
                                                                                                                                                 λ0
                    / v0       /+                    /          %                         /          %                               / v0               &/ 
          sO0                          sO0                       +             sO0                     +                 sO0                          0
                                                                                                                                                            +
                                                                                                                                                1−λ

                                                                                                                                                        
           s                   g0       s                           g1          s                     g2                  s                               gλ

Figure 1. a) The k-step predictron architecture. The first three columns illustrate 0, 1 and 2-step pathways through the predictron. The
0-step preturn reduces to standard model-free value function approximation; other preturns “imagine” additional steps with an internal
model. Each pathway outputs a k-step preturn gk that accumulates discounted rewards along with a final value estimate. In practice all
k-step preturns are computed in a single forward pass. b) The λ-predictron architecture. The λ-parameters gate between the different
preturns. The output is a λ-preturn gλ that is a mixture over the k-step preturns. For example, if λ 0 = 1, λ 1 = 1, λ 2 = 0 then we
recover the 2-step preturn, gλ = g2 . Discount factors γ k and λ-parameters λ k are dependent on state sk ; this dependence is not shown
in the figure.


acts as a gate on the computation of the λ-preturn: a value                          date the joint parameters θ, we can uniformly average the
of λ k = 0 will truncate the λ-preturn at layer k, while a                           losses on the individual preturns gk ,
value of λ k = 1 will utilise deeper layers based on ad-
ditional steps of the model m; the final weight is always                                                K
                                                                                                       1 X                        2
                                                                                           L0:K =          Ep [g | s] − Em gk | s
                                                                                                                          
λ K = 0. The individual λ k weights may depend on the                                                                                ,
                                                                                                      2K
corresponding abstract state sk and can differ per predic-                                                         k=0
tion. This enables the predictron to compute to an adaptive                                ∂l0:K   1 X         ∂gkK
depth (Graves, 2016) depending on the internal state and                                         =     g − gk       .                                                    (6)
                                                                                            ∂θ     K            ∂θ
learning dynamics of the network.                                                                                  k=0


                                                                                     Alternatively, we could weight each loss by the usage
4. Predictron learning updates                                                       wk of the corresponding preturn, such that the gradient is
                                                                                     PK                 k
We first consider updates that optimise the joint parameters                           k=0 w
                                                                                              k
                                                                                                 g − gk ∂g
                                                                                                         ∂θ .
θ of the state representation, model, and value function.
                                                                                     In the λ-predictron, the λ k weights (that determine the rel-
We begin with the k-step predictron. We update the k-step
                                                                                     ative weighting wk of the k-step preturns) depend on addi-
preturn gk towards a target outcome g, e.g. the Monte-
                                                                                     tional parameters η, which are updated so as to minimise a
Carlo return from the real environment, by minimising a
                                                                                     mean-squared error loss Lλ ,
mean-squared error loss,
                1                        2                                                              1                        2
                                                                                                   Lλ =    Ep [g | s] − Em gλ | s
                                                                                                                           
           Lk =   Ep [g | s] − Em gk | s
                                 
                                            .                                                                                        .
                2                                                                                        2
                                                                                                      λ                λ
           ∂lk           ∂gk                                                                      ∂l             ∂g
               = g − gk        .                                         (5)                            = g − gλ         .                                               (7)
           ∂θ              ∂θ                                                                      ∂η               ∂η
                           2
where lk = 21 g − gk is the sample loss. We can use
the gradient of the sample loss to update parameters, e.g.,                          In summary, the joint parameters θ of the state representa-
by stochastic gradient descent. For stochastic models, in-                           tion f , the model m, and the value function v are updated
                                  k                                                  to make each of the k-step preturns gk more similar to the
dependent samples of gk and ∂g  ∂θ are required for unbiased                         target g, and the parameters η of the λ-accumulator are
samples of the gradient of Lk .
                                                                                     updated to learn the weights wk so that the aggregate λ-
The λ-predictron combines many k-step preturns. To up-                               preturn gλ becomes more similar to the target g.

## Page 4

The Predictron: End-To-End Learning and Planning

4.1. Consistency updates
In model-based reinforcement learning architectures such
as Dyna (Sutton, 1990), value functions may be updated
using both real and imagined trajectories. The refinement
of value estimates based on these imagined trajectories is
often referred to as planning. A similar opportunity arises
in the context of the predictron. Each rollout of the predic-
tron generates a trajectory in abstract space, alongside with
rewards, discounts and values. Furthermore, the predictron
aggregates these components in multiple value estimates
(g0 , ..., gk , gλ ).
                                                                 Figure 2. Top: Two sample mazes from the random-maze do-
We may therefore update each individual value estimate to-       main. Light blue cells are empty, darker blue cells contain a wall.
wards the best aggregated estimate. This corresponds to ad-      One maze is connected from top-left to bottom-right, the other
justing each preturn gk towards the λ-preturn gλ , by mini-      is not. Bottom: An example trajectory in the pool domain (be-
mizing:                                                          fore downsampling), selected by maximising the prediction by a
                                                                 predictron of pocketing balls.
               K
             1X                        2
                 Em gλ | s − Em gk | s
                             
       L=                                 .
             2                                                   emulate such algorithms, where naive approximation may
               k=0
                K                                                struggle. A few example mazes are shown in Figure 2.
        ∂l   X          ∂gk
           =   gλ − gk       .                            (8)    Our second domain is a simulation of the game of pool,
        ∂θ               ∂θ
               k=0
                                                                 using four balls and four pockets. The simulator is im-
Here gλ is considered fixed; the parameters θ are only up-       plemented in the physics engine Mujoco (Todorov et al.,
dated to make gk more similar to gλ , not vice versa.            2012). We generate sequences of RGB frames starting
                                                                 from a random arrangement of balls on the table. The
These consistency updates do not require any labels g or         goal is to simultaneously learn to predict future events
samples from the environment. As a result, it can be ap-         for each of the four balls, given 5 RGB frames as input.
plied to (potentially hypothetical) states that have no asso-    These events include: collision with any other ball, colli-
ciated ‘real’ (e.g. Monte-Carlo) outcome: we update the          sion with any boundary of the table, entering a quadrant
value estimates to be self-consistent with each other. This      (×4, for each quadrant), being located in a quadrant (×4,
is especially relevant in the semi-supervised setting, where     for each quadrant), and entering a pocket (×4, for each
these consistency updates allow us to exploit the unlabelled     pocket). Each of these 14 × 4 events provides a binary
inputs.                                                          pseudo-reward that we combine with 5 different discount
                                                                 factors {0, 0.5, 0.9, 0.98, 1} and predict their cumulative
5. Experiments                                                   discounted sum over various time spans. This yields a to-
                                                                 tal of 280 general value functions. An example trajectory is
We conducted experiments in two domains. The first do-           shown in Figure 2. In both domains, inputs are presented as
main consists of randomly generated mazes. Each location         minibatches of i.i.d. samples with their regression targets.
either is empty or contains a wall. In these mazes, we con-      Additional domain details are provided in the appendix.
sidered two tasks. In the first task, the input was a 13 × 13
maze and a random initial position and the goal is to pre-
                                                                 5.1. Learning sequential plans
dict a trajectory generated by a simple fixed deterministic
policy. The target g was a vector with an element for each       In the first experiment we trained a predictron to predict
cell of the maze which is either one, if that cell was reached   trajectories generated by a simple deterministic policy in
by the policy, or zero. In the second random-maze task the       13×13 random mazes with random starting positions. Fig-
goal was to predict for each of the cells on the diagonal        ure 3 shows the weighted     preturns wk gk and the result-
                                                                                  λ           k k
                                                                                       P
of a 20 × 20 maze (top-left to bottom-right) whether it is       ing prediction g = k w g for six example inputs and
connected to the bottom-right corner. Two locations in a         targets. The predictions are almost perfect—the training
maze are considered connected if they are both empty and         error was very close to zero. The full prediction is com-
we can reach one from the other by moving horizontally           posed from weighted preturns which decompose the trajec-
or vertically through adjacent empty cells. In both cases        tory piece by piece, starting at the start position in the first
some predictions would seem to be easier if we could learn       step k = 1, and where often multiple policy steps are added
a simple algorithm, such as some form of search or flood         per planning step. The predictron was not informed about
fill; our hypothesis is that an internal model can learn to      the sequential build up of the targets—it never sees a policy

## Page 5

The Predictron: End-To-End Learning and Planning

                                                                           or not we use the structure of an MRP model. In the MRP
                                                                           case internal rewards and discounts are both learned. In the
                                                                           non-(r, γ) case, which corresponds to a vanilla hidden-to-
                                                                           hidden neural network module, internal rewards and dis-
                                                                           counts are ignored by fixing their values to rk = 0 and
                                                                           γ k = 1.
                                                                           The second dimension is whether a K-step accumulator or
                                                                           λ-accumulator is used to aggregate preturns. When a λ-
                                                                           accumulator is used, a λ-preturn is computed as described
                                                                           in Section 3. Otherwise, intermediate preturns are ignored
                                                                           by fixing λ k = 1 for k < K. In this case, the overall output
                                                                           of the predictron is the maximum-depth preturn gK .
                                                                           The third dimension, labelled usage weighting, defines the
                                                                           loss that is used to update the parameters θ. We consider
                                                                           two options: the preturn losses can either be weighted uni-
                                                                           formly (see Equation 6), or the update for each preturn
                                                                           gk can be weighted according to the weight wk that de-
                                                                           termines how much it is used in the λ-predictron’s over-
                                                                           all output. We call the latter loss ‘usage weighted’. Note
                                                                           that for architectures without a λ-accumulator, wk = 0 for
                                                                           k < K, and wK = 1, thus usage weighting then implies
                                                                           backpropagating only the loss on the final preturn gK .
                                                                           All variants utilise a convolutional core with 2 interme-
                                                                           diate hidden layers; parameters were updated by super-
                                                                           vised learning (see appendix for more details). Root mean
Figure 3. Indication of planning. Sampled mazes (grey) and
                                                                           squared prediction errors for each architecture, aggregated
start positions (black) are shown superimposed on each other at
                                                                           over all predictions, are shown in Figure 4. The top row
the bottom. The corresponding target vector g, arranged as a ma-
trix for                                                                   corresponds to the random mazes and the bottom row to
     P visual clarity, is shown at the top. The ensembled predic-          the pool domain. The main conclusion is that learning an
tion k wk gk = gλ is shown just below the target—the predic-
tion is near perfect. The weighted preturns wk gk that make up             MRP model improved performance greatly. The inclusion
the prediction are shown below gλ . We can see that full predicted         of λ weights helped as well, especially on pool. Usage
trajectory is built up in steps, starting at the start position and then   weighting further improved performance.
planning through the trajectory in sequence.
                                                                           5.3. Comparing to other architecture
walking through the maze, only the resulting trajectories—                 Our third set of experiments compares the predictron to
and yet sequential plans emerged spontaneously. Notice                     feedforward and recurrent deep learning architectures, with
also that the easier trajectory on the right was predicted in              and without skip connections. We compare the corners of
only two steps, while more thinking steps are used for more                a new cube, as depicted on the left in Figure 5, based on
complex trajectories.                                                      three different binary dimensions.
                                                                           The first dimension of this second cube is whether we use
5.2. Exploring the predictron architecture                                 a predictron, or a (non-λ, non-(r, γ)) deep network that
In the next set of experiments, we tackle the problem of                   does not have an internal model and does not output or
predicting connectivity of multiple pairs of locations in a                learn from intermediate predictions. We use the most effec-
random maze, and the problem of learning many different                    tive predictron from the previous section, i.e., the (r, γ, λ)-
value functions from our simulator of the game of pool. We                 predictron with usage weighting.
use these more challenging domains to examine three bi-                    The second dimension is whether all cores share weights
nary dimensions that differentiate the predictron from stan-               (as in a recurrent network), or each core uses separate
dard deep networks. We compare eight predictron variants                   weights (as in a feedforward network). The non-λ, non-
corresponding to the corners of the cube on the left in Fig-               (r, γ) variants of the predictron then correspond to stan-
ure 4.                                                                     dard (convolutional) feedforward and (unrolled) recurrent
The first dimension, labelled r, γ, corresponds to whether                 neural networks respectively.

## Page 6

The Predictron: End-To-End Learning and Planning

                                                                                                              Usage weighted                        Uniformly weighted



                                                MSE on random mazes
                                                       0.01
                                          Recurrent ResNet


                                                                             Recurrent net
                                                                          0.001



                                                     (log scale)
                                                                                                                                               recurrent net
                                                                                                                                               λ-predictron
                                                                      0.0001                                                                   (r, γ)-predictron




                                                                                    weight sharing
                                                                                                                                               (r, γ, λ)-predictron

                                                                                                     0   1M     2M          3M   4M   5M   0     1M          2M          3M   4M   5M
                  ᵣ                    ResNet
  us
    ag                                                                                0.4
       e                                  co




                                                                      MSE on pool
       w                                      ip ion
           ei                               sk ct
           gh                                   e
                              r, ᵛ           nn                                       0.3 (r, ᵛ, ᵣ)-predictron
            tin g
                                                             s
                                                       Feedforward net
                      Recurrent net
                                                                                      0.2



                                                                                                     0               500K             1M   0                      500K             1M
                                                                                                                 Updates                                      Updates


Figure 4. Exploring predictron variants. Aggregated prediction errors over all predictions (20 for mazes, 280 for pool) for the eight
predictron variants corresponding to the cube on the left (as described in the main text), for both random mazes (top) and pool (bottom).
Each line is the median of RMSE over five seeds; shaded regions encompass all seeds. The full (r, γ, λ)-prediction (red) consistently
performed best.

The third dimension is whether we include skip connec-                                                            mance improved monotonically with the number of con-
tions. This is equivalent to defining the model step to out-                                                      sistency updates, measured as a function of the number of
put a change to the current state, ∆s, and then defining                                                          labelled samples consumed.
sk+1 = h(sk + ∆sk ), where h is the non-linear function—
in our case a ReLU, h(x) = max(0, x). The deep net-                                                               5.5. Analysis of adaptive depth
work with skip connections is a variant of ResNet (He et al.,
2015).                                                                                                            In principle, the predictron can adapt its depth to ‘think
                                                                                                                  more’ about some predictions than others, perhaps depend-
Root mean squared prediction errors for each architec-                                                            ing on the complexity of the underlying target. We saw in-
ture are shown in Figure 5. All (r, γ, λ)-predictrons (red                                                        dications of this in Figure 3. We investigate this further by
lines) outperformed the corresponding feedforward or re-                                                          looking at qualitatively different prediction types in pool:
current baselines (black lines) both in the random mazes                                                          ball collisions, rail collisions, pocketing balls, and enter-
and in pool. We also investigated the effect of changing                                                          ing or staying in quadrants. For each prediction type we
the depth of the networks (see appendix); the predictron                                                          consider several different time-spans (determined by the
outperformed the corresponding feedforward or recurrent                                                           real-world discount factors associated with each pseudo-
baselines for all depths, with and without skip connections.                                                      reward). Figure 7 shows distributions of depth for each type
                                                                                                                  of prediction. The ‘depth’ of a predictron is here defined as
5.4. Semi-supervised learning by consistency                                                                      the effective number of model steps. If the predictron re-
                                                                                                                  lies fully on the very first value (i.e., λ 0 = 0), this counts
We now consider how to use the predictron for semi-
                                                                                                                  as 0 steps. If, instead, it learns to place equal weight on all
supervised learning, training the model on a combination
                                                                                                                  rewards and on the final value, this counts as 16 steps. Con-
of labelled and unlabelled random mazes. Semi-supervised
                                                                                                                  cretely, the depth d can be defined recursively as d = d0
learning is important because a common bottleneck in ap-
                                                                                                                  where dk = λ k (1 + γ k dk+1 ) and dK = 0. Note that
plying machine learning in the real world is the difficulty
                                                                                                                  even for the same input state, each prediction has a sepa-
of collecting labelled data, whereas often large quantities
                                                                                                                  rate depth.
of unlabelled data exist.
                                                                                                                  The depth distributions exhibit three properties. First, dif-
We trained a full (r, γ, λ)-predictron by alternating stan-
                                                                                                                  ferent types of predictions used different depths. Second,
dard supervised updates with consistency updates, obtained
                                                                                                                  depth was correlated with the real-world discount for the
by stochastically minimizing the consistency loss (8), on
                                                                                                                  first four prediction types. Third, the distributions are not
additional unlabelled samples drawn from the same distri-
                                                                                                                  strongly peaked, which implies that the depth can differ
bution. For each supervised update we apply either 0, 1,
                                                                                                                  per input even for a single real-world discount and predic-
or 9 consistency updates. Figure 6 shows that the perfor-
                                                                                                                  tion type. In a control experiment (not shown) we used a

## Page 7

The Predictron: End-To-End Learning and Planning

                                                                                                                                                            Shared core                                             Unshared cores



                                                                                                MSE on random mazes
                                                                                                                               0.01

            recurrent ResNet
                                                                                                                          0.001



                                                                                                     (log scale)
                          recurrent ConvNet                                                                                                     deep net
                                                                                                                                                deep net with skips
                                                                                                                      0.0001                    (r, γ, λ)-predictron
                                                                                                                                                (r, γ, λ)-predictron with skips

                                                                                                                                          0          1M          2M          3M      4M       5M      0        1M      2M          3M   4M   5M




                           weight sharing
         ResNet
                                                                                                                                    0.4




                                                                                                                      MSE on pool
            co
                      s                                                                                                             0.3
                ip ion
              sk ct
                  e                         (r, ᵛ, ᵣ)-predictron
r, ᵛ           nn
                                                                                                                                    0.2
                      ConvNet


                                                                                                                                          0                           500K                    1M      0                     500K             1M
                                                                                                                                                                 Updates                                                   Updates

       Figure 5. Comparing predictron to baselines. Aggregated prediction errors on random mazes (top) and pool (bottom) over all predic-
       tions for the eight architectures corresponding to the cube on the left. Each line is the median of RMSE over five seeds; shaded regions
       encompass all seeds. The full (r, γ, λ)-predictron (red), consistently outperformed conventional deep network architectures (black),
       with and without skips and with and without weight sharing.

                                                                                               Shared core                                                                               Unshared cores




                                                     MSE on random mazes
                                                                                                          0 consistency updates
                                                                            0.03                          1 consistency update
                                                                                                          9 consistency updates

                                                                            0.01



                                                          (log scale)
                                                                           0.003


                                                                           0.001
                                                                                   0   100K     200K                       300K               400K        500K          0         100K     200K    300K     400K    500K
                                                                                              Number of labels                                                                           Number of labels


       Figure 6. Semi-supervised learning. Prediction errors of the (r, γ, λ)-predictrons (shared core, no skips) using 0, 1, or 9 consistency
       updates for every update with labelled data, plotted as function of the number of labels consumed. Learning performance improves with
       more consistency updates.

       scalar λ shared among all predictions, which reduced per-                                                                                                 pled rollout, using the predictron to pick s∗ . When provid-
       formance in all scenarios, indicating that the heterogeneous                                                                                              ing the choice of 128 angles and two velocities for initial
       depth is a valuable form of flexibility.                                                                                                                  conditions (|I| = 256), this procedure resulted in pocket-
                                                                                                                                                                 ing 27 coloured balls in 50 episodes. Using the same pro-
       5.6. Using predictions to make decisions                                                                                                                  cedure with an equally deep convolutional network only
                                                                                                                                                                 resulted in 10 pocketing events. These results suggest
       We test the quality of the predictions in the pool domain                                                                                                 that the lower loss of the learned (r, γ, λ)-predictron trans-
       to evaluate whether they are well-suited to making deci-                                                                                                  lated into meaningful improvements when informing deci-
       sions. For each sampled pool position, we consider a set I                                                                                                sions. A video of the rollouts selected by the predictron
       of different initial conditions (different angles and velocity                                                                                            is available at the following url: https://youtu.be/
       of the white ball), and ask which is more likely to lead to                                                                                               BeaLdaN2C3Q.
       pocketing coloured balls. For each initial condition s ∈ I,
       we apply the (r, γ, λ)-predictron (shared cores, 16 model
       steps, no skip connections) to obtain predictions gλ . We                                                                                                 6. Related work
       ensemble the predictions associated to pocketing any ball                                                                                                 Lee et al. (2015) introduced a neural network architecture
       (except the white one) with discounts γ = 0.98 and γ = 1.                                                                                                 where classifications branch off intermediate hidden layers.
       We select the condition s∗ that maximises this sum.                                                                                                       An important difference with respect to the λ-predictron
       We then roll forward the pool simulator from s∗ and log                                                                                                   is that the weights are hand-tuned as hyper-parameters,
       the number of pocketing events. Figure 2 shows a sam-                                                                                                     whereas in the predictron the λ weights are learnt and, more

## Page 8

The Predictron: End-To-End Learning and Planning

                   collision                          rails                         enter                      pocket                            stay
         16                            16                            16                             16                            16
         14                            14                            14                             14                            14
         12                            12                            12                             12                            12
         10                            10                            10                             10                            10

 Depth
         8                             8                             8                              8                             8
         6                             6                             6                              6                             6
         4                             4                             4                              4                             4
         2                             2                             2                              2                             2
         0                             0                             0                              0                             0
              0   0.5   0.9 0.98   1        0   0.5   0.9 0.98   1        0   0.5    0.9 0.98   1        0   0.5   0.9 0.98   1        0   0.5   0.9 0.98   1
              Real-world discounts          Real-world discounts          Real-world discounts           Real-world discounts          Real-world discounts




Figure 7. Thinking depth. Distributions of thinking depth on pool for different types of predictions and for different real-world dis-
counts.


importantly, conditional on the input. Another difference is                          7. Conclusion
that the loss on the auxiliary classifications is used to speed
up learning, but the classifications themselves are not com-                          The predictron is a single differentiable architecture that
bined into an aggregate prediction; the output of the model                           rolls forward an internal model to estimate external values.
itself is the deepest prediction.                                                     This internal model may be given both the structure and
                                                                                      the semantics of traditional reinforcement learning models.
Graves (2016) introduced an architecture with adaptive                                But, unlike most approaches to model-based reinforcement
computation time (ACT), with a discrete (but differen-                                learning, the model is fully abstract: it need not correspond
tiable) decision on when to halt, and aggregating the out-                            to the real environment in any human understandable fash-
puts at each pondering step. This is related to our λ                                 ion, so long as its rolled-forward “plans” accurately predict
weights, but obtains depth in a different way; one notable                            outcomes in the true environment.
difference is that the λ-predictron can use different ponder-
ing depths for each of its predictions.                                               The predictron may be viewed as a novel network archi-
                                                                                      tecture that incorporates several separable ideas. First, the
Value iteration networks (VINs) (Tamar et al., 2016) also                             predictron outputs a value by accumulating rewards over
learn value functions end-to-end using an internal model,                             a series of internal planning steps. Second, each forward
similar to the (non-λ) predictron. However, VINs plan                                 pass of the predictron outputs values at multiple planning
via convolutional operations over the full input state space;                         depths. Third, these values may be combined together, also
whereas the predictron plans via imagined trajectories                                within a single forward pass, to output an overall ensemble
through an abstract state space. This may allow the predic-                           value. Finally, the different values output by the predictron
tron architecture to scale much more effectively in domains                           may be encouraged to be self-consistent with each other,
that do not have a natural two-dimensional encoding of the                            to provide an additional signal during learning. Our ex-
state space.                                                                          periments demonstrate that these differences result in more
The notion of learning about many predictions of the future                           accurate predictions of value, in reinforcement learning en-
relates to work on predictive state representations (PSRs;                            vironments, than more conventional network architectures.
Littman et al., 2001), general value functions (GVFs; Sut-                            We have focused on value prediction tasks in uncontrolled
ton et al., 2011), and nexting (Modayil et al., 2012). Such                           environments. However, these ideas may transfer to the
predictions have been shown to be useful as representa-                               control setting, for example by using the predictron as a Q-
tions (Schaul & Ring, 2013) and for transfer (Schaul et al.,                          network (Mnih et al., 2015). Even more intriguing is the
2015). So far, however, none of these have been considered                            possibility of learning an internal MDP with abstract inter-
for learning abstract models.                                                         nal actions, rather than the MRP considered in this paper.
Schmidhuber (2015) discusses learning abstract models,                                We aim to explore these ideas in future work.
but maintains separate losses for the model and a controller,
and suggests training the model unsupervised to compactly
encode the entire history of observations, through predic-
tive coding. The predictron’s abstract model is instead
trained end-to-end to obtain accurate values.

## Page 9

The Predictron: End-To-End Learning and Planning

References                                                              Schaul, Tom and Ring, Mark B. Better Generalization with Fore-
                                                                          casts. In Proceedings of the International Joint Conference on
Bellman, Richard. Dynamic programming. Princeton University               Artificial Intelligence (IJCAI), Beijing, China, 2013.
  Press, 1957.
                                                                        Schaul, Tom, Horgan, Daniel, Gregor, Karol, and Silver, David.
Chiappa, Silvia, Racaniere, Sebastien, Wierstra, Daan, and Mo-            Universal Value Function Approximators. In International
  hamed, Shakir. Recurrent environment simulators. 2016.                  Conference on Machine Learning (ICML), 2015.
Glorot, Xavier, Bordes, Antoine, and Bengio, Yoshua. Deep               Schmidhuber, Juergen. On learning to think: Algorithmic infor-
  sparse rectifier neural networks. In Aistats, volume 15, pp.            mation theory for novel combinations of reinforcement learn-
  275, 2011.                                                              ing controllers and recurrent neural world models. arXiv
                                                                          preprint arXiv:1511.09249, 2015.
Graves, Alex. Adaptive computation time for recurrent neu-
  ral networks. CoRR, abs/1603.08983, 2016. URL http:                   Sutton, R. S. Learning to predict by the methods of temporal
  //arxiv.org/abs/1603.08983.                                             differences. Machine Learning, 3:9–44, 1988.
He, Kaiming, Zhang, Xiangyu, Ren, Shaoqing, and Sun, Jian.              Sutton, R. S. Integrated architectures for learning, planning and
  Deep residual learning for image recognition. arXiv preprint            reacting based on dynamic programming. In Machine Learn-
  arXiv:1512.03385, 2015.                                                 ing: Proceedings of the Seventh International Workshop, 1990.

Ioffe, Sergey and Szegedy, Christian. Batch normalization: Ac-          Sutton, R. S. and Barto, A. G. Reinforcement Learning: An Intro-
   celerating deep network training by reducing internal covariate        duction. The MIT press, Cambridge MA, 1998.
   shift. arXiv preprint arXiv:1502.03167, 2015.
                                                                        Sutton, Richard S. TD models: Modeling the world at a mix-
Kingma, Diederik P and Ba, Jimmy. A method for stochastic                 ture of time scales. In Proceedings of the Twelfth International
  optimization. In International Conference on Learning Repre-            Conference on Machine Learning, pp. 531–539, 1995.
  sentation, 2015.
                                                                        Sutton, Richard S, Modayil, Joseph, Delp, Michael, Degris,
LeCun, Yann, Bottou, Léon, Bengio, Yoshua, and Haffner,                  Thomas, Pilarski, Patrick M, White, Adam, and Precup, Doina.
  Patrick. Gradient-based learning applied to document recog-             Horde: A scalable real-time architecture for learning knowl-
  nition. Proceedings of the IEEE, 86(11):2278–2324, 1998.                edge from unsupervised sensorimotor interaction. In The 10th
                                                                          International Conference on Autonomous Agents and Multia-
Lee, Chen-Yu, Xie, Saining, Gallagher, Patrick, Zhang,                    gent Systems-Volume 2, pp. 761–768. International Foundation
  Zhengyou, and Tu, Zhuowen. Deeply-supervised nets. In AIS-              for Autonomous Agents and Multiagent Systems, 2011.
  TATS, volume 2, pp. 6, 2015.
                                                                        Tamar, Aviv, Wu, Yi, Thomas, Garrett, Levine, Sergey, and
Lillicrap, T., Hunt, J., Pritzel, A., Heess, N., Erez, T., Tassa, Y.,     Abbeel, Pieter. Value iteration networks. In Neural Informa-
   Silver, D., and Wierstra, D. Continuous control with deep re-          tion Processing Systems (NIPS), 2016.
   inforcement learning. In ICLR, 2016.
                                                                        Todorov, Emanuel, Erez, Tom, and Tassa, Yuval. Mujoco: A
Littman, Michael L, Sutton, Richard S, and Singh, Satinder P.             physics engine for model-based control. In 2012 IEEE/RSJ In-
   Predictive representations of state. In NIPS, volume 14, pp.           ternational Conference on Intelligent Robots and Systems, pp.
   1555–1561, 2001.                                                       5026–5033. IEEE, 2012.

Mnih, V, Badia, A Puigdomènech, Mirza, M, Graves, A, Lill-
 icrap, T, Harley, T, Silver, D, and Kavukcuoglu, K. Asyn-
 chronous methods for deep reinforcement learning. In Inter-
 national Conference on Machine Learning, 2016.

Mnih, Volodymyr, Kavukcuoglu, Koray, Silver, David, Rusu, An-
 drei A., Veness, Joel, Bellemare, Marc G., Graves, Alex, Ried-
 miller, Martin, Fidjeland, Andreas K., Ostrovski, Georg, Pe-
 tersen, Stig, Beattie, Charles, Sadik, Amir, Antonoglou, Ioan-
 nis, King, Helen, Kumaran, Dharshan, Wierstra, Daan, Legg,
 Shane, and Hassabis, Demis. Human-level control through
 deep reinforcement learning. Nature, 518(7540):529–533,
 2015.

Modayil, Joseph, White, Adam, and Sutton, Richard S. Multi-
 timescale nexting in a reinforcement learning robot. In Inter-
 national Conference on Simulation of Adaptive Behavior, pp.
 299–309. Springer, 2012.

Oh, Junhyuk, Guo, Xiaoxiao, Lee, Honglak, Lewis, Richard L,
  and Singh, Satinder. Action-conditional video prediction using
  deep networks in atari games. In Advances in Neural Informa-
  tion Processing Systems, pp. 2863–2871, 2015.

## Page 10

The Predictron: End-To-End Learning and Planning

                                                                        to compute values, rewards, discounts, and lambdas are composed
                                                                        of a 1 × 1 convolution with a stride of 1 and 8 channels before a
                                                                        fully connected hidden layer of size 128. The rest of network
                                                                        architecture is as described above.


                                                                        B. Training
                                                                        All experiments used the supervised (Monte-Carlo) update de-
                                                                        scribed in Section 4 except for the semi-supervised experiment
                                                                        which used the consistency update described in Section 4.1. We
                                                                        update all parameters by applying the Adam optimiser (Kingma
                                                                        & Ba, 2015) to stochastic gradients of the corresponding loss
                                                                        functions. Each return is normalised by dividing it by its stan-
                                                                        dard deviation (as measured, prior to the experiment, on a set of
                                                                        20,000 episodes). In all experiments, the learning rate was 0.001,
                                                                        and the other parameters of the Adam optimiser were β1 = 0.9,
                                                                        β2 = 0.999, and  = 10−8 . We used mini-batches of 100 sam-
                                                                        ples.

     Figure 8. The predictron core used in our experiments.
                                                                        C. Comparing architectures of different
                                                                           depths
A. Architecture                                                         We investigated the effect of changing the depth of the networks,
                                                                        with and without skip connections. Figure 9 in shows that skip
The state representation f is a two-layer convolutional neural net-     connections (dashed lines) make the conventional architectures
work (LeCun et al., 1998). There is a core c, again based on            (black/grey lines) more robust to the depth (i.e., the black/grey
convolutions, that combines both MRP model and λ-network into           dashed lines almost overlap, especially on pool), and that the pre-
a single repeatable module, such that sk+1 , rk+1 , γ k+1 , λ k =       dictron outperforms the corresponding feedforward or recurrent
c(sk ). This core is deterministic, and is duplicated K times in the    baselines for all depths, with and without skips.
predictron with shared weights. (The predictron with unshared
weights has K distinct cores.) Finally, the value network v is a
fully connected neural network that computes vk = v(sk ).               D. Capacity comparisons
Concretely, the core (Figure 8) consists first of a convolutional       In this section, we present some additional experiments compar-
layer that maps into an intermediate (hidden) layer. From this          ing the predictron to more conventional deep networks. The pur-
layer, another two convolutions compute the next abstract state of      poses of these experiments are 1) to show that the conclusions
the predictron. Additionally, this same hidden layer is flattened       obtained above do not depend on the precise architecture used,
and fed into three separate networks, with two fully connected          and 2) to show that the structure of the network—whether we use
layers each. The outputs of these three networks represent the in-      a predictron or not—is more important than the raw number of
ternal rewards, discounts, and lambdas. A similar small network         parameters.
also hangs off the internal states, in addition to the core, and com-
putes the values. All convolutions use 3×3 filters and a stride         Specifically, we again consider the same 20 by 20 random mazes,
of one, and use padding to retain the size of the feature maps.         and the pool task described in the main text. As described in
All feature maps have 32 channels. The hidden layers within the         Section A, for the results in the paper we used an encoder that
MLPs have 32 hidden units.                                              preserved the size of the input plans, 20 × 20 for the mazes and
                                                                        28 × 28 for pool. Each convolution had 32 channels and therefore
In Figure 8 the convolutional layers are schematically drawn with       the abstract states were 20×20×32 for the mazes and 28×28×32
three channels, flattening is represented by curly brakets, while       for pool.
the arrows represent the small multi-layer perceptrons which
compute values, rewards, discounts and lambdas.                         We now consider a different architecture, where we no longer pad
                                                                        the convolutions used in the encoder. For the mazes, we still use
We allow up to 16 model steps in our experiments, resulting in          two layers of 3 × 3 stride-1 convolutions, which means the planes
52-layer deep networks—two convolutional layers for the state           reduce in size to 16 × 16. This means that the abstract states are
representations, 3 × 16 = 48 convolutional layers for the core          about one third smaller. For pool, we use three 5 × 5 stride-1
steps, and two fully-connected layers for the values on top of the      convolutions, which bring us from 28 × 28 down to 16 × 16 as
final state. Between each two layers we apply batch normaliza-          well. So, the abstract states are now of equal size for both ex-
tion (Ioffe & Szegedy, 2015) followed by a ReLU non-linearity           periments. For pool, this is approximately a two-thirds reduction,
(Glorot et al., 2011). The value and reward networks end with           which helps reduce the compute needed to run the model.
a linear layer, whereas the discount and λ-networks additionally
add a sigmoid non-linearity to ensure that these quantities are in      Most of the parameters in the predictron are in the fully connected
[0, 1].                                                                 layers. Previously, the first fully connected layer for each of the
                                                                        internal values, rewards, discounts, and λ-parameters would take
For the illustrative maze experiment in Section 5.1, a smaller net-     a flattened abstract state, and then go into 32 hidden nodes. This
work architecture is employed with 6 model steps and convolu-           means the number of parameters in this layer were 20×20×32×
tional feature maps of 16 channels. Additionally, the subnetworks       32 = 409, 600 for the mazes and 28 × 28 × 32 × 32 = 802, 816

## Page 11

The Predictron: End-To-End Learning and Planning


                                                                         Shared core                                  Unshared cores



                MSE on random mazes
                                               0.01



                                          0.001



                     (log scale)
                                                              recurrent net, no skip
                                                              recurrent net, skip
                                      0.0001                  (r, γ, λ)-predictron, no skip
                                                              (r, γ, λ)-predictron, skip

                                                          0     1M         2M          3M     4M   5M     0      1M       2M          3M   4M     5M



                                                    0.4




                                      MSE on pool
                                                    0.3


                                                    0.2



                                                          0                     500K               1M     0                    500K               1M
                                                                             Updates                                      Updates



Figure 9. Comparing depths. Comparing the (r, γ, λ)-predictron (red) against more conventional deep networks (black) for various
depths (2, 4, 8, or 16 model steps, corresponding to 10, 16, 28, or 52 total layers of depth). Lighter colours correspond to shallower
networks. Dashed lines correspond to networks with skip connections.


                                                                                                    shown in Figure 11.
                                                                                                    Figure 11 shows that in each setting—on the mazes and pool, and
                                                                                                    with or without shared cores—both. The predictrons always per-
                                                                                                    formed better than all the deep networks. This includes the 32
                                                                                                    node predictron (darkest red) compared to the 512 node deep net-
                                                                                                    work (lightest blue), even though the latter has approximately 4
                                                                                                    times as many parameters (1.27M vs 4.85M). This means that the
                                                                                                    number of parameters mattered less than whether or not we use a
                                                                                                    predictron.


                                                                                                    E. Additional domain details
Figure 10. Pool input frame. An example of a 28x28 RGB input                                        We now provide some additional details of domains.
frame in the pool domain.
                                                                                                    E.1. Pool
for pool. The predictron with shared core would have four of these                                  To generate sequences in the Pool domain, the initial locations of
layers, one for each of the internal values, rewards, discounts, and                                4 balls of different colours are sampled at random. The white ball
λs, compared to one for the deep network which only has values.                                     is the only one moving initially. Its velocity has a norm sampled
We change this in two ways. First, we add a 1×1 convolution with                                    uniformly between 7 and 14. The initial angle is sampled uni-
a stride of 1 and 8 channels before the first fully connected layer                                 formly in the range (0, 2π). From the initial condition, the Mu-
for each of these outputs. This reduces the number of channels,                                     joco simulation is run forward until all balls have stopped mov-
and therefore the number of parameters in the subsequent fully-                                     ing; sequences that last more than 151 frames are rejected, and
connected layer, by one fourth. Second, we tested three different                                   a new one is generated as replacement. Each frame is rendered
numbers of hidden nodes: 32, 128, or 512.                                                           by Mujoco as a 280x280 RGB image, and subsequently down-
                                                                                                    sampled through bilinear interpolation to a 28x28 RGB input (see
The deep network with 128 hidden nodes for its values has the ex-                                   Figure 10 for an example). Since the 280 signals described in
act same number of parameters as the (r, γ, λ)-predictron with 32                                   Section 6.1 as targets for the Pool experiments have very different
hidden nodes for each of its outputs. Before, the deep network had                                  levels of sparsity, resulting in values with very different scales,
fewer parameters, because we kept this number fixed at 32 across                                    we have normalised the pseudo returns. The normalization proce-
experiments. This opens the question of whether the improved                                        dure consisted in dividing all targets by their standard deviation,
performance of the predictron was not just an artifact of having                                    as empirically measured across an initial set of 20,000 sequences.
more parameters. We tested this hypothesis, and the results are

## Page 12

The Predictron: End-To-End Learning and Planning




Figure 11. Comparing depths. Comparing the (r, γ, λ)-predictron (red) against more conventional deep networks (blue) for different
numbers hidden nodes in the fully connected layers, and therefore different total numbers of parameters. The deep networks with 32,
128, and 512 nodes respectively have 381,416, 1,275,752, and 4,853,096 parameters in total. The predictrons with 32 and 128 nodes
respectively have 1,275,752, and 4,853,096 parameters in total. Note that the number of parameters for the 32 and 128 node predictrons
are exactly equal to the number of parameters for the 128 and 512 node deep networks.


E.2. Random Mazes
E.2.1. F IRST TASK
The mazes are generated by ensuring that around 15% of locations
are walls. The policy takes as observation the wall configuration
in four locations adjacent to its position and maps each of these
configurations to an action. For each maze, the policy is stepped
for 60 steps from a uniformly random start location. The target g
indicates whether the trajectory has traversed each maze location.

E.2.2. S ECOND TASK
To generate mazes we first determine, with a stochastic line
search, a number of walls so that the top-left corner is connected
to the bottom-right corner (both always forced to be empty) in
approximately 50% of the mazes. We then shuffle the walls uni-
formly randomly. For 20 by 20 mazes this means 70% of locations
are empty and 30% contain walls. More than a googol different
such 20-by-20 mazes exist (as 398
                               120
                                     > 10100 ).
