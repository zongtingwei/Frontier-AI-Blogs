# Decoupled Neural Interfaces using Synthetic Gradients

Source: https://arxiv.org/pdf/1608.05343

## Page 1

A!B
                                                                                                                                                                                        ˆA!B



                                                                                                                                                                         B              SB            MA B
                                                                                                                         B
                                                                                                                                                                                                          →

                                                                                                                                          SB         MA B
                                                                                                                                                       →




                                                             Decoupled Neural Interfaces using h
                                                                                              Synthetic Gradients
                                                                                                         ˆ
                                                                                                                       A→B         A!B     A!B
                                                                                                                                                                                        ˆA!B
                                                                                                                                   ˆA!B                            hA B
                                                                                                                                                                     →


                                                                                                                         A
                                                                                                                                                                         A
                                                         1                                1                   1                      1                       1
                                        Max Jaderberg        Wojciech Marian Czarnecki Simon Osindero Oriol Vinyals                       Alex Graves            David Silver 1
                                                                                     Koray Kavukcuoglu 1


                                                                Abstract                                     Legend:
                                                                                                                                                                                             …  …
                                                                                                                                                      A
                                             Training directed neural networks typically re-                 Forward connection,                                                               fi+2
                                                                                                             update locked
                                             quires forward-propagating data through a com-                                                    fBB          SB     MB




arXiv:1608.05343v2 [cs.LG] 3 Jul 2017
                                                                                                                                                                                                      i+1
                                             putation graph, followed by backpropagating er-
                                                                                                             Forward connection,                                             c
                                             ror signal, to produce weight updates. All lay-                 not update locked                                                                 fi+1            N
                                                                                                                                                                                                              Fi+
                                             ers, or more generally, modules, of the network
                                             are therefore locked, in the sense that they must               Error gradient              hA                                                           i
                                                                                                                                                                                                               F1i
                                             wait for the remainder of the network to execute                                              fA                                                   fi
                                             forwards and propagate error backwards before                    Synthetic error
                                                                                                              gradient
                                             they can be updated. In this work we break this                                                                                                 …  …
                                             constraint by decoupling modules by introduc-                                                       (a)                                           (b)
                                             ing a model of the future computation of the net-        Figure 1. General communication protocol between A and B. Af-
                                             work graph. These models predict what the re-            ter receiving the message hA from A, B can use its model of A,
                                             sult of the modelled subgraph will produce using         MB , to send back synthetic gradients δ̂A which are trained to ap-
                                             only local information. In particular we focus on        proximate real error gradients δA . Note that A does not need to
                                             modelling error gradients: by using the modelled         wait for any extra computation after itself to get the correct er-
                                             synthetic gradient in place of true backpropa-           ror gradients, hence decoupling the backward computation. The
                                                                                                      feedback model MB can also be conditioned on any privileged in-
                                             gated error gradients we decouple subgraphs,
                                                                                                      formation or context, c, available during training such as a label.
                                             and can update them independently and asyn-
                                             chronously i.e. we realise decoupled neural in-
                                             terfaces. We show results for feed-forward mod-
                                             els, where every layer is trained asynchronously,        creating a forward processing graph which defines the flow
                                             recurrent neural networks (RNNs) where predict-          of data from the network inputs, through each module, pro-
                                             ing one’s future gradient extends the time over          ducing network outputs. Defining a loss on outputs allows
                                             which the RNN can effectively model, and also            errors to be generated, and propagated back through the
                                             a hierarchical RNN system with ticking at differ-        network graph to provide a signal to update each module.
                                             ent timescales. Finally, we demonstrate that in          This process results in several forms of locking, namely:
                                             addition to predicting gradients, the same frame-        (i) Forward Locking – no module can process its incom-
                                             work can be used to predict inputs, resulting in         ing data before the previous nodes in the directed forward
                                             models which are decoupled in both the forward           graph have executed; (ii) Update Locking – no module can
                                             and backwards pass – amounting to independent            be updated before all dependent modules have executed in
                                             networks which co-learn such that they can be            forwards mode; also, in many credit-assignment algorithms
                                             composed into a single functioning corporation.          (including backpropagation (Rumelhart et al., 1986)) we
                                                                                                      have (iii) Backwards Locking – no module can be updated
                                                                                                      before all dependent modules have executed in both for-
                                        1. Introduction                                               wards mode and backwards mode.
                                        Each layer (or module) in a directed neural network can be    Forwards, update, and backwards locking constrain us to
                                        considered a computation step, that transforms its incom-     running and updating neural networks in a sequential, syn-
                                        ing data. These modules are connected via directed edges,     chronous manner. Though seemingly benign when training
                                           1                                                          simple feed-forward nets, this poses problems when think-
                                             DeepMind, London, UK. Correspondence to: Max Jaderberg
                                        <jaderberg@google.com>.                                       ing about creating systems of networks acting in multiple
                                                                                                      environments at different and possibly irregular or asyn-
                                                                                                      chronous timescales. For example, in complex systems

## Page 2

Decoupled Neural Interfaces using Synthetic Gradients

comprised of multiple asynchronous cooperative modules              ter & Bartlett, 2000) or critics for training neural net-
(or agents), it is undesirable and potentially unfeasible that      works (Schmidhuber, 1990). Most other works that aim
all networks are update locked. Another example is a dis-           to remove backpropagation do so with the goal of per-
tributed model, where part of the model is shared and used          forming biologically plausible credit assignment, but this
by many downstream clients – all clients must be fully ex-          doesn’t eliminate update locking between layers. E.g. tar-
ecuted and pass error gradients back to the shared model            get propagation (Lee et al., 2015; Bengio, 2014) removes
before the model can update, meaning the system trains              the reliance on passing gradients between layers, by in-
as fast as the slowest client. The possibility to parallelise       stead generating target activations which should be fitted
training of currently sequential systems could hugely speed         to. However these targets must still be generated sequen-
up computation time.                                                tially, propagating backwards through the network and lay-
                                                                    ers are therefore still update- and backwards-locked. Other
The goal of this work is to remove update locking for neural
                                                                    algorithms remove the backwards locking by allowing loss
networks. This is achieved by removing backpropagation.
                                                                    or rewards to be broadcast directly to each layer – e.g. RE-
To update weights θi of module i we drastically approxi-
                                                                    INFORCE (Williams, 1992) (considering all activations are
mate the function implied by backpropagation:
                                                                    actions), Kickback (Balduzzi et al., 2014a), and Policy Gra-
           ∂L                                         ∂hi           dient Coagent Networks (Thomas, 2011) – but still remain
               = fBprop ((hi , xi , yi , θi ), . . .)               update locked since they require rewards to be generated
           ∂θi                                        ∂θi
                                                                    by an output (or a global critic). While Real-Time Recur-
                               ∂h  i
               ≃ fˆBprop (hi )                                      rent Learning (Williams & Zipser, 1989) or approximations
                               ∂θi                                  such as (Ollivier & Charpiat, 2015; Tallec & Ollivier, 2017)
where h are activations, x are inputs, y is supervision, and        may seem a promising way to remove update locking, these
L is the overall loss to minimise. This leaves dependency           methods require maintaining the full (or approximate) gra-
only on hi – the information local to module i.                     dient of the current state with respect to the parameters.
                                                                    This is inherently not scalable and also requires the opti-
The premise of this method is based on a simple pro-                miser to have global knowledge of the network state. In
tocol for learnt communication, allowing neural network             contrast, by framing the interaction between layers as a lo-
modules to interact and be trained without update locking.          cal communication problem with DNI, we remove the need
While the communication protocol is general with respect            for global knowledge of the learning system. Other works
to the means of generating a training signal, here we fo-           such as (Taylor et al., 2016; Carreira-Perpinán & Wang,
cus on a specific implementation for networks trained with          2014) allow training of layers in parallel without backprop-
gradient descent – we replace a standard neural interface (a        agation, but in practice are not scalable to more complex
connection between two modules in a neural network) with            and generic network architectures.
a Decoupled Neural Interface (DNI). Most simply, when a
module (e.g. a layer) sends a message (activations) to an-
other module, there is an associated model which produces
                                                                    2. Decoupled Neural Interfaces
