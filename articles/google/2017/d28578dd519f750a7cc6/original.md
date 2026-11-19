# FeUdal Networks for Hierarchical Reinforcement Learning

Source: https://arxiv.org/pdf/1703.01161

## Page 1

FeUdal Networks for Hierarchical Reinforcement Learning


                                        Alexander Sasha Vezhnevets                                                                      VEZHNICK @ GOOGLE . COM
                                        Simon Osindero                                                                                  OSINDERO @ GOOGLE . COM
                                        Tom Schaul                                                                                        SCHAUL @ GOOGLE . COM
                                        Nicolas Heess                                                                                      HEESS @ GOOGLE . COM
                                        Max Jaderberg                                                                                 JADERBERG @ GOOGLE . COM
                                        David Silver                                                                                 DAVIDSILVER @ GOOGLE . COM
                                        Koray Kavukcuoglu                                                                                KORAYK @ GOOGLE . COM




arXiv:1703.01161v2 [cs.AI] 6 Mar 2017
                                        DeepMind



                                                                 Abstract                                 mains a major challenge for these methods, especially in
                                                                                                          environments with sparse reward signals, such as the in-
                                             We introduce FeUdal Networks (FuNs): a novel
                                                                                                          famous Montezuma’s Revenge ATARI game. It is symp-
                                             architecture for hierarchical reinforcement learn-
                                                                                                          tomatic that the standard approach on the ATARI bench-
                                             ing. Our approach is inspired by the feudal rein-
                                                                                                          mark suite (Bellemare et al., 2012) is to use an action-
                                             forcement learning proposal of Dayan and Hin-
                                                                                                          repeat heuristic, where each action translates into several
                                             ton, and gains power and efficacy by decou-
                                                                                                          (usually 4) consecutive actions in the environment. Yet an-
                                             pling end-to-end learning across multiple levels
                                                                                                          other dimension of complexity is seen in non-Markovian
                                             – allowing it to utilise different resolutions of
                                                                                                          environments that require memory – these are particularly
                                             time. Our framework employs a Manager mod-
                                                                                                          challenging, since the agent has to learn which parts of ex-
                                             ule and a Worker module. The Manager operates
                                                                                                          perience to store for later, using only a sparse reward signal.
                                             at a lower temporal resolution and sets abstract
                                             goals which are conveyed to and enacted by the               The framework we propose takes inspiration from feudal
                                             Worker. The Worker generates primitive actions               reinforcement learning (FRL) introduced by Dayan & Hin-
                                             at every tick of the environment. The decoupled              ton (1993), where levels of hierarchy within an agent com-
                                             structure of FuN conveys several benefits – in ad-           municate via explicit goals. Some key insights from FRL
                                             dition to facilitating very long timescale credit            are that goals can be generated in a top-down fashion, and
                                             assignment it also encourages the emergence of               that goal setting can be decoupled from goal achievement;
                                             sub-policies associated with different goals set             a level in the hierarchy communicates to the level below
                                             by the Manager. These properties allow FuN to                it what must be achieved, but does not specify how to do
                                             dramatically outperform a strong baseline agent              so. Making higher levels reason at a lower temporal reso-
                                             on tasks that involve long-term credit assignment            lution naturally structures the agents behaviour into tempo-
                                             or memorisation. We demonstrate the perfor-                  rally extended sub-policies.
                                             mance of our proposed system on a range of tasks
                                                                                                          The architecture explored in this work is a fully-
                                             from the ATARI suite and also from a 3D Deep-
                                                                                                          differentiable neural network with two levels of hierarchy
                                             Mind Lab environment.
                                                                                                          (though there are obvious generalisations to deeper hierar-
                                                                                                          chies). The top level, the Manager, sets goals at a lower
                                                                                                          temporal resolution in a latent state-space that is itself
                                        1. Introduction                                                   learnt by the Manager. The lower level, the Worker, oper-
                                                                                                          ates at a higher temporal resolution and produces primitive
                                        Deep reinforcement learning has recently enjoyed suc-             actions, conditioned on the goals it receives from the Man-
                                        cesses in many domains (Mnih et al., 2015; Schulman               ager. The Worker is motivated to follow the goals by an
                                        et al., 2015; Levine et al., 2015; Mnih et al., 2016; Lillicrap   intrinsic reward. However, significantly, no gradients are
                                        et al., 2015). Nevertheless, long-term credit assignment re-      propagated between Worker and Manager; the Manager re-
                                                                                                          ceives its learning signal from the environment alone. In
                                                                                                          other words, the Manager learns to select latent goals that
                                                                                                          maximise extrinsic reward.

## Page 2

(Rt-VMt)    cos(st+c-st,gt)

                                                                                                                                          Transition policy gradient



                                 FeUdal Networks for Hierarchical Reinforcement Learning

The key contributions of our proposal are: (1) A consistent,                         Manager                              goal
                                                                                                                                              Transition
end-to-end differentiable model that embodies and general-                              st∈Rd     f Mrnn              gt∈Rd                 policy gradient
izes the principles of FRL. (2) A novel, approximate transi-                                                No gradient

tion policy gradient update for training the Manager, which                            f Mspace                                  Worker
exploits the semantic meaning of the goals it produces. (3)
                                                                                                                      k=16 << d=256
The use of goals that are directional rather than absolute in     xt     f percept      zt∈Rd         wt∈Rkx1                      action
nature. (4) A novel RNN design for the Manager – a di-                                                                     X         at
                                                                                                                                               Policy gradient

lated LSTM – which extends the longevity of the recurrent
                                                                                         f Wrnn       Ut∈R|a|xk
state memories and allows gradients to flow through large
hops in time, enabling effective back-propagation through
hundreds of steps.                                                     Figure 1. The schematic illustration of FuN (section 3)

Our ablative analysis (Section 5.4) confirms that transi-
tional policy gradient and directional goals are crucial                                                                    ℒ(rt+ cos(St+c-St,gt))
for best performance. Our experiments on a selection of         end, they tend to degenerate to one of two    trivial solutions:
                                                                                                          Policy gradient
ATARI games (including the infamous Montezuma’s re-             (i) only one active option that solves the whole task; (ii)
venge) and on several memory tasks in the 3D DeepMind           a policy-over-options that changes options at every step,
Lab environment (Beattie et al., 2016) show that FuN sig-       micro-managing the behaviour. Consequently, regularis-
nificantly improves long-term credit assignment and mem-        ers (Bacon et al., 2017; Vezhnevets et al., 2016) are usually
orisation.                                                      introduced to steer the solution towards multiple options of
                                                                extended length. This is believed to provide an inductive
                                                                bias towards re-usable temporal abstractions and to help