a predicted error gradient with respect to the message im-          We begin by describing the high-level communication pro-
mediately. The predicted gradient is a function of the mes-         tocol that is used to allow asynchronously learning agents
sage alone; there is no dependence on downstream events,            to communicate.
states or losses. The sender can then immediately use these
synthetic gradients to get an update, without incurring any         As shown in Fig. 1, Sender A sends a message hA to Re-
delay. And by removing update- and backwards locking                ceiver B. B has a model MB of the utility of the mes-
in this way, we can train networks without a synchronous            sage hA . B’s model of utility MB is used to predict the
backward pass. We also show preliminary results that ex-            feedback: an error signal δ̂A = MB (hA , sB , c) based on
tend this idea to also remove forward locking – resulting in        the message hA , the current state of B, sB , and potentially
networks whose modules can also be trained without a syn-           any other information, c, that this module is privy to dur-
chronous forward pass. When applied to RNNs we show                 ing training such as the label or context. The feedback δ̂A
that using synthetic gradients allows RNNs to model much            is sent back to A which allows A to be updated immedi-
greater time horizons than the limit imposed by truncat-            ately. In time, B can fully evaluate the true utility δA of the
ing backpropagation through time (BPTT). We also show               message received from A, and so B’s utility model can be
that using synthetic gradients to decouple a system of two          updated to fit the true utility, reducing the disparity between
RNNs running at different timescales can greatly increase           δ̂A and δA .
training speed of the faster RNN.                                   This protocol allows A to send messages to B in a way that
Our synthetic gradient model is most analogous to a                 A and B are update decoupled – A does not have to wait
value function which is used for gradient ascent (Bax-              for B to evaluate the true utility before it can be updated –

## Page 3

Decoupled Neural Interfaces using Synthetic Gradients

                                                                      ways this is simpler to reason about than feed-forward net-
                                                                      works or more general graphs.
                                                                      An RNN applied to infinite stream prediction can be
                                                                      viewed as an infinitely unrolled recurrent core module f
                                                                      with parameters θ, such that the forward graph is F1∞ =
                                                                      (fi )∞i=1 where fi = f ∀i and the core module propa-
Figure 2. (a) An RNN trained with truncated BPTT using DNI to         gates an output yi and state hi based on some input xi :
communicate over time: Every timestep a recurrent core takes          yi , hi = fi (xi , hi−1 ).
input and produces a hidden state ht and output yt which affects
a loss Lt . The core is unrolled for T steps (in this figure T =
                                                                      P∞a particular point in time t we wish to minimise
                                                                      At
                                                                         τ =t Lτ . Of course,
3). Gradients cannot propagate across the boundaries of BPTT,
                                                                                         P∞one cannot compute an update of the
which limits the time dependency the RNN can learn to model.          form θ ← θ − α τ =t ∂L  ∂θ due to the infinite future time
                                                                                                τ

However, the recurrent core includes a synthetic gradient model       dependency. Instead, generally one considers a tractable
which produces synthetic gradients δ̂t which can be used at the       time horizon T
boundaries of BPTT to enable the last set of unrolled cores to
communicate with the future ones. (b) In addition, as an auxiliary           ∞                    t+T              ∞
                                                                                                                X ∂Lτ ∂hT
                                                                             X ∂Lτ                X      ∂Lτ
task, the network can also be asked to do future synthetic gradient   θ−α                = θ − α(            +(      )    )
                            ˆ                                                τ =t
                                                                                    ∂θ              τ =t
                                                                                                          ∂θ      ∂hT ∂θ
prediction: an extra output δ̂t+T is computed every timestep, and                                               τ =T +1
                        ˆ                                                                         t+T
is trained to minimise kδ̂t+T − δ̂t+T k.                                                          X      ∂Lτ      ∂hT
                                                                                         = θ − α(            + δT     )
                                                                                                    τ =t
                                                                                                          ∂θ       ∂θ
and A can still learn to send messages of high utility to B.                                              Pt+T τ
                                                                      and as in truncated BPTT, calculates τ =t ∂L∂θ with back-
We can apply this protocol to neural networks communi-                propagation and approximates the remaining terms, beyond
cating, resulting in what we call Decoupled Neural Inter-             t + T , by using δT = 0. This limits the time horizon over
faces (DNI). For neural networks, the feedback error signal           which updates to θ can be learnt, effectively limiting the
δ̂A can take different forms, e.g. gradients can be used as           amount of temporal dependency an RNN can learn. The
the error signal to work with backpropagation, target mes-            approximation that δT = 0 is clearly naive, and by using
sages as the error signal to work with target propagation, or         an appropriately learned approximation we can hope to do
even a value (cumulative discounted future reward) to in-             better. Treating the connection between recurrent cores at
corporate into a reinforcement learning framework. How-               time t + T as a Decoupled Neural Interface we can approx-
ever, as a clear and easily analysable set of first steps into        imate δT , with δ̂T = MT (hT ) – a learned approximation
this important and mostly unexplored domain, we concen-               of the future loss gradients – as shown and described in
trate our empirical study on differentiable networks trained          Fig. 2 (a).
with backpropagation and gradient-based updates. There-
fore, we focus on producing error gradients as the feedback           This amounts to taking the infinitely unrolled RNN as the
δ̂A which we dub synthetic gradients.                                 full neural network F1∞ , and chunking it into an infinite
                                                                      number of sub-networks where the recurrent core is un-
                                                                      rolled for T steps, giving Ftt+T −1 . Inserting DNI between
Notation To facilitate our exposition, it’s useful to intro-          two adjacent sub-networks Ftt+T −1 and Ft+T   t+2T −1
                                                                                                                            allows
duce some notation. Without loss of generality, consider              the recurrent network to learn to communicate to its future
neural networks as a graph of function operations (a finite           self, without being update locked to its future self. From
chain graph in the case of a feed-forward models, an infi-            the view of the synthetic gradient model, the RNN is pre-
nite chain in the case of recurrent ones, and more generally          dicting its own error gradients.
a directed acyclic graph). The forward execution of the net-
work graph has a natural ordering due to the input depen-             The synthetic gradient model δ̂T = MT (hT ) is trained
dencies of each functional node. We denote the function               to predict the true gradients by minimising a distance
corresponding to step i in a graph execution as fi and the            d(δ̂T , δT ) to the target gradient δT – in practice we find
composition of functions (i.e. the forward graph) from step           L2 distance to work well. TheP    target gradient is ideally the
                                                                                                          ∞       ∂Lτ
i to step j inclusive as Fij . We denote the loss associated          true gradient of future loss, τ =T +1 ∂h      T
                                                                                                                      , but as this is
with layer, i, of the chain as Li .                                   not a tractable target to obtain, we can use a target gradient
                                                                      that is itself bootstrapped from a synthetic gradient and then
                                                                      backpropagated andPmixed with a number of steps of true
2.1. Synthetic Gradient for Recurrent Networks                                                 2T
                                                                      gradient, e.g. δT = τ =T +1 ∂h  ∂Lτ
                                                                                                         T
                                                                                                           + δ̂2T +1 ∂h
                                                                                                                     ∂hT . This boot-
                                                                                                                       2T


We begin by describing how our method of using synthetic              strapping is exactly analogous to bootstrapping value func-
gradients applies in the case of recurrent networks; in some          tions in reinforcement learning and allows temporal credit

## Page 4

hA B
  →                                       hA B
                                            →




      A                                         A


                                                                    Decoupled Neural Interfaces using Synthetic Gradients

                    …  …                   …     …                       …  …                                                    ∂L
                                                                                                where α is the learning rate and ∂h i
                                                                                                                                      is computed with back-
                                                                                                propagation. The reliance on δi means that the update to
                      fi+2                      fi+2                       fi+2      Mi+2
                                                                                                layer i can only occur after the remainder of the network,
MB                           i+1                                                      ˆi+1             N
                                                                                                i.e. Fi+1  (the sub-network of layers between layer i + 1
          c                                                                                     and layer N inclusive) has executed a full forward pass,
                      fi+1          N           fi+1            Mi+1       fi+1      Mi+1
                                   Fi+1                                                         generated the loss L(hN ), then backpropagated the gradi-
                             i                                                                  ent through every successor layer in reverse order. Layer i
                                    F1i                        ˆi                   ˆi                                          N
                                                                                                is therefore update locked to Fi+1  .
                       fi                        fi                         fi
                                                                                                                                              N
                                                                                                To remove the update locking of layer i to Fi+1   we can use
                    …  …                   …     …                       …  …                   the communication protocol described previously. Layer
                      (a)                             (b)                    (c)                i sends hi to layer i + 1, which has a communication
                                                                                                model Mi+1 that produces a synthetic error gradient δ̂i =
              Figure 3. (a) A section of a vanilla feed-forward neural network                  Mi+1 (hi ), as shown in Fig. 3 (b), which can be used im-
              F1N . (b) Incorporating one synthetic gradient model for the out-                 mediately to update layer i and all the other layers in F1i
              put of layer i. This results in two sub-networks F1i and Fi+1 N

              which can be updated independently. (c) Incorporating multiple                                                ∂hi
              synthetic gradient models after every layer results in N indepen-                           θn ← θn − α δ̂i       , n ∈ {1, . . . , i}.
                                                                                                                            ∂θn
              dently updated layers.
                                                                                                To train the parameters of the synthetic gradient model
                                                                                                Mi+1 , we simply wait for the true error gradient δi to be
              assignment to propagate beyond the boundary of truncated                          computed (after a full forwards and backwards execution
              BPTT.                                                                                 N
                                                                                                of Fi+1 ), and fit the synthetic gradient to the true gradients
              This training scheme can be implemented very efficiently                          by minimising kδ̂i − δi k22 .
              by exploiting the recurrent nature of the network, as shown
                                                                                                Furthermore, for a feed-forward network, we can use syn-
              in Fig. 10 in the Supplementary Material. In Sect. 3.1
                                                                                                thetic gradients as communication feedback to decouple
              we show results on sequence-to-sequence tasks and lan-
                                                                                                every layer in the network, as shown in Fig. 3 (c). The
              guage modelling, where using synthetic gradients extends
                                                                                                execution of this process is illustrated in Fig. 9 in the Sup-
              the time dependency the RNN can learn.
                                                                                                plementary Material. In this case, since the target error
                                                                                                gradient δi is produced by backpropagating δ̂i+1 through
              Auxiliary Tasks We also propose an extension to aid                               layer i + 1, δi is not the true error gradient, but an estimate
              learning of synthetic gradient models for RNNs, which is to                       bootstrapped from synthetic gradient models later in the
              introduce another auxiliary task from the RNN, described                          network. Surprisingly, this does not cause errors to com-
              in Fig. 2 (b). This extra prediction problem is designed to                       pound and learning remains stable even with many layers,
              promote coupling over the maximum time span possible,                             as shown in Sect. 3.3.
              requiring the recurrent core to explicitly model short term
              and long term synthetic gradients, helping propagate gradi-                       Additionally, if any supervision or context c is available
              ent information backwards in time. This is also shown to                          at the time of synthetic gradient computation, the syn-
              further increase performance in Sect. 3.1.                                        thetic gradient model can take this as an extra input, δ̂i =
                                                                                                Mi+1 (hi , c).
              2.2. Synthetic Gradient for Feed-Forward Networks                                 This process allows a layer to be updated as soon as a for-
                                                                                                ward pass of that layer has been executed. This paves the
              As another illustration of DNIs, we now consider
                                                                                                way for sub-parts or layers of networks to be trained in an
              feed-forward networks consisting of N layers fi , i ∈
                                                                                                asynchronous manner, something we show in Sect. 3.3.
              {1, . . . , N }, each taking an input hi−1 and producing an
              output hi = fi (hi−1 ), where h0 = x is the input data. The
              forward execution graph of the full network can be denoted                        2.3. Arbitrary Network Graphs
              as as F1N , a section of which is illustrated in Fig. 3 (a).                      Although we have explicitly described the application of
              Define the loss imposed on the output of the network as                           DNIs for communication between layers in feed-forward
              L = LN . Each layer fi has parameters θi that can be                              networks, and between recurrent cores in recurrent net-
              trained jointly to minimise L(hN ) with a gradient-based                          works, there is nothing to restrict the use of DNIs for arbi-
              update rule                                                                       trary network graphs. The same procedure can be applied
                                                                                                to any network or collection of networks, any number of
                                                            ∂hi        ∂L                       times. An example is in Sect. 3.2 where we show commu-
                                 θi ← θi − α δi                 ; δi =                          nication between two RNNs, which tick at different rates,
                                                            ∂θi        ∂hi

## Page 5

Decoupled Neural Interfaces using Synthetic Gradients

where the communication can be learnt by using synthetic         stop character. Repeat Copy must also read a sequence of
gradients.                                                       N characters, but after the stop character, reads the num-
                                                                 ber, R, which indicates the number of times it is required
2.4. Mixing Real & Synthetic Gradients                           to copy the sequence, before outputting a final stop charac-
                                                                 ter. Each sequence of reading and copying is an episode,
In this paper we focus on the use of synthetic gradients to      of length Ttask = N + 3 for Copy and Ttask = N R + 3 for
replace real backpropagated gradients in order to achieve        Repeat Copy.
update unlocking. However, synthetic gradients could also
be used to augment real gradients. Mixing real and syn-          While normally the RNN would be unrolled for the length
thetic gradients results in BP (λ), an algorithm anolgous to     of the episode before BPTT is performed, T = Ttask , we
T D(λ) for reinforcement learning (Sutton & Barto, 1998).        wish to test the length of time the RNN is able to model
This can be seen as a generalized view of synthetic gradi-       with and without DNI bridging the BPTT limit. We there-
ents, with the algorithms given in this section for update un-   fore train the RNN with truncated BPTT: T ∈ {2, 3, 4, 5}
locked RNNs and feed-forward networks being specific in-         with and without DNI, where the RNN is applied contin-
stantiations of BP (λ). This generalised view is discussed       uously and across episode boundaries. For each problem,
further in Sect. A in the Supplementary Material.                once the RNN has solved a task with a particular episode
                                                                 length (averaging below 0.15 bits error), the task is made
                                                                 harder by extending N for Copy and Repeat Copy, and also
3. Experiments                                                   R for Repeat Copy.
In this section we perform empirical expositions of the use      Table 1 gives the results by reporting the largest Ttask that
of DNIs and synthetic gradients, first by applying them to       is successfully solved by the model. The RNNs without
RNNs in Sect. 3.1 showing that synthetic gradients extend        DNI generally perform as expected, with longer BPTT re-
the temporal correlations an RNN can learn. Secondly, in         sulting in being able to model longer time dependencies.
Sect. 3.2 we show how a hierarchical, two-timescale sys-         However, by introducing DNI we can extend the time de-
tem of networks can be jointly trained using synthetic gra-      pendency that is able to be modelled by an RNN. The ad-
dients to propagate error signals between networks. Fi-          ditional computational complexity is negligible but we re-
nally, we demonstrate the ability of DNIs to allow asyn-         quire an additional recurrent core to be stored in memory
chronous updating of layers a feed-forward network in            (this is illustrated in Fig. 10 in the Supplementary Mate-
Sect. 3.3. More experiments can be found in Sect. C in           rial). Because we can model larger time dependencies with
the Supplementary Material.                                      a smaller T , our models become more data-efficient, learn-
                                                                 ing faster and having to see less data samples to solve a
3.1. Recurrent Neural Networks                                   task. Furthermore, when we include the extra task of pre-
Here we show the application of DNIs to recurrent neural         dicting the synthetic gradient that will be produced T steps
networks as discussed in Sect. 2.1. We test our models on        in the future (DNI + Aux), the RNNs with DNI are able
the Copy task, Repeat Copy task, as well as character-level      to model even larger time dependencies. For example with
language modelling.                                              T = 3 (i.e. performing BPTT across only three timesteps)
                                                                 on the Repeat Copy task, the DNI enabled RNN goes from
For all experiments we use an LSTM (Hochreiter &                 being able to model 33 timesteps to 59 timesteps when us-
Schmidhuber, 1997) of the form in (Graves, 2013), whose          ing future synthetic gradient prediction as well. This is in
output is used for the task at hand, and additionally as in-     contrast to without using DNI at all, where the RNN can
put to the synthetic gradient model (which is shared over        only model 5 timesteps.
all timesteps). The LSTM is unrolled for T timesteps after
which backpropagation through time (BPTT) is performed.
                                                                 Language Modelling We also applied our DNI-enabled
We also look at incorporating an auxiliary task which pre-
                                                                 RNNs to the task of character-level language modelling,
dicts the output of the synthetic gradient model T steps in
                                                                 using the Penn Treebank dataset (Marcus et al., 1993). We
the future as explained in Sect. 2.1. The implementation
                                                                 use an LSTM with 1024 units, which at every timestep
details of the RNN models are given in Sect. D.2 in the
                                                                 reads a character and must predict the next character in
Supplementary Material.
                                                                 the sequence. We train with BPTT with and without DNI,
                                                                 as well as when using future synthetic gradient prediction
Copy and Repeat Copy We first look at two synthetic              (DNI + Aux), with T ∈ {2, 3, 4, 5, 8} as well as strong
tasks – Copy and Repeat Copy tasks from (Graves et al.,          baselines with T = 20, 40. We measure error in bits per
2014). Copy involves reading in a sequence of N charac-          character (BPC) as in (Graves, 2013), perform early stop-
ters and after a stop character is encountered, must repeat      ping based on validation set error, and for simplicity do
the sequence of N characters in order and produce a final        not perform any learning rate decay. For full experimen-

## Page 6

Decoupled Neural Interfaces using Synthetic Gradients

                                             BPTT                                  DNI                         DNI + Aux
                    T =     2     3      4     5  8        20    40     2      3    4      5      8     2     3    4    5        8
                  Copy 7     8    10   8     -    -    -   16 14 18 18          -   16 17 19 18          -
           Repeat Copy 7     5    19 23      -    -    -   39 33 39 59          -   39 59 67 59          -
         Penn Treebank 1.39 1.38 1.37 1.37 1.35 1.35 1.34 1.37 1.36 1.35 1.35 1.34 1.37 1.36 1.35 1.35 1.33


Table 1. Results for applying DNI to RNNs. Copy and Repeat Copy task performance is reported as the maximum sequence length that
was successfully modelled (higher is better), and Penn Treebank results are reported in terms of test set bits per character (lower is better)
at the point of lowest validation error. No learning rate decreases were performed during training.




Figure 4. Left: The task progression during training for the Repeat Copy task. All models were trained for 2.5M iterations, but the
varying unroll length T results in different quantities of data consumed. The x-axis shows the number of samples consumed by the
model, and the y-axis the time dependency level solved by the model – step changes in the time dependency indicate that a particular
time dependency is deemed solved. DNI+Aux refers to DNI with the additional future synthetic gradient prediction auxiliary task. Right:
Test error in bits per character (BPC) for Penn Treebank character modelling. We train the RNNs with different BPTT unroll lengths
with DNI (solid lines) and without DNI (dashed lines). Early stopping is performed based on the validation set. Bracketed numbers give
final test set BPC.


tal details please refer to Sect. D.2 in the Supplementary               3.2. Multi-Network System
Material.
                                                                         In this section, we explore the use of DNI for communi-
The results are given in Table 1. Interestingly, with BPTT               cation between arbitrary graphs of networks. As a simple
over only two timesteps (T = 2) an LSTM can get surpris-                 proof-of-concept, we look at a system of two RNNs, Net-
ingly good accuracy at next character prediction. As ex-                 work A and Network B, where Network B is executed at a
pected, increasing T results in increased accuracy of pre-               slower rate than Network A, and must use communication
diction. When adding DNI, we see an increase in speed                    from Network A to complete its task. The experimental
of learning (learning curves can be found in Fig. 4 (Right)              setup is illustrated and described in Fig. 5 (a). Full experi-
and Fig. 16 in the Supplementary Material), and models                   mental details can be found in Sect. D.3 in the Supplemen-
reaching greater accuracy (lower BPC) than their counter-                tary Material.
parts without DNI. As seen with the Copy and Repeat Copy
                                                                         First, we test this system trained end-to-end, with full back-
task, future synthetic gradient prediction further increases
                                                                         propagation through all connections, which requires the
the ability of the LSTM to model long range temporal de-
                                                                         joint Network A-Network B system to be unrolled for T 2
pendencies – an LSTM unrolled 5 timesteps with DNI and
                                                                         timesteps before a single weight update to both Network A
future synthetic gradient prediction gives the same BPC as
                                                                         and Network B, as the communication between Network
a vanilla LSTM unrolled 20 steps, only needs 58% of the
                                                                         A to Network B causes Network A to be update locked to
data and is 2× faster in wall clock time to reach 1.35BPC.
                                                                         Network B. We the train the same system but using syn-
Although we report results only with LSTMs, we have                      thetic gradients to create a learnable bridge between Net-
found DNI to work similarly for vanilla RNNs and Leaky                   work A and Network B, thus decoupling Network A from
RNNs (Ollivier & Charpiat, 2015).                                        Network B. This allows Network A to be updated T times
                                                                         more frequently, by using synthetic gradients in place of

## Page 7

t=4             A                         B
                        count(odd) = 1              count(3s) = 2

                                               Decoupled Neural Interfaces using Synthetic Gradients

                                                  count(3s)=2


                             B                          B
                        M                         M
                                 count(odd)=2               count(odd)=1

                 A           A            A             A



                 t=1         t=2         t=3           t=4
                                         (a)                                                           (b)

      Figure 5. (a) System of two RNNs communicating with DNI. Network A sees a datastream of MNIST digits and every T steps must
      output the number of odd digits seen. Network B runs every T steps, takes a message from Network A as input and must output the
      number of 3s seen over the last T 2 timesteps. Here is a depiction where T = 2. (b) The test error over the course of training Network
      A and Network B with T = 4. Grey shows when the two-network system is treated as a single graph and trained with backpropagation
      end-to-end, with an update every T 2 timesteps. The blue curves are trained where Network A and Network B are decoupled, with
      DNI (blue) and without DNI (red). When not decoupled (grey), Network A can only be updated every T 2 steps as it is update locked
      to Network B, so trains slower than if the networks are decoupled (blue and red). Without using DNI (red), Network A receives no
      feedback from Network B as to how to process the data stream and send a message, so Network B performs poorly. Using synthetic
      gradient feedback allows Network A to learn to communicate with Network B, resulting in similar final performance to the end-to-end
      learnt system (results remain stable after 100k steps).


      true gradients from Network B.                                       on a four layer FCN model on MNIST, where the back-
                                                                           wards pass and update for every layer occurs in random
      Fig. 5 (b) shows the results for T = 4. Looking at the test
                                                                           order and only with some probability pupdate (i.e. a layer is
      error during learning of Network A (Fig. 5 (b) Top), it is
                                                                           only updated after its forward pass pupdate of the time). This
      clear that being decoupled and therefore updated more fre-
                                                                           completely breaks backpropagation, as for example the first
      quently allows Network A to learn much quicker than when
                                                                           layer would only receive error gradients with probability
      being locked to Network B, reaching final performance in
                                                                           p3update and even then, the system would be constrained to be
      under half the number of steps. Network B also trains faster
                                                                           synchronous. However, with DNI bridging the communi-
      with DNI (most likely due to the increased speed in learn-
                                                                           cation gap between each layer, the stochasticity of a layer’s
      ing of Network A), and reaches a similar final accuracy as
                                                                           update does not mean the layer below cannot update, as
      with full backpropagation (Fig. 5 (b) Bottom). When the
                                                                           it uses synthetic gradients rather than backpropagated gra-
      networks are decoupled but DNI is not used (i.e. no gradi-
                                                                           dients. We ran 100 experiments with different values of
      ent is received by Network A from Network B), Network
                                                                           pupdate uniformly sampled between 0 and 1. The results are
      A receives no feedback from Network B, so cannot shape
                                                                           shown in Fig. 7 (Left) for DNI with and without condition-
      its representations and send a suitable message, meaning
                                                                           ing on the labels. With pupdate = 0.2 the network can still
      Network B cannot solve the problem.
                                                                           train to 2% accuracy. Incredibly, when the DNI is condi-
                                                                           tioned on the labels of the data (a reasonable assumption
      3.3. Feed-Forward Networks                                           if training in a distributed fashion), the network trains per-
      In this section we apply DNIs to feed-forward networks in            fectly with only 5% chance of an update, albeit just slower.
      order to allow asynchronous or sporadic training of layers,
      as might be required in a distributed training setup. As ex-
      plained in Sect. 2.2, making layers decoupled by introduc-           Complete Unlock As a drastic extension, we look at
      ing synthetic gradients allows the layers to communicate             making feed-forward networks completely asynchronous,
      with each other without being update locked.                         by removing forward locking as well. In this scenario, ev-
                                                                           ery layer has a synthetic gradient model, but also a syn-
                                                                           thetic input model – given the data, the synthetic input
      Asynchronous Updates To demonstrate the gains by de-                 model produces an approximation of what the input to the
      coupling layers given by DNI, we perform an experiment               layer will be. This is illustrated in Fig. 6. Every layer

## Page 8

Decoupled Neural Interfaces using Synthetic Gradients



                                                I2                    I3                     I4


                                     f1                    f2                    f3                      f4        L

                                                M2                   M3                     M4



           Figure 6. Completely unlocked feed-forward network training allowing forward and update decoupling of layers.

                          Update Decoupled                                            Forwards and Update Decoupled


                                                                                                                                  …
                                                                                                  fi+2         Mi+2
                                                                                                                                  …

                   DNI                           cDNI                             DNI                          McDNI
                                                                                                                i+1




                                                                                                              ˆi
Figure 7. Left: Four layer FCNs trained on MNIST using DNI between every layer, however feach      i    layer is trained stochastically –
after every forward pass, a layer only does a backwards pass with probability pupdate . Population test errors are shown after different
numbers of iterations (turquoise is at the end of training after 500k iterations). The purple diamond shows the result when performing
                                                                                                  ……
regular backpropagation, requiring a synchronous backwards pass and therefore pupdate = 1. When using cDNIs however, with only 5%
probability of a layer being updated the network can train effectively. Right: The same setup as previously described however we also
use a synthetic input model before every layer, which allows the network to also be forwards decoupled. Now every layer is trained
completely asynchronously, where with probability 1 − pupdate a layer does not do a forward pass or backwards pass – effectively the
layer is “busy” and cannot be touched at all.


can now be trained independently, with the synthetic gra-              feed-forward net – thus allowing them to be trained asyn-
dient and input models trained to regress targets produced             chronously, non-sequentially, and sporadically.
by neighbouring layers. The results on MNIST are shown
                                                                       It should be noted that while this paper introduces and
in Fig. 7 (Right), and at least in this simple scenario, the
                                                                       shows empirical justification for the efficacy of DNIs and
completely asynchronous collection of layers train inde-
                                                                       synthetic gradients, the work of (Czarnecki et al., 2017)
pendently, but co-learn to reach 2% accuracy, only slightly
                                                                       delves deeper into the analysis and theoretical understand-
slower. More details are given in the Supplementary Mate-
                                                                       ing of DNIs and synthetic gradients, confirming the conver-
rial.
                                                                       gence properties of these methods and modelling impacts
                                                                       of using synthetic gradients.
4. Discussion & Conclusion
                                                                       To our knowledge this is the first time that neural net mod-
In this work we introduced a method, DNI using syn-                    ules have been decoupled, and the update locking has been
thetic gradients, which allows decoupled communication                 broken. This important result opens up exciting avenues
between components, such that they can be independently                of exploration – including improving the foundations laid
updated. We demonstrated significant gains from the in-                out here, and application to modular, decoupled, and asyn-
creased time horizon that DNI-enabled RNNs are able to                 chronous model architectures.
model, as well as faster convergence. We also demon-
strated the application to a multi-network system: a com-
municating pair of fast- and slow-ticking RNNs can be de-
coupled, greatly accelarating learning. Finally, we showed
that the method can be used facilitate distributed training
by enabling us to completely decouple all the layers of a

## Page 9

Supplementary Material for
                   Decoupled Neural Interfaces using Synthetic Gradients




A. Unified View of Synthetic Gradients                           Specifically we update the synthetic gradient parameters φk
                                                                 so as to minimise the mean-squared error of these one-step
The main idea of this paper is to learn a synthetic gradi-       unrolled training targets, by stochastic gradient descent on
ent, i.e. a separate prediction of the loss gradient for every   ∂(zk −gk )2
                                                                    ∂φk      . This idea is analogous to bootstrapping in the
layer of the network. The synthetic gradient can be used
                                                                 TD(0) algorithm for reinforcement learning (Sutton, 1988).
as a drop-in replacement for the backpropagated gradient.
This provides a choice of two gradients at each layer: the
gradient of the true loss, backpropagated from subsequent        A.2. BP(λ)
layers; or the synthetic gradient, estimated from the activa-    In the previous section we removed backpropagation alto-
tions of that layer.                                             gether. We now consider how to combine synthetic gra-
In this section we present a unified algorithm, BP (λ), that     dients with a controlled amount of backpropagation. The
mixes these two gradient estimates as desired using a pa-        idea of BP(λ) is to mix together many different estimates
rameter λ. This allows the backpropagated gradient to be         of the loss gradient, each of which unrolls the chain rule for
used insofar as it is available and trusted, but provides a      n steps and then applies the synthetic gradient,
meaningful alternative when it is not. This mixture of gra-                                 ∂hk+n      ∂hk+1
dients is then backpropagated to the previous layer.                           gkn = gk+n          ...
                                                                                           ∂hk+n−1       ∂hk
                                                                                      ∂L ∂hk+n             ∂hk+1
A.1. BP(0)                                                                         ≈                   ...
                                                                                     ∂hk+n ∂hk+n−1          ∂hk
We begin by defining our general setup and consider the                              ∂L
simplest instance of synthetic gradients, BP (0). We con-                          =     .
                                                                                     ∂hk
sider a feed-forward network with activations hk for k ∈
{1, . . . , K}, and parameters θk corresponding to layers        We mix these estimators together recursively using a
k ∈ {1, . . . , K}. The goal is to optimize a loss function      weighting parameter λk (see Figure 1),
L that depends on the final activations hK . The key idea                                      ∂hk+1
is to approximate the gradient of the loss, gk ≈ ∂h ∂L
                                                        , us-                 ḡk = λk ḡk+1         + (1 − λk )gk .
                                                      k                                         ∂hk
ing a synthetic gradient, gk . The synthetic gradient is es-
timated from the activations at layer k, using a function        The resulting λ-weighted synthetic gradient ḡk is a geomet-
gk = g(hk , φk ) with parameters φk . The overall loss can       ric mixture of the gradient estimates gk1 , ..., gK
                                                                                                                   2
                                                                                                                     ,
then be minimized by stochastic gradient descent on the                                          K
synthetic gradient,                                                                      ḡk =
                                                                                                 X
                                                                                                       cnk gkn .
                ∂L    ∂L ∂hk       ∂hk                                                           n=k
                    =         ≈ gk     .
                ∂θk   ∂hk ∂θk      ∂θk                                                   Qn−1
                                                                 where cnk = (1 − λn )     j=k λj is the weight of the nth gra-
In order for this approach to work, the synthetic gradient                                             PK−1 n
                                                                 dient estimator gkn , and cK
                                                                                            k = 1−       n=1 ck is the weight
must also be trained to approximate the true loss gradient.
                                                        ∂L       for the final layer. This geometric mixture is analogous to
Of course, it could be trained by regressing gk towards ∂h  ,
                                                          k      the λ-return in T D(λ) (Sutton, 1988).
but our underlying assumption is that the backpropagated
gradients are not available. Instead, we “unroll” our syn-       To update the network parameters θ, we use the λ-weighted
thetic gradient just one step,                                   synthetic gradient estimate in place of the loss gradient,
              ∂L     ∂L ∂hk+1        ∂hk+1                                        ∂L    ∂L ∂hk        ∂hk
       gk ≈       =           ≈ gk+1       ,                                          =         ≈ ḡk
              ∂hk   ∂hk+1 ∂hk         ∂hk                                         ∂θk   ∂hk ∂θk       ∂θk
and treat the unrolled synthetic gradient zk = gk+1 ∂h  k+1
                                                       ∂hk       To update the synthetic gradient parameters φk , we un-
as a constant training target for the synthetic gradient gk .    roll the λ-weighted synthetic gradient by one step, z̄k =

## Page 10

Decoupled Neural Interfaces using Synthetic Gradients

            O
                                             ∂h4                                                  ∂h
       θ4                                    ∂h3                                                λ3 ∂h4
                                                                                                       3
                                                                                                          
                        / g3                    ∂L                   ∂L o                              ∂L (1−λ
                                                                                                           o  3)
         hO 3                                   ∂h3                  ∂h3          g3                   ∂h3       g3
                   φ3

                                             ∂h3                                                  ∂h
       θ3                                    ∂h2                                                λ2 ∂h3
                                                                                                       2
                                                                                                          
                        / g2                    ∂L                   ∂L o                              ∂L (1−λ
                                                                                                           o  2)
         hO 2                                   ∂h2                  ∂h2          g2                   ∂h2       g2
                   φ2

                                             ∂h2                                                  ∂h
       θ2                                    ∂h1                                                λ1 ∂h2
                                                                                                       1
                                                                                                          
                        / g1                    ∂L                   ∂L o                              ∂L (1−λ
                                                                                                           o  1)
         h1                                     ∂h1                  ∂h1          g1                   ∂h1       g1
                   φ1

                                              BP (1)                     BP (0)                                BP (λ)
               Forward computation
                                                                       Backward computation
                                                                                                                        

Figure 8. (Left) Forward computation of synthetic gradients. Arrows represent computations using parameters specified in label. (Right)
Backward computation in BP(λ). Each arrow may post-multiply its input by the specified value in blue label. BP(1) is equivalent to
error backpropagation.


ḡk+1 ∂h  k+1
        ∂hk , and treat this as a constant training target           cumulative loss,
for the synthetic gradient gk . Parameters are adjusted by
stochastic gradient descent to minimise the mean-squared
error between the synthetic gradient and its unrolled target,              ∞          X∂ ∞
                                                                                      ∞                ∞
                                                                                        P
                                                                      ∂L X ∂L ∂hk         j=k lj ∂hk
                                                                                                       X ∂hk
 ∂(z̄k −gk )2
              .                                                          =          =                ≈   ḡk    .
     ∂φk                                                              ∂θ     ∂hk ∂θ      ∂hk     ∂θ          ∂θ
                                                                              k=1                k=1                        k=1
The two extreme cases of BP (λ) result in simpler algo-
rithms. If λk = 0 ∀k we recover the BP (0) algorithm from
the previous section, which performs no backpropagation              To update the synthetic gradient parameters φ, we again
whatsoever. If λk = 1 ∀k then the synthetic gradients are            unroll the λ-weighted synthetic gradient by one step, z̄k =
ignored altogether and we recover error backpropagation.              ∂lk          ∂hk+1
                                                                     ∂hk + ḡk+1 ∂hk , and minimise the MSE with respect to
For the experiments in this paper we have used binary val-                                            P∞        −gk )2
                                                                     this target, over all time-steps, k=1 ∂(z̄k∂φ     .
ues λk ∈ {0, 1}.
                                                                     We note that for the special case BP (0), there is no back-
A.3. Recurrent BP (λ)                                                propagation at all and therefore weights may be updated in
                                                                     a fully online manner. This is possible because the syn-
We now discuss how BP (λ) may be applied to RNNs. We
                                                                     thetic gradient estimates the gradient of cumulative future
apply the same basic idea as before, using a synthetic gra-
                                                                     loss, rather than explicitly backpropagating the loss from
dient as a proxy for the gradient of the loss. However, net-
                                                                     the end of the sequence.
work parameters θ and synthetic gradient parameters φ are
now shared across all steps. There may also be a separate            Backpropagation-through-time requires computation from
loss lk at every step k. The
                         P∞overall loss function is the sum          all time-steps to be retained in memory. As a result, RNNs
of the step losses, L = k=1 lk .                                     are typically optimised in N-step chunks [mN, (m + 1)N ].
                                                                     For each chunk m, the cumulative loss is initialised to
The synthetic gradient gk now estimates P the cumulative
                                       ∂ ∞ j=k+1 lj
                                                                     zero at the final step k = (m + 1)N , and then errors
loss from step k + 1 onwards, gk ≈         ∂hk      . The λ-         are backpropagated-through-time back to the initial step
weighted synthetic gradient recursively combines these fu-           k = mN . However, this prevents the RNN from mod-
ture estimates, and adds the immediate loss to provide an            elling longer term interactions. Instead, we can initialise
overall estimate of cumulative loss from step k onwards,             the backpropagation at final step k = (m + 1)N with a
                                                                     synthetic gradient gk that estimates long-term future loss,
                   ∂lk            ∂hk+1                              and then backpropagate the synthetic gradient through the
        ḡk =          + λk ḡk+1       + (1 − λk )gk .
                   ∂hk             ∂hk                               chunk. This algorithm is a special case of BP (λ) where
                                                                     λk = 0 if k mod N = 0 and λk = 1 otherwise. The
Network parameters are adjusted by gradient descent on the           experiments in Sect. 3.1 illustrate this case.

## Page 11

Decoupled Neural Interfaces using Synthetic Gradients

A.4. Scalar and Vector Critics                                                                                                      MNIST (% Error)                   CIFAR-10 (% Error)


                                                                                                                                    No Bprop   Bprop          cDNI    No Bprop      Bprop              cDNI
One way to estimate the synthetic gradient is to first es-
                                                                                                                          Layers                       DNI                                     DNI
timate the loss using a critic, v(hk , φ) ≈ E [L|hk ], and
then use the gradient of the critic as the synthetic gradient,
gk = ∂v(h∂hk
            k ,φ)   ∂L
                  ≈ ∂h k
                         . This provides a choice between a                                                                     3 9.3 2.0 1.9                2.2     54.9         43.5       42.5    48.5
                                                                                                                                4 12.6 1.8 2.2               1.9     57.2         43.0       45.0    45.1
scalar approximation of the loss, or a vector approximation                                                               FCN   5 16.2 1.8 3.4               1.7     59.6         41.7       46.9    43.5
of the loss gradient, similar to the scalar and vector critics                                                                  6 21.4 1.8 4.3               1.6     61.9         42.0       49.7    46.8
suggested by Fairbank (Fairbank, 2014).
                                                                                                                          CNN
                                                                                                                                3   0.9 0.8 0.9 1.0 28.7 17.9 19.5 19.0
These approaches have previously been used in control                                                                           4   2.8 0.6 0.7 0.8 38.1 15.7 19.5 16.4
(Werbos, 1992; Fairbank, 2014) and model-based rein-
forcement learning (Heess et al., 2015). In these cases the                                                                                                                        DNI
                                                                                                                                                                                  cDNI
dependence of total cost or reward on the policy parame-                                                  DNI
                                                                                                         cDNI
                                                                                                        Bprop                                                                    Bprop
                                                                                                                3 4 5 6
ters is computed by backpropagating through the trajectory.                                                      Layers                                                                     3 4 5 6
                                                                                                                                                                                             Layers
This may be viewed as a special case of the BP (λ) algo-
rithm; intermediate values of λ < 1 were most successful
in noisy environments (Heess et al., 2015).
It is also possible to use other styles of critics or error ap-
proximation techniques such as Feedback Alignment (Lil-
licrap et al., 2016), Direct Feedback Alignment (Nøkland,
2016), and Kickback (Balduzzi et al., 2014b)) – interest-
ingly (Czarnecki et al., 2017) shows that they can all be
framed in the synthetic gradients framework presented in
this paper.

                                                                                                                  Table 2. Using DNI between every layer for FCNs and CNNs on
B. Synthetic Gradients are Sufficient                                                                             MNIST and CIFAR-10. Left: Summary of results, where values
                                                                                                                  are final test error (%) after 500k iterations. Right: Test error dur-
In this section, we show that a function f (ht , θt+1:T ),
                                                                                                                  ing training of MNIST FCN models for regular backpropagation,
which depends only on the hidden activations ht and down-                                                         DNI, and cDNI (DNI where the synthetic gradient model is also
stream parameters θt+1:T , is sufficient to represent the gra-                                                    conditioned on the labels of the data).
dient of a feedforward or recurrent network, without any
other dependence on past or future inputs x1:T or targets
y1:T .                                                                                                            to an actor-critic architecture, where the neural network is
In (stochastic) gradient descent, parameters are updated ac-                                                      the actor and the synthetic gradient is the critic.
cording to (samples of) the expected loss gradient,
                                                                                                                  In practice, we allow the parameters to change over the
                  ∂L                            ∂L ∂ht                                                            course of training, and therefore the synthetic gradient must
                                                         
Ex1:T ,y1:T                 = Ex1:T ,y1:T
                  ∂θt                           ∂ht ∂θt
                                                                                                                  learn online to track the gradient g(ht , θt+1:T )
                                                                                         ∂L ∂ht
                                                                                                 
                            = Ex1:T ,y1:T       Ex
                                                     t+1:T ,yt:T |x1:t ,y1:t−1           ∂ht ∂θt
                                                                           ∂L       ∂ht
                                                                                                                  C. Additional Experiments
                                                                                       
                            = Ex1:T ,y1:T       Ex
                                                     t+1:T ,yt:T |ht     ∂ht        ∂θt
                                                                  ∂ht
                                                                       
                            = Ex1:T ,y1:T       g(ht , θt+1:T )                                                   Every layer DNI We first look at training an FCN for
                                                                  ∂θt
                                                                                                                  MNIST digit classification (LeCun et al., 1998b). For an
                                          h     i                                                                 FCN, “layer” refers to a linear transformation followed by
                                            ∂L
 where g(ht , θt+1:T ) = Ext+1:T ,yt:T |ht ∂h     is the ex-                                                      batch-normalisation (Ioffe & Szegedy, 2015) and a recti-
                                              t
                                                                                                                  fied linear non-linearity (ReLU) (Glorot et al., 2011). All