2. Related Work                                                 generalisation.
Building hierarchical agents is a long standing topic in re-    A key difference between our approach and the options
inforcement learning (Sutton et al., 1999; Precup, 2000;        framework is that in our proposal the top level produces
Dayan & Hinton, 1993; Dietterich, 2000; Boutilier et al.,       a meaningful and explicit goal for the bottom level to
1997; Dayan, 1993; Kaelbling, 2014; Parr & Russell, 1998;       achieve. Sub-goals emerge as directions in the latent state-
Precup et al., 1997; 1998; Schmidhuber, 1991; Sutton,           space and are naturally diverse. We also achieve signif-
1995; Wiering & Schmidhuber, 1997; Vezhnevets et al.,           icantly better scores on ATARI than Option-Critic (sec-
2016; Bacon et al., 2017). The options framework (Sut-          tion 5).
ton et al., 1999; Precup, 2000) is a popular formulation for
considering the problem with a two level hierarchy. The         There has also been a significant progress in non-
bottom level – an option – is a sub-policy with a termi-        hierarchical deep RL methods by using auxiliary losses and
nation condition, which takes in environment observations       rewards. (Bellemare et al., 2016a) have significantly ad-
and outputs actions until the termination condition is met.     vanced the state-of-the-art on Montezuma’s Revenge by us-
An agent picks an option using its policy-over-options (the     ing pseudo-count based auxiliary rewards for exploration,
top level) and subsequently follows it until termination, at    which stimulate agents to explore new parts of the state
which point the policy-over-options is queried again and        space. The recently proposed UNREAL agent (Jaderberg
the process continues. Options are typically learned using      et al., 2016) also demonstrates a strong improvement by us-
sub-goals and ‘pseudo-rewards’ that are provided explic-        ing unsupervised auxiliary tasks to help refine its internal
itly (Sutton et al., 1999; Dietterich, 2000; Dayan & Hinton,    representations. We note that these benefits are orthogonal
1993). For a simple, tabular case (Wiering & Schmidhu-          to those provided by FuN, and that both approaches could
ber, 1997; Schaul et al., 2015), each state can be used as a    be combined with FuN for even greater effect.
sub-goal. Given the options, a policy-over-options can be
learned using standard techniques by treating options as ac-    3. The model
tions. Recently (Tessler et al., 2016; Kulkarni et al., 2016)
have demonstrated that combining deep learning with pre-        What is FuN? FuN is a modular neural-network consist-
defined sub-goals delivers promising results in challenging     ing of two modules – the Worker and the Manager. The
environments like Minecraft and Atari, however sub-goal         Manager internally computes a latent state representation
discovery was not addressed.                                    st and outputs a goal vector gt . The Worker produces ac-
                                                                tions conditioned on external observation, its own state, and
A recent work of (Bacon et al., 2017) shows the possibil-       the Managers goal. The Manager and the Worker share
ity of learning options jointly with a policy-over-options      a perceptual module which takes an observation from the
in an end-to-end fashion by extending the policy gradi-         environment xt and computes a shared intermediate repre-
ent theorem to options. When options are learnt end-to-         sentation zt . The Manager’s goals gt are trained using an

## Page 3

FeUdal Networks for Hierarchical Reinforcement Learning

approximate transition policy gradient. This is a particu-       3.2. Learning
larly efficient form of policy gradient training that exploits
the knowledge that the Worker’s behaviour will ultimately        We consider a standard reinforcement learning setup. At
align with the goal directions it has been set. The Worker       each step t, the agent receives an observation xt from the
is then trained via intrinsic reward to produce actions that     environment and selects an action at from a finite set of
cause these goal directions to be achieved. Figure 1a il-        possible actions. The environment responds with a new ob-
lustrates the overall design and the following equations de-     servation xt+1 and a scalar reward rt . The process contin-
scribe the forward dynamics of our network:                      ues until the terminal state is reached, after which it restarts.
                                                                 The goal
                                                                        Pof    the agent is to maximise the discounted return
                                                                            ∞     k
                                                                 Rt =       k=0 γ rt+k+1 with γ ∈ [0, 1]. The agent’s be-
                     zt = f percept (xt )                 (1)    haviour is defined by its action-selection policy π. FuN
                                                                 produces a distribution over possible actions (a stochastic
                                                                 policy) as defined in eq. 6.
                     st = f Mspace (zt )                  (2)
                                                                 The conventional wisdom would be to train the whole ar-
                     Mrnn (s , hM ); g = ĝ /||ĝ ||;            chitecture monolithically through gradient descent on ei-
        hM
         t , ĝt = f        t   t−1   t    t     t        (3)
                                                                 ther the policy directly or via TD-learning. Notice, that
                                                                 since FuN is fully differentiable we could train it end-to-
                               t
                               X                                 end using a policy gradient algorithm operating on the ac-
                     wt = φ(           gi )               (4)
                                                                 tions taken by the Worker. The outputs g of the Manager
                               i=t−c
                                                                 would be trained by gradients coming from the Worker.
                                                                 This, however would deprive Manager’s goals g of any se-
                hW , Ut = f Wrnn (zt , hW
                                        t−1 )             (5)    mantic meaning, making them just internal latent variables
                                                                 of the model. We propose instead to independently train
                   πt = SoftMax(Ut wt )                   (6)    Manager to predict advantageous directions (transitions) in
                                                                 state space and to intrinsically reward the Worker to follow
where both the Manager and the Worker are recurrent. Here        these directions. If the Worker can fulfil the goal of mov-
hM and hW correspond to the internal states of the Man-          ing in these directions (as it is rewarded for doing), then we
ager and the Worker respectively. A linear transform φ           ought to end up taking advantageous trajectories through
maps a goal gt into an embedding vector wt ∈ Rk , which is       state-space. We formalise this in the following update rule
then combined via product with matrix Ut (Workers output)        for the Manager:
to produce policy π – vector of probabilities over primitive
actions. The next section provides the details on goal em-                  ∇gt = AM
                                                                                   t ∇θ dcos (st+c − st , gt (θ)),            (7)
bedding and the following sections 3.2,3.3 describes how
FuN is trained.                                                  where AM  t   = Rt − VtM (xt , θ) is the Manager’s ad-
                                                                 vantage function, computed using a value function esti-
3.1. Goal embedding                                              mate VtM (xt , θ) from the internal critic; dcos (α, β) =
                                                                 αT β/(|α||β|) is the cosine similarity between two vectors.
The goal g modulates the policy via a multiplicative             Note: the dependence of s on θ is ignored when computing
interaction in a low dimensional goal-embedding space            ∇θ dcos – this avoids trivial solutions. Notice that now gt
Rk , k << d. The Worker first produces an embedding              acquires a semantic meaning as an advantageous direction
vector for every action, represented by rows of matrix           in the latent state space at a horizon c, which defines the
U ∈ R|a|×k (eq. 5). To incorporate goals from the Man-           temporal resolution of the Manager.
ager, the last c goals are first pooled by summation and then
embedded into a vector w ∈ Rk using a linear projection          The intrinsic reward that encourages the Worker to follow
φ (eq. 4). The projection φ is linear, with no biases, and       the goals is defined as:
is learnt with gradients coming from the Worker’s actions.                                c
                                                                                          X
The embedding matrix U is then combined with the goal                         rtI = 1/c         dcos (st − st−i , gt−i )      (8)
embedding w via a matrix-vector product (eq. 6). Since                                    i=1
φ has no biases it can never produce a constant non-zero
vector – which is the only way the setup could ignore the        We use directions because it is more feasible for the Worker
Manager’s input. This makes sure that the goal output by         to be able to reliably cause directional shifts in the latent
the Manager always influences the final policy. Notice how,      state than it is to assume that the Worker can take us to
due to pooling of goals over several time-steps, the condi-      (potentially) arbitrary new absolute locations. It also gives
tioning from the Manager varies smoothly.                        a degree of invariance to the goals and allows for structural

## Page 4

FeUdal Networks for Hierarchical Reinforcement Learning

generalisation – the same directional sub-goal g can invoke           In general, the Worker may follow a complex trajectory. A
a sub-policy that is valid and useful in a large part of the          naive application of policy gradients requires the agent to
latent state space; e.g. evade an enemy, swim up for air, etc.        learn from samples of these trajectories. But if we know
We compare absolute against directional goals empirically             where these trajectories are likely to end up, by modelling
in section 5.4.                                                       the transitions, then we can skip directly over the Worker’s
                                                                      behaviour and instead follow the policy gradient of the pre-
The original feudal reinforcement learning formulation
                                                                      dicted transition. FuN assumes a particular form for the
of Dayan & Hinton (1993) advocated completely conceal-
                                                                      transition model: that the direction in state-space, st+c −st ,
ing the reward from the environment from lower levels of
                                                                      follows a von Mises-Fisher distribution. Specifically, if the
hierarchy. In practice we take a softer approach by adding
                                                                      mean direction of the von Mises-Fisher distribution is given
an intrinsic reward for following the goals, but retaining the
                                                                      by g(ot ) (which for compactness we write as gt ) we would
environment reward as well. The Worker is then trained to
                                                                      have p(st+c |st , ot ) ∝ edcos (st+c −st ,gt ) . If this functional
maximise a weighted sum Rt + αRtI , where α is a hyper-
                                                                      form were indeed correct, then we see that our proposed
parameter that regulates the influence of the intrinsic re-
                                                                      update heuristic for the Manager, eqn.7, is in fact the proper
ward. The Workers policy π can be trained to maximise
                                                                      form for the transition policy gradient arrived at in eqn.10.
intrinsic reward by using any off-the shelf deep reinforce-
ment learning algorithm. Here we use an advantage actor               Note that the Worker’s intrinsic reward (eqn. 8) is based
critic (Mnih et al., 2016):                                           on the log-likelihood of state trajectory. Through that the
                                                                      FuN architecture actively encourages the functional form
                ∇πt = AD
                       t ∇θ log π(at |xt ; θ)                  (9)    of the transition model to hold true. Because the Worker is
                                                                      learning to achieve the Manager’s direction, its transitions
                                            I     D
The Advantage function AD  t = (Rt + αRt − Vt (xt ; θ))               should, over time, closely follow a distribution around this
is calculated using an internal critic, which estimates the           direction, and hence our approximation for transition pol-
value functions for both rewards.                                     icy gradients should hold reasonably well.
Note that the Worker and Manager can potentially have dif-
ferent discount factors γ for computing the return. This al-          4. Architecture details
lows, for instance, the Worker to be more greedy and focus
on immediate rewards while the Manager can consider a                 This section provides the particular details of the model as
long-term perspective.                                                described in section 3. The perceptual module f percept is
                                                                      a convolutional network (CNN) followed by a fully con-
3.3. Transition Policy Gradients                                      nected layer. The CNN has a first layer with 16 8x8 fil-
                                                                      ters of stride 4, followed by a layer with with 32 4x4 fil-
We now motivate our proposed update rule for the Manager              ters of stride 2. The fully connected layer has 256 hidden
as a novel form of policy gradient with respect to a model            units. Each convolutional and fully-connected layer is fol-
of the Worker’s behaviour. Consider a high-level policy               lowed by a rectifier non-linearity1 . The state space which
ot = µ(st , θ) that selects among sub-policies (possibly              the Manager implicitly models in formulating its goals is
from a continuous set), where we assume for now that these            computed via f Mspace , which is another fully connected
sub-policies are fixed duration behaviours (lasting for c             layer followed by a rectifier non-linearity. The dimension-
steps). Corresponding to each sub-policy is a transition dis-         ality of the embedding vectors, w, is set as k = 16. To en-
tribution, p(st+c |st , ot ), that describes the distribution of      courage exploration in transition policy, at every step with
states that we end up at the end of the sub-policy, given the         a small probability  we emit a random goal sampled from
start state and the sub-policy enacted. The high-level policy         a uni-variate Gaussian.
can be composed with the transition distribution to give a
‘transition policy’ π T P (st+c |st ) = p(st+c |st , µ(st , θ)) de-   The Worker’s recurrent network f Wrnn is a standard
scribing the distribution over end states given start states.         LSTM (Hochreiter & Schmidhuber, 1997). For the Man-
It is valid to refer to this as a policy because the original         ager’s recurrent network, f Mrnn , we propose a novel de-
MDP is isomorphic to a new MDP with policy π T P and                  sign – the dilated LSTM, which is introduced in the next
transition function st+c = π T P (st ) (i.e. the state always         section. Both f Mrnn and f Wrnn have 256 hidden units.
transitions to the end state picked by the transition policy).            1
                                                                            This is substantially the same CNN as in (Mnih et al., 2016;
As a result, we can apply the policy gradient theorem to the          2015), the only difference is that in the pre-processing stage we
transition policy π T P , so as to find the performance gradi-        retain all colour channels.
ent with respect to the policy parameters,

  ∇θ πtT P = E [(Rt − V (st ))∇θ log p(st+c |st , µ(st , θ))]
                                                          (10)

## Page 5

FeUdal Networks for Hierarchical Reinforcement Learning



        3000       montezuma_revenge
        2500          FuN, 0.99
        2000
                      LSTM, 0.99

Score   1500                                                                     start
                                                                                                                                               15



                                                                    Goal count
        1000
                                                                                                                                               10
         500
           0                                                                                                                                   5
               0    200   400    600   800
                     Training epochs                                    0                                   Time step                    180
                           (a)                                                                              (b)

    Figure 2. a) Learning curve on Montezuma’s Revenge b) This is a visualisation of sub-goals learnt by FuN in the first room. For each
    time step we compute the latent state st and the corresponding goal gt . We then find a future state for which cos(st − st , gt ) is
    maximized. The plot corresponds to the number of past states for which a frame maximizes the goal - i.e. the taller the bar, the more
    frequently that state was a maximizer of the expression for some previous state. Notice that FuN has learnt a semantically meaningful
    sub-goals – the tall bars in the plot (i.e. consistent goals) correspond to interpretably useful waypoints in Montezuma.


    4.1. Dilated LSTM                                                               revenge – an infamously hard ATARI game – in section 5.1.
                                                                                    Section 5.2 presents results on more ATARI games and
    We propose a novel RNN architecture for the Manager,                            extensively compares FuN to LSTM baseline with differ-
    which operates at lower temporal resolution than the data                       ent discount factors and BPTT lengths. In section 5.3 we
    stream. We define a dilated LSTM analogously to dilated                         present results on a set of visual memorisation tasks in
    convolutional networks (Yu & Koltun, 2016). For a dilation                      3D environment. Section 5.4 presents an ablation study of
    radius r let the full state of the network be h = {ĥi }ri=1 ,                  FuN, validating our design choices.
    i.e. it is composed of r separate groups of sub-states or
    ‘cores’. At time t the network is governed by the follow-
                                             t%r LSTM
    ing equations: ĥtt%r , gt = LSTM(st , ĥt−1 ;θ   ), where                      Baseline. Our main baseline is a recurrent LSTM net-
    % denotes the modulo operation and allows us to indicate                        work on top of a representation learned by a CNN. The
    which group of cores is currently being updated. We make                        LSTM (Hochreiter & Schmidhuber, 1997) architecture is
                                                                                    a widely used recurrent network and it was demonstrated
    the parameters of the LSTM network θLSTM explicit to
                                                                                    to perform very well on a suite of reinforcement learn-
    stress that the same set of parameters governs the update
                                                                                    ing problems (Mnih et al., 2016). LSTM uses 316 hid-
    for each of the r groups within the dLSTM.
                                                                                    den units2 and its inputs are the feature representation of
    At each time step only the corresponding part of the state is                   an observation and the previous action of the agent. Action
    updated and the output is pooled across the previous c out-                     probabilities and the value function estimate are regressed
    puts. This allows the r groups of cores inside the dLSTM                        from its hidden state. All the methods the same CNN ar-
    to preserve the memories for long periods, yet the dLSTM                        chitecture, input pre-processing, and an action repeat of 4.
    as a whole is still able to process and learn from every in-
    put experience, and is also able to update its output at ev-
                                                                                    Optimisation. We use the A3C method (Mnih et al.,
    ery step. This idea is similar to clockwork RNNs (Koutnı́k
                                                                                    2016) for all reinforcement learning experiments. It
    et al., 2014), however there the top level “ticks” at a fixed,
                                                                                    was shown to achieve state-of-the-art results on sev-
    slow pace, whereas the dLSTM observes all the available
                                                                                    eral challenging benchmarks (Mnih et al., 2016). We
    training data instead. In the experiments we set r = 10,
                                                                                    cut the trajectory and run backpropagation through time
    and this was also used as the predictions horizon, c.
                                                                                    (BPTT) (Mozer, 1989) after K forward passes of a net-
                                                                                    work or if a terminal signal is received. For FuN K =
    5. Experiments                                                                  400, for LSTM, unless otherwise stated, K = 40. We
                                                                                    discuss different choice of K for LSTM in section 5.2.
    The goal of our experiments is to demonstrate that FuN
                                                                                    The optimization process runs 32 asynchronous threads us-
    learns non-trivial, helpful, and interpretable sub-policies
                                                                                    ing shared RMSProp. There are 3 hyper-parameters in
    and sub-goals, and also to validate components of the archi-
                                                                                    FuN and 2 in the LSTM baselines. For each method,
    tecture. We start by describing technical details of the ex-
                                                                                       2
    perimental setup and then present results on Montezuma’s                             This choice means that FuN and the LSTM baseline to have
                                                                                    roughly the same number of total parameters.