pected loss gradient given hidden activations ht . Pa-
                                                                                                                  hidden layers have the same number of units, 256. We use
rameters may be updated using samples of this gradient,
                                                                                                                  DNI as in the scenario illustrated in Fig. 3 (d), where DNIs
g(ht , θt+1:T ) ∂h
                ∂θt .
                   t
                                                                                                                  are used between every layer in the network. E.g. for a four
The synthetic gradient g(ht , vt ) ≈ g(ht , θt+1:T ) approxi-                                                     layer network (three hidden, one final classification) there
mates this expected loss gradient at the current parameters                                                       will be three DNIs. In this scenario, every layer can be
θt+1:T . If these parameters are frozen, then a sufficiently                                                      updated as soon as its activations have been computed and
powerful synthetic gradient approximator can learn to per-                                                        passed through the synthetic gradient model of the layer
fectly represent the expected loss gradient. This is similar                                                      above, without waiting for any other layer to compute or

## Page 12

Decoupled Neural Interfaces using Synthetic Gradients

                                                                          …   …
                                               Mi+2                         fi+2             Mi+2         fi+2         Mi+2

                                                      ˆi+1                            ˆ
                                             hi+1                         hi+1     i+1 i+1

                                                                                             hi+1
                   Mi+1                        fi+1              Mi+1       fi+1         Mi+1             fi+1         Mi+1
                                                         ˆ
                                                       i i
                  hi        ˆi                hi
                                                                hi
                       fi                       fi                           fi                            fi

                 …     …
                                 Update fi                   Update fi+1 & Mi+1        Update fi+2 & Mi+2

Figure 9. The execution during training of a feed-forward network. Coloured modules are those that have been updated for this batch of
inputs. First, layer i executes it’s forward phase, producing hi , which can be used by Mi+1 to produce the synthetic gradient δ̂i . The
synthetic gradient is pushed backwards into layer i so the parameters θi can be updated immediately. The same applies to layer i + 1
where hi+1 = fi+1 (hi ), and then δ̂i+1 = Mi+2 (hi+1 ) so layer i + 1 can be updated. Next, δ̂i+1 is backpropagated through layer i + 1
                                            0
to generate a target error gradient δi = fi+1  (hi )δ̂i+1 which is used as a target to regress δ̂i to, thus updating Mi+1 . This process is
repeated for every subsequent layer.


loss to be generated. We perform experiments where we                     tivations which do not correspond to the same input exam-
vary the depth of the model (between 3 and 6 layers), on                  ple used to compute the activation. In the case of a fixed
MNIST digit classification and CIFAR-10 object recogni-                   training dataset, one could use the stale gradient from the
tion (Krizhevsky & Hinton, 2009). Full implementation                     same input, but it would be stale by an entire epoch and
details can be found in Sect. D.1.                                        contains no new information so would fail to improve the
                                                                          model. Thus, we believe that DNI, which uses a parametric