## Page 6

FeUdal Networks for Hierarchical Reinforcement Learning




   Example frame                                  LSTM                         Full FuN                  sub-policy 1                   sub-policy 2                  sub-policy 3                sub-policy 4

 Figure 3. Visualisation of sub-policies learnt on sea quest game. We sample a random goal and feed it as a constant conditioning for the
 Worker and record its behaviour. We filter out only the image of the ship and average the frames, acquiring the heat-map of agents spatial
 location. From left to right: i) an example frame of the game ii) policy learnt by LSTM baseline iii) full policy learnt by FuN followed
 by set of different sub-policies. Notice how sub-policies are concentrated around different areas of the playable space. Sub-policy 3 is
 used to swim up for oxygen.

          5000
                          m s _pa c m a n          4500
                                                                   a m ida r          3500
                                                                                                      g ra vita r            1800
                                                                                                                                             e nduro           8000
                                                                                                                                                                               fros tbite
                                                   4000
                                                                                      3000
                                                                                                                             1600                              7000                                    FuN, 0.95
          4000                                     3500
                                                                                      2500
                                                                                                                             1400
                                                                                                                                                               6000                                    FuN, 0.99
                                                   3000                                                                      1200
          3000
                                                                                                                                                               5000                                    LSTM, 0.95
                                                                                      2000

 Sc ore
                                                   2500                                                                      1000
                                                                                                                                                               4000                                    LSTM, 0.99
                                                   2000                               1500                                    800
          2000
                                                   1500                                                                       600
                                                                                                                                                               3000                                    LSTM, 0.99,
                                                   1000
                                                                                      1000
                                                                                                                              400
                                                                                                                                                               2000                                    BPTT=100
          1000
                                                                                       500                                                                     1000
                                                    500                                                                       200

             0                                        0                                  0                                      0                                 0
                 0   50      100   150      200           0   50   100   150   200           0   50    100     150     200          0   50   100   150   200          0   50    100   150   200


         16000
                     s pa c e _inva de rs         40000
                                                                    he ro            70000
                                                                                                      s e a q ue s t         3500
                                                                                                                                              a lie n           700
                                                                                                                                                                               bre a kout

         14000                                    35000                              60000                                   3000                               600

         12000                                    30000
                                                                                     50000                                   2500                               500
         10000                                    25000
                                                                                     40000                                   2000                               400

Sc ore
          8000                                    20000
                                                                                     30000                                   1500                               300
          6000                                    15000
                                                                                     20000                                   1000                               200
          4000                                    10000

          2000                                     5000                              10000                                    500                               100


             0                                        0                                  0                                      0                                 0
                 0   50      100   150      200           0   50   100   150   200           0   50    100     150     200          0   50   100   150   200          0   50    100   150   200
                     Tra ining e poc hs                       Tra ining e poc hs                 Tra ining e poc hs                     Tra ining e poc hs                Tra ining e poc hs


 Figure 4. ATARI training curves. Epochs corresponds to a million training steps of an agent. The value is the average per episode score
 of top 5 agents, according to the final score. We used two different discount factors 0.95 and 0.99.


 we ran 100 experiments, each using randomly sampled                                                                         hyper-parameter search for the LSTM baseline to see any
 hyper-parameters. Learning rate and entropy penalty                                                                         progress at all for that model. We have experimented with
 were sampled from a LogUniform(10−4 , 10−3 ) interval                                                                       many different hyper-parameter configurations for LSTM
 for LSTM. For FuN the learning rate was sampled from                                                                        baseline, for instance expanding learning rate search to
 LogUniform(10−4.5 , 10−3.5 ), to account for higher gradi-                                                                  LogUniform(10−3 , 10−2 ), and we report on the configu-
 ents due to longer BPTT unrolls. The learning rate was                                                                      ration that worked best. We use a small discount 0.99 for
 linearly annealed from a sampled value to half the initial                                                                  LSTM; for FuN we use 0.99 in Worker and 0.999 in Man-
 rate for all agents. To explore intrinsic motivation in FuN,                                                                ager. Figure 2b analyses the sub-goals learnt by FuN in
 we sample its weight α ∼ Uniform(0, 1). We define a                                                                         the first room. They turn out to be meaningful milestones,
 training epoch as one million observations. When report-                                                                    which bridge the agents progress to its first extrinsic re-
 ing learning curves, we plot the average episode score of                                                                   ward – picking up the key. Interestingly, two of the learnt
 the top 5 agents (according to the final score) against the                                                                 sub-goals correspond to roughly the same locations as the
 training epochs. For all ATARI experiments we clip the                                                                      ones hand-crafted in (Kulkarni et al., 2016) (ladder and
 reward to [−1, +1] interval                                                                                                 key), but here they are learnt by the agent itself. Figure 2a
                                                                                                                             plots the learning curves. Notice how FuN starts learning
 5.1. Montezuma’s revenge                                                                                                    much earlier and achieves much higher scores. It takes
                                                                                                                             > 300 epochs for LSTM to reach the score 400, which
 Montezuma’s revenge is one of the hardest games avail-                                                                      corresponds to solving the first room (take the key, open
 able through the ALE (Bellemare et al., 2012). The game                                                                     a door); it stagnates at that score until about 900 epochs,
 is infamous for challenging agents with lethal traps and                                                                    when it starts exploring further. FuN solves the first room
 sparse rewards. We had to broaden and intensify our

## Page 7

FeUdal Networks for Hierarchical Reinforcement Learning

in less than 200 epochs and immediately moves on to ex-         Qualitative analysis on Seaquest To qualitatively in-
plore further, eventually visiting several other rooms and      spect sub-policies learnt by the Worker we use the follow-
scoring up to 2600 points.                                      ing procedure: first, we record goals emitted by Manager
                                                                during the play; we then sample one of them and provide
5.2. ATARI                                                      it as a constant input to the Worker for the duration of an
                                                                episode and record its behaviour. This allows us to quali-