Looking at the results in Table 2 we can see that DNI does
                                                                          approximation to the gradient with respect to activations, is
indeed work, successfully update-decoupling all layers at
                                                                          the most desirable approach.
a small cost in accuracy, demonstrating that it is possi-
ble to produce effective gradients without either label or                This framework can be easily applied to CNNs (LeCun
true gradient information. Further, once we condition the                 et al., 1998a). The spatial resolution of activations from
synthetic gradients on the labels, we can successfully train              layers in a CNN results in high dimensional activations,
deep models with very little degradation in accuracy. For                 so we use synthetic gradient models which themselves
example, on CIFAR-10 we can train a 5 layer model, with                   are CNNs without pooling and with resolution-preserving
backpropagation achieving 42% error, with DNI achieving                   zero-padding. For the full details of the CNN models please
47% error, and when conditioning the synthetic gradient on                refer to Sect. D.1. The results of CNN models for MNIST
the label (cDNI) get 44%. In fact, on MNIST we success-                   and CIFAR-10 are also found in Table 2, where DNI and
fully trained up to 21 layer FCNs with cDNI to 2% error                   cDNI CNNs perform exceptionally well compared to true
(the same as with using backpropagation). Interestingly,                  backpropagated gradient trained models – a three layer
the best results obtained with cDNI were with linear syn-                 CNN on CIFAR-10 results in 17.9% error with backpropa-
thetic gradient models.                                                   gation, 19.5% (DNI), and 19.0% (cDNI).
As another baseline, we tried using historical, stale gradi-
ents with respect to activations, rather than synthetic gra-              Single DNI We look at training an FCN for MNIST digit
dients. We took an exponential average historical gradient,               classification using a network with 6 layers (5 hidden lay-
searching over the entire spectrum of decay rates and the                 ers, one classification layer), but splitting the network into
best results attained on MNIST classification were 9.1%,                  two unlocked sub-networks by inserting a single DNI at a
11.8%, 15.4%, 19.0% for 3 to 6 layer FCNs respectively –                  variable position, as illustrated in Fig. 3 (c).
marginally better than using zero gradients (no backpropa-                Fig. 11 (a) shows the results of varying the depth at which
gation) and far worse than the associated cDNI results of                 the DNI is inserted. When training this 6 layer FCN with
2.2%, 1.9%, 1.7%, 1.6%. Note that the experiment de-                      vanilla backpropagation we attain 1.6% test error. Incorpo-
scribed above used stale gradients with respect to the ac-                rating a single DNI between two layers results in between

## Page 13

Decoupled Neural Interfaces using Synthetic Gradients

                            ˆt      Lt           Lt+1         Lt+2 ˆt+3 Lt+3




                                   …         …  …        …   …          …
                                                                     Update f

                                                          t+3    ˆt+3       Lt+3       Lt+4         Lt+5 ˆt+6 Lt+6




                                                                          …        …   …        …   …        …