Experiments in this section validate that the capabilities of   tatively inspect what kind of sub-policies emerge. Figure 3
FuN go beyond what standard tools for long-term credit          plots sub-policies learnt on the seaquest game. Notice how
assignment – discount factors and BPTT unroll length –          different options correspond to rough spatial positions or
can provide for a baseline LSTM agent. We use two dis-          manoeuvres for the agent’s submarine – for instance sub-
counts 0.99 and 0.95 for both FuN and LSTM agents.              policy 3 corresponds to swimming up for air.
(For the experiments on FuN only the discount for the
Manager changes, while the Worker’s discount is fixed at
                                                                Option-critic architecture (Bacon et al., 2017) is, to
0.95.) For the LSTM we explore BPTT of 40 and 100,
                                                                the best of our knowledge, the only other end-to-end train-
while for FuN we use a BPTT unroll of 400. For LSTM
                                                                able system with sub-policies. The experimental results for
with BPTT 100 we search for learning rate in the inter-
                                                                Option-Critic on 4 ATARI (Bacon et al., 2017) games show
val LogUniform(10−4.5 , 10−3.5 ), as for FuN. We use a di-
                                                                scores similar those from a flat DQN (Mnih et al., 2015)
verse set of ATARI games, some of which involve long-
                                                                baseline agent. Notice that our baseline (Mnih et al., 2016)
term credit assignment and some which are more reactive.
                                                                is much stronger than DQN. We also ran FuN on the same
Figure 4 plots the learning curves. A few categories            games as Option-Critic (Asterix, Ms. Pacman, Seaquest
emerge. On Ms. Pacman, Amidar, and Gravitar FuN with            and Zaxxon) and after 200 epochs it achieves a similar
a low Manager discount of 0.99 strongly outperforms all         score on Seaquest, doubles it on Ms. Pacman, more than
other methods. All of these games are known to require          triples it on Zaxxon and gets more than 20x improvement
long-term reasoning to play well. Enduro stands out as all      on Asterix. Figure 7 presents our results on Asterix and
the LSTM agents completely fail at it. In this game the         Zaxxon. We took the approximate performance of Option-
agent controls a racing car and scores points for overtak-      Critic from the original paper – 8000 for Asterix and 6000
ing other racers; this requires accelerating and steering for   for Zaxxon. Plots in the original paper also suggest that
significant amount of time before the first reward is expe-     score stagnates around these levels, notice that our score
rienced. Frostbite is a hard game (Vezhnevets et al., 2016;     keeps going up.
Lake et al., 2016) that requires both long-term credit as-
signment and good exploration. The best-performing frost-       5.3. Memory in Labyrinth
bite agent is FuN with 0.95 Manager discount, which out-
performs the rest by a factor of 7. On Hero and Space           DeepMind Lab (Beattie et al., 2016) is a first-person 3D
Invaders all agents perform equally well. On Seaquest           game platform extended from OpenArena. It’s a visually
and Breakout, the baseline LSTM with a more aggressive          complex 3D environment with agent actions corresponding
discount of 0.95 is the best. This suggests that in these       to movement and orientation. We use 4 different levels that
games long-term credit assignment is not important and          test long-term credit assignment and visual memory:
the agent is better off optimising more immediate rewards
in a greedy fashion. Alien is the only game where us-           Water maze is a reproduction of the Morris water maze
ing different discounts doesn’t meaningfully influence the      experiment (Morris, 1981) from the behavioural science lit-
agents performance; here we see the baseline LSTM out-          erature. An agent is dropped into a circular pool of wa-
performs our FuN model, although both still achieve a sat-      ter with a concealed platform at unknown random location.
isfactory scores. We provide qualitative analysis of sub-       The agent can move around and upon stepping on the plat-
policies learnt on Seaquest in supplementary material.          form it receives a reward and the trial restarts. The platform
                                                                remains in the same location for the rest of the episode,
Note how using an unroll for BPTT=100 in the baseline
                                                                while agent starts each trial at a random location. The walls
LSTM significantly hurts its performance (hence we do not
                                                                of the pool are decorated with visual cues to assist localisa-
explore longer unrolls), while FuN performs very well with
                                                                tion.
BPTT of 400 thanks to its ability to leverage the dLSTM.
Being able to train a recurrent network over very long se-
quences could be an enabling tool for many memory related       T-maze is another classic animal cognition test. The
task, as we demonstrate in section 5.3.                         agent spawns in a small T-shaped maze. Two objects with
                                                                randomly chosen shape and colour are spawned at the left
                                                                and right ”baiting” locations. One of them is assigned a re-
                                                                ward of +1 and the other a reward of -1. When the agent

## Page 8

FeUdal Networks for Hierarchical Reinforcement Learning




    +10                        -10       -1                     +1
                                                                                                    Goal




                      +1                                                                                                                                   Goal




         non-match                                 T-maze
                                        (a)                                                                                                    (b)

 Figure 5. a) Schematic illustration of t-maze and non-match domains b) FuN in water maze. First two plots from the left, are a visual-
 isation of FuN trajectories during one episode. The first trajectory (green) performs a search for the target in different locations, while
 subsequent ones (other colours) perform searches along a circle of a fixed radius matched to that of the target, always finding the target.
 The rightmost plot visualises different learnt sub-policies, produced by sampling a random g and fixing it for 200 steps. Each colour
 corresponds to a different g, the black circle represents the starting location.

                      60               non-match                           10                  T-maze                   20            T-maze+               50           Water maze
                                                                                                                                    FuN                     45           FuN
                      50                                                    8                                           15          LSTM                    40           LSTM
                      40                                                    6                                                                               35
                                                                                                                        10
            Score
                                                                                                                                                            30
                      30                                                    4
                                                                                                                         5                                  25
                      20                                                    2                                                                               20
                      10                                   FuN              0                                    FuN     0                                  15
                                                           LSTM                                                  LSTM                                       10
                       0                                                    2                                            5                                   5
                           0    20 40 60 80 100 120 140                         0    20 40 60 80 100 120 140                 0   20 40 60 80 100 120 140          0   20 40 60 80 100 120 140
                                     Training epochs                                      Training epochs                         Training epochs                      Training epochs
                                                                                Figure 6. Training curves for memory tasks on Labyrinth.


                                      a s te rix                                           za xxon
         250000                                                25000                                                             played in one of two display pods. There is a pad in the
                                               FuN                                         FuN
         200000
                                               Option-Critic
                                                               20000
                                                                                           Option-Critic                         middle, which upon touching, the agent is rewarded with 1
                                                                                                                                 point, and is teleported to a second room which has two ob-
         150000                                                15000
                                                                                                                                 jects in it, one of which matches the object in the previous
Sc ore                                                                                                                           room. Collecting the matching object gives a reward of -10
         100000                                                10000

                                                                                                                                 points, collecting the non matching object gives a reward of
          50000                                                 5000
                                                                                                                                 10 points. Once either is collected, the agent is teleported
              0
                  0             50       100        150
                                                                   0
                                                                       0             50       100          150
                                                                                                                                 back to the first room, with the same object being shown.
                               Tra ining e poc hs                                   Tra ining e poc hs
                                                                                                                                 For all agents we include reward as a part of the observa-
                                                                                                                                 tion. Figure 5a illustrates T-maze and non-match environ-
 Figure 7. Comparison to Option-Critic on Zaxxon and Asterix.
 Score for Option-Critic is taken from the original paper                                                                        ments and figure 6 plots the learning curves. FuN consi-
                                                                                                                                 tently outperforms the LSTM baseline – it learns faster and
                                                                                                                                 also reaches a higher final reward. We analyse the FuN
                                                                                                                                 agent’s behaviour in more detail in Figure 5b. It demon-
 collects one of the objects, it receives the reward and is re-
                                                                                                                                 strates that FuN learns meaningful sub-policies, which are
 spawned at the beginning of the T-maze. The objects are
                                                                                                                                 then efficiently integrated with memory to produce reward-
 also re-instantiated in the same locations and with the same
                                                                                                                                 ing behaviour. Interestingly, the LSTM agent doesn’t ap-
 rewards on the re-spawn event. The agent should remem-
                                                                                                                                 pear to use its memory for water maze task at all, always
 ber which object gives the positive reward across re-spawns
                                                                                                                                 circling the maze at the roughly the same radius.
 and collect it as many times as possible within the fixed
 time given for the episode. T-maze+ is a modification of
 T-maze, where at each trial the length of corridors can vary,                                                                   5.4. Ablative analysis
 adding additional dimension of complexity.                                                                                      This section empirically validates the main innovations of
                                                                                                                                 this paper: transition policy gradient for training the Man-
 Non-match is a visual memorisation task. Each trial be-                                                                         ager; relative rather than absolute goals; lower temporal
 gins in small room with an out of reach object being dis-                                                                       resolution for Manager; intrinsic motivation for the Worker.

## Page 9

FeUdal Networks for Hierarchical Reinforcement Learning

         5000
                         m s _pa c m a n             4500
                                                                         a m ida r                    3500
                                                                                                                       g ra vita r              1600
                                                                                                                                                                 e nduro
                                                     4000                                                                                       1400
                                                                                                      3000
         4000                                        3500                                                                                                                                 FuN
                                                                                                                                                1200
                                                                                                      2500
                                                     3000                                                                                                                                 Non fe uda l FuN
                                                                                                                                                1000
         3000
                                                                                                      2000
                                                                                                                                                                                          Pure fe uda l FuN

Sc ore
                                                     2500
                                                                                                                                                 800                                      Ma na g e r via PG
                                                     2000                                             1500                                                                                Abs olute g oa ls
         2000
                                                                                                                                                 600
                                                     1500
                                                                                                      1000
                                                                                                                                                 400
         1000                                        1000
                                                                                                       500                                       200
                                                      500

            0                                           0                                                0                                         0
                0   50      100         150    200          0    50      100         150    200              0   50    100         150    200          0   50    100         150    200
                    Tra ining e poc hs                           Tra ining e poc hs                              Tra ining e poc hs                        Tra ining e poc hs


                                                                                                 Figure 8. Ablative analysis

         3500
                           fros tbite                4000
                                                                      m s _pa c m a n                 2000
                                                                                                                       a m ida r                4500
                                                                                                                                                           s pa c e _inva de rs
                                                                                                                                                4000                                      FuN
         3000                                        3500
                                                                                                                                                                                          FuN tra ns fe r
                                                                                                                                                3500
                                                     3000                                             1500                                                                                LSTM tra ns fe r
         2500
                                                                                                                                                3000
                                                     2500                                                                                                                                 LSTM
         2000

Sc ore
                                                                                                                                                2500
                                                     2000                                             1000
         1500                                                                                                                                   2000
                                                     1500
                                                                                                                                                1500
         1000
                                                     1000                                              500
                                                                                                                                                1000
          500                                         500                                                                                        500

            0                                           0                                                0                                         0
                0    50           100         150           0     50           100         150               0    50         100         150           0    50         100         150



                                                                                           Figure 9. Action repeat transfer


 Transition policy gradient First we consider a ‘non-                                                                  overwhelmed by the recurrent gradient. Reducing the hori-
 Feudal’ FuN – it has exactly the same network architecture                                                            zon c to 1 did hurt the performance, although interestingly
 as FuN, but the Managers output g is trained with gradi-                                                              less so than other ablations. It seems that even at high tem-
 ents coming directly from the Worker and no intrinsic re-                                                             poral resolution Manager captures certain properties of the
 ward is used, much like in Option-Critic architecture (Ba-                                                            underlying MDP and communicate them down to Worker
 con et al., 2017). Second, g is learnt using a standard                                                               in a helpful way. This confirms that by learning in two sep-
 policy gradient approach with the Manager emitting the                                                                arate formulations FuN is able to capture richer structural
 mean of a Gaussian distribution from which goals are sam-                                                             properties of the environment and thus train faster.
 pled (as if the Manager were solving a continuous control
 problem (Schulman et al., 2016; Mnih et al., 2016; Lilli-                                                             Intrinsic motivation weight. This section look at the im-
 crap et al., 2015)). Third, we explore a variant of FuN in                                                            pact of the weight α, which regulates the relative weight of
 which g specifies absolute, rather than relative/directional,                                                         intrinsic reward (if α = 0 then intrinsic reward is not used).
 goals (and the Worker’s intrinsic reward is adjusted accord-                                                          We train agents with learning rate and entropy penalty fixed
 ingly) but otherwise everything is the same. The experi-                                                              to 10−3.5 and only vary α between [0, 1]. Figure 11 shows
 ments (Figure 8) reveal that, although alternatives do work                                                           scatter plots of agents final score vs α hyper-parameter.
 to some degree their performance is significantly inferior.                                                           Notice a clear correlation between the score and high value
 We also evaluate a purely feudal version of FuN – in which                                                            of α on gravitar and amidar; however on other games the
 the Worker is trained from the intrinsic reward alone. This                                                           optimal value of α can be less than to 1.
 ablation performs better than other, but still inferior to the
 full FuN approach. It shows that allowing the Worker to
                                                                                                                       Dilate LSTM agent baseline One of innovations this
 experience the external reward is beneficial.
                                                                                                                       paper presents is dLSTM design for a Recurrent net-
                                                                                                                       work.     In principle, it could alone be used in an
 Temporal resolution ablations. An important feature of                                                                agent on top of a CNN, without the rest of FuN struc-
 FuN is the ability of the Manager to operate at a low tem-                                                            tures. We evaluate such an agent as an additional base-
 poral resolution. This is achieved through dilation in the                                                            line. We use the same hyper-parameters as for FuN –
 LSTM and through the prediction horizon c. To investigate                                                             BPTT=400, discount = 0.99, learning rate sampled in
 their influence we use two baselines: i) the Manager uses                                                             the interval LogUniform(10−4.5 , 10−3.5 ), entropy penalty
 a vanilla LSTM with no dilation; ii) FuN with Manager’s                                                               LogUniform(10−4 , 10−3 ). Figure 12 plots the learning
 prediction horizon c = 1. Figure 10 presents the results.                                                             curves for FuN, LSTM and dLSTM agents. dLSTM gen-
 The non-dilated LSTM fails catastrophically, most likely                                                              erally underperforms both LSTM and FuN. The power of

## Page 10

FeUdal Networks for Hierarchical Reinforcement Learning

         5000
                                  ms_pacman                    4500
                                                                                  amidar                       3500
                                                                                                                                            gravitar                           1600
                                                                                                                                                                                                    enduro
                                                               4000                                                                                                            1400
                                                                                                               3000                                                                                                                    FuN
         4000                                                  3500
                                                                                                                                                                               1200                                                    No dilation
                                                                                                               2500
                                                               3000                                                                                                                                                                    Manager horizon =1
                                                                                                                                                                               1000
         3000


Score
                                                               2500                                            2000
                                                                                                                                                                                800
                                                               2000                                            1500
         2000
                                                                                                                                                                                600
                                                               1500
                                                                                                               1000
                                                                                                                                                                                400
         1000                                                  1000
                                                                                                                    500                                                         200
                                                                500

               0                                                  0                                                   0                                                           0
                   0         50      100    150    200                0    50     100     150         200                 0          50         100         150    200                 0   50       100    150     200
                             Training epochs                                Training epochs                                          Training epochs                                       Training epochs