Figure 10. The execution during training of an RNN, with a core function f , shown for T = 3. Changes in colour indicate a weight
update has occurred. The final core of the last unroll is kept in memory. Fresh cores are unrolled for T steps, and the synthetic gradient
from step T (here δ̂t+3 for example) is used to approximate the error gradient from the future. The error gradient is backpropagated
through the earliest T cores in memory, which gives a target error gradient for the last time a synthetic gradient was used. This is used to
generate a loss for the synthetic gradient output of the RNN, and all the T cores’ gradients with respect to parameters can be accumulated
and updated. The first T cores in memory are deleted, and this process is repeated. This training requires an extra core to be stored in
memory (T + 1 rather than T as in normal BPTT). Note that the target gradient of the hidden state that is regressed to by the synthetic
gradient model is slightly stale, a similar consequence of online training as seen in RTRL (Williams & Zipser, 1989).


1.8% and 3.4% error depending on whether the DNI is af-                 C.1. Underfitting of Synthetic Gradient Models
ter the first layer or the penultimate layer respectively. If
                                                                        If one takes a closer look at learning curves for DNI model
we decouple the layers without DNI, by just not backprop-
                                                                        (see Fig. 15 for training error plot on CIFAR-10 with CNN
agating any gradient between them, this results in bad per-
                                                                        model) it is easy to notice that the large test error (and its
formance – between 2.9% and 23.7% error for after layer 1
                                                                        degradation with depth) is actually an effect of underfitting
and layer 5 respectively.
                                                                        and not lack of ability to generalise or lack of convergence
One can also see from Fig. 11 (a) that as the DNI mod-                  of learning process. One of the possible explanations is the
ule is positioned closer to the classification layer (going up          fact that due to lack of label signal in the DNI module, the
in layer hierarchy), the effectiveness of it degrades. This             network is over-regularised as in each iteration DNI tries to
is expected since now a larger portion of the whole sys-                model an expected gradient over the label distribution. This
tem never observes true gradient. However, as we show in                is obviously a harder problem than modelling actual gradi-
Sect. 3.3, using extra label information in the DNI module              ent, and due to underfitting to this subproblem, the whole
almost completely alleviates this problem.                              network also underfits to the problem at hand. Once label
                                                                        information is introduced in the cDNI model, the network
We also plot the synthetic gradient regression error (L2 dis-
                                                                        fits the training data much better, however using synthetic
tance), cosine distance, and the sign error (the number of
                                                                        gradients still acts like a regulariser, which also translates
times the sign of a gradient dimension is predicted incor-
                                                                        to a reduced test error. This might also suggest, that the
rectly) compared to the true error gradient in Fig. 12. Look-
                                                                        proposed method of conditioning on labels can be further
ing at the L2 error, one can see that the error jumps initially
                                                                        modified to reduce the underfitting effect.
as the layers start to train, and then the synthetic gradient
model starts to fit the target gradients. The cosine similarity
is on average very slightly positive, indicating that the di-           D. Implementation Details
rection of synthetic gradient is somewhat aligned with that
                                                                        D.1. Feed-Forward Implementation Details
of the target gradient, allowing the model to train. How-
ever, it is clear that the synthetic gradient is not tracking           In this section we give the implementation details of the
the true gradient very accurately, but this does not seem to            experimental setup used in the experiments from Sect. 3.3.
impact the ability to train the classifiers.

## Page 14

Decoupled Neural Interfaces using Synthetic Gradients




                                                                 (a)




                                                                 (b)

Figure 11. Test error during training of a 6 layer fully-connected network on MNIST digit classification. Bprop (grey) indicates tra-
ditional, synchronous training with backpropagation, while DNI (blue) shows the use of a (a) single DNI used after a particular layer
indicated above, and (b) every layer using DNI up to a particular depth. Without backpropagating any gradients through the connection
approximated by DNI results in poor performance (red).




Figure 12. Error between the synthetic gradient and the true backpropagated gradient for MNIST FCN where DNI is inserted at a single
position. Sign error refers to the average number of dimensions of the synthetic gradient vector that do not have the same sign as the
true gradient.


Conditional DNI (cDNI) In order to provide DNI mod-                    in the synthetic gradient model (from 0 to 2, where 0 means
ule with the label information in FCN, we simply concate-              we use a linear model such that δ̂ = M (h) = φw h + φb )
nate the one-hot representation of a sample’s label to the             and select the best number of layers for each experiment
input of the synthetic gradient model. Consequently for                type (given below) based on the final test performance. We
both MNIST and CIFAR-10 experiments, each cDNI mod-                    used cross entropy loss for classification and L2 loss for
ule takes ten additional, binary inputs. For convolutional             synthetic gradient regression which was weighted by a fac-
networks we add label information in the form of one-hot               tor of 1 with respect to the classification loss. All input data
encoded channel masks, thus we simply concatenate ten                  was scaled to [0, 1] interval. The final regression layer of all
additional channels to the activations, nine out of which              synthetic gradient models are initialised with zero weights
are filled with zeros, and one (corresponding to sample’s              and biases, so initially, zero synthetic gradient is produced.
label) is filled with ones.


Common Details All experiments are run for 500k it-
erations and optimised with Adam (Kingma & Ba, 2014)                   MNIST FCN Every hidden layer consists of fully-
with batch size of 256. The learning rate was initialised              connected layers with 256 units, followed by batch-
at 3 × 10−5 and decreased by a factor of 10 at 300k and                normalisation and ReLU non-linearity. The synthetic gra-
400k steps. Note the number of iterations, learning rate,              dient models consists of two (DNI) or zero (cDNI) hid-
and learning rate schedule was not optimised. We perform               den layers and with 1024 units (linear, batch-normalisation,
a hyperparameter search over the number of hidden layers               ReLU) followed by a final linear layer with 256 units.

## Page 15

Decoupled Neural Interfaces using Synthetic Gradients

                        t=1     A                                                      MNIST FCN
                                                 M

                        t=2     A                      B
                                      count(odd) = 2


                        t=3     A
                                                 M

                        t=4     A                      B
                                      count(odd) = 1           count(3s) = 2



                                                              count(3s)=2             CIFAR-10 FCN
                                           B                       B
                                      M                       M
                                               count(odd)=2            count(odd)=1


                                 A         A           A           A



                                t=1        t=2         t=3        t=4

                          MNIST CNN                                                                             CIFAR-10 CNN




Figure 13. Corresponding test error curves during training for the results in Table 2. (a) MNIST digit classification with FCNs, (b)
CIFAR-10 image classification with FCNs. DNI can be easily used with CNNs as shown in (c) for CNNs on MNIST and (d) for CNNs
on CIFAR-10.




                                                 Figure 14. Linear DNI models for FCNs on MNIST.


MNIST CNN The hidden layers are all convolutional                                           the remaining ones. The synthetic gradient model has two
layers with 64 5 × 5 filters with resolution preserving                                     hidden layers with 128 5 × 5 filters with resolution preserv-
padding, followed by batch-normalisation, ReLU and 3 × 3                                    ing padding, batch-normalisation and ReLU, followed by
spatial max-pooling in the first layer and average-pooling                                  a final 128 5 × 5 filter convolutional layer with resolution
in the remaining ones. The synthetic gradient model has                                     preserving padding.
two hidden layers with 64 5 × 5 filters with resolution pre-
serving padding, batch-normalisation and ReLU, followed
by a final 64 5 × 5 filter convolutional layer with resolution                              Complete Unlock. In the completely unlocked model,
preserving padding.                                                                         we use the identical architecture used for the synthetic gra-
                                                                                            dient model, but for simplicity both synthetic gradient and
CIFAR-10 FCN Every hidden layer consists of fully-                                          synthetic input models use a single hidden layer (for both
connected layers with 1000 units, followed by batch-                                        DNI and cDNI), and train it to produce synthetic inputs ĥi
normalisation and ReLU non-linearity. The synthetic gra-                                    such that ĥi ≃ hi . The overall training setup is depicted in
dient models consisted of one hidden layer with 4000 units                                  Fig. 6. During testing all layers are connected to each other
(linear, batch-normalisation, ReLU) followed by a final lin-                                for a forward pass, i.e. the synthetic inputs are not used.
ear layer with 1000 units.
                                                                                            D.2. RNN Implementation Details
CIFAR-10 CNN The hidden layers are all convolutional                                        Common Details All RNN experiments are performed
layers with 128 5 × 5 filters with resolution preserving                                    with an LSTM recurrent core, where the output is used
padding, followed by batch-normalisation, ReLU and 3 × 3                                    for a final linear layer to model the task. In the case of
spatial max-pooling in the first layer and avg-pooling in                                   DNI and DNI+Aux, the output of the LSTM is also used

## Page 16

Decoupled Neural Interfaces using Synthetic Gradients




                                                                 (a)

                                        Figure 15. (a) Training error for CIFAR-10 CNNs.


as input to a single hidden layer synthetic gradient model             D.3. Multi-Network Implementation Details
with the same number of units as the LSTM, with a final
                                                                       The two RNNs in this experiment, Network A and Net-
linear projection to two times the number of units of the
                                                                       work B, are both LSTMs with 256 units which use batch-
LSTM (to produce the synthetic gradient of the output and
                                                                       normalisation as described in (Cooijmans et al., 2016).
the cell state). The synthetic gradient is scaled by a fac-
                                                                       Network A takes a 28 × 28 MNIST digit as input and has a
tor of 0.1 when consumed by the model (we found that
                                                                       two layer FCN (each layer having 256 units and consisting
this reliably leads to stable training). We perform a hyper-
                                                                       of linear, batch-normalisation, and ReLU), the output of
parameter search of whether or not to backpropagate syn-
                                                                       which is passed as input to its LSTM. The output of Net-