Figure 10. Learning curves for ablations of FuN that investigate influence of dLSTM in the Manager and Managers prediction horizon
c. No dilation – FuN trained with a regular LSTM in the Manager; Manager horizon =1 – FuN trained with c = 1.

                                    gravitar                                      amidar                                                          ms. pacman                                                     enduro
        3000                                                                                                                  3500
                                                                  4000
                                                                                                                              3000                                                         1500
        2500
                                                                  3000                                                        2500
        2000




reward
                                                                                                                                                                                           1000
                                                                                                                              2000
        1500                                                      2000
                                                                                                                              1500
                                                                                                                                                                                           500
        1000
                                                                  1000                                                        1000
         500
                                                                                                                              500                                                            0
                                                                      0
          0                                                                                                                     0

         500                                                      1000                                                         500                                                          500
           0.2         0.0    0.2     0.4   0.6   0.8    1.0         0.2    0.0   0.2   0.4     0.6     0.8   1.0                0.2      0.0         0.2    0.4   0.6   0.8     1.0          0.2    0.0   0.2    0.4    0.6   0.8   1.0




                                                    Figure 11. Scatter plot of agents reward after 200 epochs vs intrinsic reward weight α.


dLSTM is in the ability to operate at lower temporal reso-                                                                                 but explicitly temporally sensitive aspects of the agent.)
lution, which is useful in the Manager, but not so much on                                                                                 We then train this agent without action repeat. As a base-
it’s own.                                                                                                                                  line we use an LSTM agent transferred in a similar way
                                                                                                                                           (with adjusted discounts) as well as FuN and LSTM agents
5.5. ATARI action repeat transfer                                                                                                          trained without action repeat from scratch. Figure 9 shows
                                                                                                                                           the corresponding learning curves. The transferred FuN
One of the advantages of FuN is the clear separation of du-                                                                                agent (green curve) significantly outperforms every other
ties between Manager and Worker. The Manager learns a                                                                                      method. Furthermore it shows positive transfer on each en-
transition policy, while the Worker learns to operate primi-                                                                               vironment, whereas LSTM only shows positive transfer on
tive actions to enact these transitions. This transition policy                                                                            Ms. Pacman.
is invariant to the underlying embodiment of the agent – the
way its primitive actions translate into state space transi-
tions. Potentially, the transition policy can be transferred                                                                               6. Discussion and future work
between agents with different embodiment – e.g. robot                                                                                      How to create agents that can learn to decompose their be-
models with physical design or different operational fre-                                                                                  haviour into meaningful primitives and then reuse them to
quency. We provide evidence towards that possibility by                                                                                    more efficiently acquire new behaviours is a long standing
transferring policies across agents with different action re-                                                                              research question. The solution to this question may be an
peat on ATARI.3                                                                                                                            important stepping stone towards agents with general in-
To perform transfer, we initialise the FuN system with pa-                                                                                 telligence and competence. This paper introduced FeUdal
rameters extracted from an agent trained with action re-                                                                                   Networks, a novel architecture that formulates sub-goals as
peat of 4 and then make the following adjustments: (i)                                                                                     directions in latent state space, which, if followed, translate
we accordingly adjust the discounts for all rewards; (ii)                                                                                  into a meaningful behavioural primitives. FuN clearly sep-
we increase the dilation of the dLSTM by a factor of 4;                                                                                    arates the module that discovers and sets sub-goals from
(iii) we increase the Manager’s goal horizon c by a fac-                                                                                   the module that generates the behaviour through primitive
tor of 4. (These modifications adapt all the “hard-wired”                                                                                  actions. This creates a natural hierarchy that is stable and
    3
                                                                                                                                           allows both modules to learn in complementary ways. Our
      Action repeat is a heuristic used in all successful                                                                                  experiments clearly demonstrate that this makes long-term
agents (Mnih et al., 2015; 2016; Bellemare et al., 2016b; Vezh-
nevets et al., 2016). It enables better exploration, eases credit as-
                                                                                                                                           credit assignment and memorisation more tractable. This
signment, and saves computation by repeating any action chosen                                                                             also opens many avenues for further research, for instance:
by the agent several (= 4) times.                                                                                                          deeper hierarchies can be constructed by setting goals at

## Page 11

FeUdal Networks for Hierarchical Reinforcement Learning


                  5000            ms_pacman           4500              amidar              3500            gravitar            1600            enduro            3000            frostbite
                              FuN                     4000          FuN                                 FuN                     1400        FuN                                               FuN
                              LSTM                                  LSTM                    3000        LSTM                                LSTM                  2500                        LSTM
                  4000                                3500
                              dLSTM                                 dLSTM                   2500        dLSTM                   1200        dLSTM                                             dLSTM
                                                      3000                                                                                                        2000
                  3000                                                                                                          1000
                                                      2500                                  2000
          Score   2000
                                                      2000                                  1500
                                                                                                                                 800                              1500
                                                                                                                                 600
                                                      1500                                                                                                        1000
                                                                                            1000                                 400
                  1000                                1000
                                                                                             500                                                                   500
                                                       500                                                                       200
                     0                                   0                                     0                                   0                                 0
                         0   50    100   150   200           0     50   100   150   200            0   50   100   150   200            0   50   100   150   200          0   50   100   150   200
                 16000       space_invaders          40000               hero               4500            seaquest            3500             alien             600            breakout
                 14000        FuN                    35000                                  4000                                            FuN                               FuN
                              LSTM                                                                                              3000        LSTM                   500        LSTM
                                                                                            3500                                            dLSTM                             dLSTM
                 12000        dLSTM                  30000                                                                      2500
                                                                                            3000                                                                   400
                 10000                               25000
                                                                                            2500                                2000
         Score    8000                               20000
                                                                                            2000                                1500
                                                                                                                                                                   300
                  6000                               15000
                                                                                            1500                                                                   200
                  4000                               10000                          FuN                                 FuN     1000
                                                                                            1000
                  2000                                5000
                                                                                    LSTM                                LSTM     500                               100
                                                                                    dLSTM    500                        dLSTM
                     0                                   0                                     0                                   0                                 0
                         0   50    100   150   200           0     50   100   150   200            0   50   100   150   200            0   50   100   150   200          0   50   100   150   200
                             Training epochs                       Training epochs                     Training epochs                     Training epochs                   Training epochs



                                    Figure 12. Learning curves for dLSTM based agent with LSTM and FuN for comparison.


multiple time scales, scaling agents to truly large environ-                                                                    An evaluation platform for general agents. Journal of
ments with sparse rewards and partial observability. The                                                                        Artificial Intelligence Research, 2012.
modular structure of FuN is also lends itself to transfer and
multitask learning – learnt behavioural primitives can be                                                                     Bellemare, Marc G., Ostrovski, Georg, Guez, Arthur,
re-used to acquire new complex skills, or alternatively the                                                                     Thomas, Philip S., and Munos, Rémi. Increasing the ac-
transitional policies of the Manager can be transferred to                                                                      tion gap: New operators for reinforcement learning. In
agents with different embodiment.                                                                                               Proceedings of the AAAI Conference on Artificial Intel-
                                                                                                                                ligence, 2016b.
7. Acknowledgements                                                                                                           Boutilier, Craig, Brafman, Ronen I, and Geib, Christopher.
We thank Alex Graves, Daan Wierstra, Olivier Pietquin,                                                                          Prioritized goal decomposition of markov decision pro-
Oriol Vinyals, Joseph Modayil and Vlad Mnih for many                                                                            cesses: Toward a synthesis of classical and decision the-
helpful discussions, suggestions and comments on the pa-                                                                        oretic planning. In IJCAI, 1997.
per.
                                                                                                                              Dayan, Peter. Improving generalization for temporal dif-
                                                                                                                                ference learning: The successor representation. Neural
References                                                                                                                      Computation, 1993.
Bacon, Pierre-Luc, Precup, Doina, and Harb, Jean. The
                                                                                                                              Dayan, Peter and Hinton, Geoffrey E. Feudal reinforce-
  option-critic architecture. In AAAI, 2017.
                                                                                                                                ment learning. In NIPS. Morgan Kaufmann Publishers,
                                                                                                                                1993.
Beattie, Charles, Leibo, Joel Z., Teplyashin, Denis, Ward,
  Tom, Wainwright, Marcus, Küttler, Heinrich, Lefrancq,                                                                      Dietterich, Thomas G. Hierarchical reinforcement learning
  Andrew, Green, Simon, Valdés, Vı́ctor, Sadik, Amir,                                                                          with the maxq value function decomposition. J. Artif.
  Schrittwieser, Julian, Anderson, Keith, York, Sarah,                                                                          Intell. Res.(JAIR), 2000.
  Cant, Max, Cain, Adam, Bolton, Adrian, Gaffney,
  Stephen, King, Helen, Hassabis, Demis, Legg, Shane,                                                                         Hochreiter, Sepp and Schmidhuber, Jürgen. Long short-
  and Petersen, Stig. Deepmind lab. arXiv preprint                                                                              term memory. Neural computation, 1997.
  arXiv:1612.03801, 2016.
                                                                                                                              Jaderberg, Max, Mnih, Volodymyr, Czarnecki, Woj-
Bellemare, Marc, Srinivasan, Sriram, Ostrovski, Georg,                                                                          ciech Marian, Schaul, Tom, Leibo, Joel Z, Silver,
  Schaul, Tom, Saxton, David, and Munos, Remi. Uni-                                                                             David, and Kavukcuoglu, Koray. Reinforcement learn-
  fying count-based exploration and intrinsic motivation.                                                                       ing with unsupervised auxiliary tasks. arXiv preprint
  In NIPS, 2016a.                                                                                                               arXiv:1611.05397, 2016.

Bellemare, Marc G, Naddaf, Yavar, Veness, Joel, and                                                                           Kaelbling, Leslie Pack. Hierarchical learning in stochastic
  Bowling, Michael. The arcade learning environment:                                                                            domains: Preliminary results. In ICML, 2014.

## Page 12

FeUdal Networks for Hierarchical Reinforcement Learning

Koutnı́k, Jan, Greff, Klaus, Gomez, Faustino, and Schmid-     Schaul, Tom, Horgan, Dan, Gregor, Karol, and Silver,
  huber, Jürgen. A clockwork rnn. In ICML, 2014.               David. Universal value function approximators. ICML,
                                                                2015.
Kulkarni, Tejas D., Narasimhan, Karthik R., Saeedi, Arda-
  van, and Tenenbaum, Joshua B. Hierarchical deep rein-       Schmidhuber, Jürgen. Neural sequence chunkers. Techni-
  forcement learning: Integrating temporal abstraction and      cal report, 1991.
  intrinsic motivation. arXiv preprint arXiv:1604.06057,
  2016.                                                       Schulman, John, Levine, Sergey, Moritz, Philipp, Jordan,
                                                                Michael I, and Abbeel, Pieter. Trust region policy opti-
Lake, Brenden M, Ullman, Tomer D, Tenenbaum,                    mization. In ICML, 2015.
  Joshua B, and Gershman, Samuel J. Building ma-
  chines that learn and think like people. arXiv preprint     Schulman, John, Moritz, Philipp, Levine, Sergey, Jordan,
  arXiv:1604.00289, 2016.                                       Michael, and Abbeel, Pieter. High-dimensional con-
                                                                tinuous control using generalized advantage estimation.
Levine, Sergey, Finn, Chelsea, Darrell, Trevor, and Abbeel,     ICLR, 2016.
  Pieter. End-to-end training of deep visuomotor policies.
  arXiv preprint arXiv:1504.00702, 2015.                      Sutton, Richard S. Td models: Modeling the world at a
                                                                mixture of time scales. In ICML, 1995.
Lillicrap, Timothy P, Hunt, Jonathan J, Pritzel, Alexander,
  Heess, Nicolas, Erez, Tom, Tassa, Yuval, Silver, David,     Sutton, Richard S, Precup, Doina, and Singh, Satinder. Be-
  and Wierstra, Daan. Continuous control with deep re-          tween mdps and semi-mdps: A framework for temporal
  inforcement learning. arXiv preprint arXiv:1509.02971,        abstraction in reinforcement learning. Artificial intelli-
  2015.                                                         gence, 1999.
Mnih, Volodymyr, Kavukcuoglu, Koray, Silver, David,           Tessler, Chen, Givony, Shahar, Zahavy, Tom, Mankowitz,
 Rusu, Andrei A., Veness, Joel, Bellemare, Marc G.,             Daniel J, and Mannor, Shie. A deep hierarchical ap-
 Graves, Alex, Riedmiller, Martin, Fidjeland, Andreas K.,       proach to lifelong learning in minecraft. arXiv preprint
 Ostrovski, Georg, Petersen, Stig, Beattie, Charles, Sadik,     arXiv:1604.07255, 2016.
 Amir, Antonoglou, Ioannis, King, Helen, Kumaran,
 Dharshan, Wierstra, Daan, Legg, Shane, and Hassabis,         Vezhnevets, Alexander, Mnih, Volodymyr, Osindero, Si-
 Demis. Human-level control through deep reinforcement          mon, Graves, Alex, Vinyals, Oriol, Agapiou, John, and
 learning. Nature, 518(7540):529–533, 02 2015.                  kavukcuoglu, koray. Strategic attentive writer for learn-
                                                                ing macro-actions. In NIPS, 2016.
Mnih, Volodymyr, Badia, Adria Puigdomenech, Mirza,
 Mehdi, Graves, Alex, Lillicrap, Timothy P, Harley, Tim,      Wiering, Marco and Schmidhuber, Jürgen. Hq-learning.
 Silver, David, and Kavukcuoglu, Koray. Asynchronous           Adaptive Behavior, 1997.
 methods for deep reinforcement learning. ICML, 2016.
                                                              Yu, Fisher and Koltun, Vladlen. Multi-scale context aggre-
Morris, Richard GM. Spatial localization does not require       gation by dilated convolutions. ICLR, 2016.
 the presence of local cues. Learning and motivation, 12
 (2):239–260, 1981.
Mozer, Michael C. A focused back-propagation algo-
 rithm for temporal pattern recognition. Complex sys-
 tems, 1989.
Parr, Ronald and Russell, Stuart. Reinforcement learning
  with hierarchies of machines. NIPS, 1998.
Precup, Doina. Temporal abstraction in reinforcement
  learning. PhD thesis, University of Massachusetts, 2000.
Precup, Doina, Sutton, Richard S, and Singh, Satinder P.
  Planning with closed-loop macro actions. Technical re-
  port, 1997.
Precup, Doina, Sutton, Richard S, and Singh, Satinder.
  Theoretical results on reinforcement learning with tem-
  porally abstract options. In European Conference on Ma-
  chine Learning (ECML). Springer, 1998.