thetic gradient model error into the LSTM core (the model
                                                                       work A’s LSTM is used by a linear classification layer to
was not particularly sensitive to this, but occasionally back-
                                                                       classify the number of odd numbers, as well as input to an-
propagating synthetic gradient model error resulted in more
                                                                       other linear layer with batch-normalisation which produces
unstable training). The cost on the synthetic gradient re-
                                                                       the message to send to Network B. Network B takes the
gression loss and future synthetic gradient regression loss
                                                                       message from Network A as input to its LSTM, and uses
is simply weighted by a factor of 1.
                                                                       the output of its LSTM for a linear classifier to classify
                                                                       the number of 3’s seen in Network A’s datastream. The
                                                                       synthetic gradient model has a single hidden layer of size
Copy and Repeat Copy Task In these tasks we use 256                    256 followed by a linear layer which produces the 256-
LSTM units and the model was optimised with Adam with                  dimensional synthetic gradient as feedback to Network A’s
a learning rate of 7 × 10−5 and a batch size of 256. The               message.
tasks were progressed to a longer episode length after a
model gets below 0.15 bits error. The Copy task was pro-               All networks are trained with Adam with a learning rate of
gressed by incrementing N , the length of the sequence to              1 × 10−5 . We performed a hyperparameter search over the
copy, by one. The Repeat Copy task was progressed by                   factor by which the synthetic gradient should by multiplied
alternating incrementing N by one and R, the number of                 by before being backpropagated through Network A, which
times to repeat, by one.                                               we selected as 10 by choosing the system with the lowest
                                                                       training error.


Penn Treebank The architecture used for Penn Treebank                  References
experiments consists of an LSTM with 1024 units trained                Balduzzi, D., Vanchinathan, H., and Buhmann, J. Kick-
on a character-level language modelling task. Learning                   back cuts backprop’s red-tape: Biologically plausible
is performed with the use of Adam with learning rate of                  credit assignment in neural networks. arXiv preprint
7 × 10− 5 (which we select to maximise the score of the                  arXiv:1411.6191, 2014a.
baseline model through testing also 1×10−4 and 1×10−6 )
without any learning rate decay or additional regularisa-              Balduzzi, D, Vanchinathan, H, and Buhmann, J. Kick-
tion. Each 5k iterations we record validation error (in terms            back cuts backprop’s red-tape: Biologically plausible
of average bytes per character) and store the network which              credit assignment in neural networks. arXiv preprint
achieved the smallest one. Once validation error starts to               arXiv:1411.6191, 2014b.
increase we stop training and report test error using previ-
ously saved network. In other words, test error is reported            Baxter, J. and Bartlett, P. L. Direct gradient-based rein-
for the model yielding minimum validation error measured                 forcement learning. In Circuits and Systems, 2000. Pro-
with 5k iterations resolution. A single iteration consists of            ceedings. ISCAS 2000 Geneva. The 2000 IEEE Inter-
performing full BPTT over T steps with a batch of 256                    national Symposium on, volume 3, pp. 271–274. IEEE,
samples.                                                                 2000.

## Page 17

Decoupled Neural Interfaces using Synthetic Gradients

Bengio, Y. How auto-encoders could provide credit as-          Lee, D., Zhang, S., Fischer, A., and Bengio, Y. Difference
  signment in deep networks via target propagation. arXiv        target propagation. In Machine Learning and Knowledge
  preprint arXiv:1407.7906, 2014.                                Discovery in Databases, pp. 498–515. Springer, 2015.

Carreira-Perpinán, M A and Wang, W. Distributed opti-         Lillicrap, T P, Cownden, D, Tweed, D B, and Akerman, C J.
  mization of deeply nested systems. In AISTATS, pp. 10–         Random synaptic feedback weights support error back-
  19, 2014.                                                      propagation for deep learning. Nature Communications,
                                                                 7, 2016.
Cooijmans, T., Ballas, N., Laurent, C., and Courville,
  A. Recurrent batch normalization. arXiv preprint             Marcus, M. P., Marcinkiewicz, M. A., and Santorini, B.
  arXiv:1603.09025, 2016.                                       Building a large annotated corpus of english: The penn
                                                                treebank. Computational linguistics, 19(2):313–330,
Czarnecki, W M, Swirszcz, G, Jaderberg, M, Osindero, S,         1993.
  Vinyals, O, and Kavukcuoglu, K. Understanding syn-
  thetic gradients and decoupled neural interfaces. arXiv      Nøkland, A. Direct feedback alignment provides learning
  preprint, 2017.                                                in deep neural networks. In Lee, D. D., Sugiyama, M.,
                                                                 Luxburg, U. V., Guyon, I., and Garnett, R. (eds.), Ad-
Fairbank, M. Value-gradient learning. PhD thesis, City           vances in Neural Information Processing Systems 29, pp.
  University London, UK, 2014.                                   1037–1045. Curran Associates, Inc., 2016.

Glorot, X., Bordes, A., and Bengio, Y. Deep sparse rec-        Ollivier, Y. and Charpiat, G. Training recurrent net-
  tifier neural networks. In International Conference on         works online without backtracking. arXiv preprint
  Artificial Intelligence and Statistics, pp. 315–323, 2011.     arXiv:1507.07680, 2015.

Graves, A. Generating sequences with recurrent neural net-     Rumelhart, D. E., Hinton, G. E., and Williams, R. J. Learn-
  works. arXiv preprint arXiv:1308.0850, 2013.                   ing representations by back-propagating errors. Nature,
                                                                 323(6088):533–536, 1986.
Graves, A., Wayne, G., and Danihelka, I. Neural turing
  machines. arXiv preprint arXiv:1410.5401, 2014.              Schmidhuber, Jürgen. Networks adjusting networks. In
                                                                 Proceedings ofDistributed Adaptive Neural Information
Heess, N, Wayne, G, Silver, D, Lillicrap, T P, Erez, T,          Processing’, St. Augustin. Citeseer, 1990.
  and Tassa, Y. Learning continuous control policies by
                                                               Sutton, R S. Learning to predict by the methods of temporal
  stochastic value gradients. In Advances in Neural Infor-
                                                                 differences. Machine Learning, 3:9–44, 1988.
  mation Processing Systems 28: Annual Conference on
  Neural Information Processing Systems 2015, December         Sutton, R S and Barto, A G. Reinforcement learning: An
  7-12, 2015, Montreal, Quebec, Canada, pp. 2944–2952,           introduction, 1998.
  2015.
                                                               Tallec, C. and Ollivier, Y. Unbiased online recurrent opti-
Hochreiter, S. and Schmidhuber, J. Long short-term mem-          mization. arXiv preprint arXiv:1702.05043, 2017.
  ory. Neural computation, 9(8):1735–1780, 1997.
                                                               Taylor, G, Burmeister, R, Xu, Z, Singh, B, Patel, A, and
Ioffe, S. and Szegedy, C. Batch normalization: Accelerat-        Goldstein, T. Training neural networks without gradi-
   ing deep network training by reducing internal covariate      ents: A scalable admm approach. ICML, 2016.
   shift. ICML, 2015.
                                                               Thomas, P. S. Policy gradient coagent networks. In Ad-
Kingma, D. and Ba, J. Adam: A method for stochastic              vances in Neural Information Processing Systems, pp.
  optimization. arXiv preprint arXiv:1412.6980, 2014.            1944–1952, 2011.

Krizhevsky, A. and Hinton, G. Learning multiple layers of      Werbos, P J. Approximating dynamic programming
  features from tiny images, 2009.                              for real-time control and neural modeling. In White,
                                                                David A. and Sofge, Donald A. (eds.), Handbook of In-
LeCun, Y., Bottou, L., Bengio, Y., and Haffner, P. Gradient-    telligent Control, chapter 13, pp. 493–525. Van Nostrand
  based learning applied to document recognition. Pro-          Reinhold, New York, 1992.
  ceedings of the IEEE, 86(11):2278–2324, 1998a.
                                                               Williams, R. J. Simple statistical gradient-following al-
LeCun, Y., Cortes, C., and Burges, C. The mnist database        gorithms for connectionist reinforcement learning. Ma-
  of handwritten digits, 1998b.                                 chine learning, 8(3-4):229–256, 1992.

## Page 18

Decoupled Neural Interfaces using Synthetic Gradients

Williams, R. J. and Zipser, D. A learning algorithm for con-
 tinually running fully recurrent neural networks. Neural
 computation, 1(2):270–280, 1989.

## Page 19

Decoupled Neural Interfaces using Synthetic Gradients




Figure 16. Test error in bits per character (BPC) for Penn Treebank character modelling. We train the RNNs with different BPTT unroll
lengths with DNI (solid lines) and without DNI (dashed lines). Early stopping is performed based on the validation set. Top shows
results with DNI, and bottom shows results with DNI and future synthetic gradient prediction (DNI+Aux). Bracketed numbers give final
test set BPC.

## Page 20

Decoupled Neural Interfaces using Synthetic Gradients




                                                                   Copy




                                                                                                                                           TH


                                                            Repeat Copy




Figure 17. The task progression for Copy (top row) and Repeat Copy (bottom row) without future synthetic gradient prediction (left) and
with future synthetic gradient prediction (right). For all experiments the tasks’ time dependency is advanced after the RNN reaches 0.15
bits error. We run all models for 2.5M optimisation steps. The x-axis shows the number of samples consumed by the model, and the
y-axis the time dependency level solved by the model – step changes in the time dependency indicate that a particular time dependency
is deemed solved. DNI+Aux refers to DNI with the additional future synthetic gradient prediction auxiliary task.
