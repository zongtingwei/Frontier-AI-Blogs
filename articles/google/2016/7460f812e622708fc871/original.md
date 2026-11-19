# Memory-Efficient Backpropagation Through Time

Source: https://arxiv.org/pdf/1606.03401

## Page 1

Memory-Efficient Backpropagation Through Time


                                                Audrūnas Gruslys                 Remi Munos                    Ivo Danihelka
                                                Google DeepMind                 Google DeepMind                Google DeepMind
                                             audrunas@google.com              munos@google.com             danihelka@google.com

                                                           Marc Lanctot                                 Alex Graves




arXiv:1606.03401v1 [cs.NE] 10 Jun 2016
                                                          Google DeepMind                             Google DeepMind
                                                       lanctot@google.com                          gravesa@google.com



                                                                                     Abstract

                                                  We propose a novel approach to reduce memory consumption of the backpropa-
                                                  gation through time (BPTT) algorithm when training recurrent neural networks
                                                  (RNNs). Our approach uses dynamic programming to balance a trade-off between
                                                  caching of intermediate results and recomputation. The algorithm is capable of
                                                  tightly fitting within almost any user-set memory budget while finding an optimal
                                                  execution policy minimizing the computational cost. Computational devices have
                                                  limited memory capacity and maximizing a computational performance given a
                                                  fixed memory budget is a practical use-case. We provide asymptotic computational
                                                  upper bounds for various regimes. The algorithm is particularly effective for long
                                                  sequences. For sequences of length 1000, our algorithm saves 95% of memory
                                                  usage while using only one third more time per iteration than the standard BPTT.



                                         1   Introduction

                                         Recurrent neural networks (RNNs) are artificial neural networks where connections between units
                                         can form cycles. They are often used for sequence mapping problems, as they can propagate hidden
                                         state information from early parts of the sequence back to later points. LSTM (Hochreiter and
                                         Schmidhuber [1997]) in particular is an RNN architecture that has excelled in sequence generation
                                         (Eck and Schmidhuber [2002], Sutskever et al. [2011], Graves [2012]), speech recognition (Graves
                                         et al. [2013]) and reinforcement learning (Sorokin et al. [2015], Mnih et al. [2016]) settings. Other
                                         successful RNN architectures include Neural Turing Machines (NTM) (Graves et al. [2014]), DRAW
                                         network (Gregor et al. [2015]), Neural Transducers (Grefenstette et al. [2015]).
                                         Backpropagation Through Time algorithm (BPTT) (Rumelhart et al. [1985], Werbos [1990]) is
                                         typically used to obtain gradients during training. One important problem is the large memory
                                         consumption required by the BPTT. This is especially troublesome when using Graphics Processing
                                         Units (GPUs) due to the limitations of GPU memory.
                                         Memory budget is typically known in advance. Our algorithm balances the tradeoff between memo-
                                         rization and recomputation by finding an optimal memory usage policy which minimizes the total
                                         computational cost for any fixed memory budget. The algorithm exploits the fact that the same
                                         memory slots may be reused multiple times. The idea to use dynamic programming to find a provably
                                         optimal policy is the main contribution of this paper.
                                         Our approach is largely architecture agnostic and works with most recurrent neural networks. Being
                                         able to fit within limited memory devices such as GPUs will typically compensate for any increase in
                                         computational cost.

## Page 2

2     Background and related work
In this section, we describe the key terms and relevant previous work for memory-saving in RNNs.
Definition 1. An RNN core is a feed-forward neural network which is cloned (unfolded in time)
repeatedly, where each clone represents a particular time point in the recurrence.

For example, if an RNN has a single hidden layer whose outputs feed back into the same hidden
layer, then for a sequence length of t the unfolded network is feed-forward and contains t RNN cores.
Definition 2. The hidden state of the recurrent network is the part of the output of the RNN core
which is passed into the next RNN core as an input.

In addition to the initial hidden state, there exists a single hidden state per time step once the network
is unfolded.
Definition 3. The internal state of the RNN core for a given time-point is all the necessary informa-
tion required to backpropagate gradients over that time step once an input vector, a gradient with
respect to the output vector, and a gradient with respect to the output hidden state is supplied. We
define it to also include an output hidden state.

An internal state can be (re)evaluated by executing a single forward operation taking the previous
hidden state and the respective entry of an input sequence as an input. For most network architectures,
the internal state of the RNN core will include a hidden input state, as this is normally required to
evaluate gradients. This particular choice of the definition will be useful later in the paper.
Definition 4. A memory slot is a unit of memory which is capable of storing a single hidden state
or a single internal state (depending on the context).

2.1   Backpropagation through Time

Backpropagation through Time (BPTT) (Rumelhart et al. [1985], Werbos [1990]) is one of the
commonly used techniques to train recurrent networks. BPTT “unfolds” the neural network in time
by creating several copies of the recurrent units which can then be treated like a (deep) feed-forward
network with tied weights. Once this is done, a standard forward-propagation technique can be used
to evaluate network fitness over the whole sequence of inputs, while a standard backpropagation
algorithm can be used to evaluate partial derivatives of the loss criteria with respect to all network
parameters. This approach, while being computationally efficient is also fairly intensive in memory
usage. This is because the standard version of the algorithm effectively requires storing internal
states of the unfolded network core at every time-step in order to be able to evaluate correct partial
derivatives.

2.2   Trading memory for computation time

The general idea of trading computation time and memory consumption in general computation
graphs has been investigated in the automatic differentiation community (Dauvergne and Hascoët
[2006]). Recently, the rise of deep architectures and recurrent networks has increased interest in a less
general case where the graph of forward computation is a chain and gradients have to be chained in a
reverse order. This simplification leads to relatively simple memory-saving strategies and heuristics.
In the context of BPTT, instead of storing hidden network states, some of the intermediate results can
be recomputed on demand by executing an extra forward operation.
                                                                 √
Chen et. al. proposed subdividing the sequence of size t into t equal parts and memorizing only
hidden states √
              between the subsequences and all internal states within each segment (Chen et al. [2016]).
This uses O( t) memory at the cost of making an additional forward pass on average, as once the
errors are backpropagated through the right-side of the sequence, the second-last subsequence
                                                                                       √          has to
be restored by repeating a number of forward operations. We refer to this as Chen’s t algorithm.
The authors also suggest applying the same technique recursively several times by sub-dividing the
sequence into k equal parts and terminating the recursion once the subsequence length becomes less
than k. The authors have established that this would lead to memory consumption of O(k logk+1 (t))
and computational complexity of O(t logk (t)). This algorithm has a minimum possible memory
usage of log2 (t) in the case when k = 1. We refer to this as Chen’s recursive algorithm.


                                                    2

## Page 3

3      Memory-efficient backpropagation through time

We first discuss two simple examples: when memory is very scarce, and when it is somewhat limited.
When memory is very scarce, it is straightforward to design a simple but computationally inefficient
algorithm for backpropagation of errors on RNNs which only uses only a constant amount of memory.
Every time when the state of the network at time t has to be restored, the algorithm would simply
re-evaluate the state by forward-propagating inputs starting from the beginning until time t. As
backpropagation happens in the reverse temporal order, results from the previous forward steps can
not be reused (as there is no memory to store them). This would require repeating t forward steps
before backpropagating gradients one step backwards (we only remember inputs and the initial state).
This would produce an algorithm requiring t(t + 1)/2 forward passes to backpropagate errors over t
time steps. The algorithm would be O(1) in space and O(t2 ) in time.
A simple way of reducing memory consumption is simply to store only hidden RNN states at all time
points. When errors have to be backpropagated from time t to t − 1, an internal RNN core state can
be re-evaluated by executing another forward operation taking the previous hidden state as an input.
The backward operation can follow immediately. This approach can lead to fairly significant memory
savings, as typically the recurrent network hidden state is much smaller than an internal state of the
network core itself. On the other hand this leads to another forward operation being executed during
the backpropagation stage.

3.1     Backpropagation though time with selective hidden state memorization (BPTT-HSM)

The idea behind the proposed algorithm is to compromise between two previous extremes. Suppose
that we want to forward and backpropagate a sequence of length t, but we are only able to store m
hidden states in memory at any given time. We may reuse the same memory slots to store different
hidden states during backpropagation. Also, suppose that we have a single RNN core available for
the purposes of intermediate calculations which is able to store a single internal state. Define C(t, m)
as a computational cost of backpropagation measured in terms of how many forward-operations one
has to make in total during forward and backpropagation steps combined when following an optimal
memory usage policy minimizing the computational cost. One can easily set the boundary conditions:
C(t, 1) = 12 t(t + 1) is the cost of the minimal memory approach, while C(t, m) = 2t − 1 for all
m ≥ t when memory is plentiful (as shown in Fig. 3 a). Our approach is illustrated in Figure 1. Once
we start forward-propagating steps at time t = t0 , at any given point y > t0 we can choose to put the
current hidden state into memory (step 1). This step has the cost of y forward operations. States will
be read in the reverse order in which they were written: this allows the algorithm to store states in a
stack. Once the state is put into memory at time y = D(t, m), we can reduce the problem into two
parts by using a divide-and-conquer approach: running the same algorithm on the t > y side of the
sequence while using m − 1 of the remaining memory slots at the cost of C(t − y, m − 1) (step 2),
and then reusing m memory slots when backpropagating on the t ≤ y side at the cost of C(y, m)
(step 3). We use a full size m memory capacity when performing step 3 because we could release the
hidden state y immediately after finishing step 2.

      Step 1: cost = y                                                    Legend
                                                                          Hidden state is propagated

       1       2     ...       y        y+1      ...      t               Gradients get back-propagated
                                                                          Hidden state stored in memory

                                                                     t    Internal state of RNN core at time t

                                                                            A single forward operation

      Step 2: cost = C(t-y, m-1)        y+1      ...      t                 A single backward operation

                                                                                   Recursive application
                                                                                   of the algorithm
                                                                         Hidden state is read from memory

       1       2     ...       y       Step 3: cost = C(y, m)            Hidden state is saved in memory
                                                                         Hidden state is removed from memory


                         Figure 1: The proposed divide-and-conquer approach.



                                                   3

## Page 4

(a) Theoretical computational cost measured (b) Benchmarked computational cost mea-
         in number of forward operations per time step. sured in miliseconds.

Figure 2: Computational cost per time-step when the algorithm is allowed to remember 10 (red), 50
(green), 100 (blue), 500 (violet), 1000 (cyan) hidden states. The grey line shows the performance
of standard BPTT without memory constraints; (b) also includes a large constant value caused by a
single backwards step per time step which was excluded from the theoretical computation, which
value makes a relative performance loss much less severe in practice than in theory.

The base case for the recurrent algorithm is simply a sequence of length t = 1 when forward and
backward propagation may be done trivially on a single available RNN network core. This step has
the cost C(1, m) = 1.
Having established the protocol we may find an optimal policy D(t, m). Define the cost of choosing
the first state to be pushed at position y and later following the optimal policy as:

                             Q(t, m, y) = y + C(t − y, m − 1) + C(y, m)                           (1)


                                                             D(t, m) = argmin Q(t, m, y)          (3)
          C(t, m) = Q(t, m, D(t, m))          (2)                        1≤y<t




               1                  time
                                         1    1          t      1                1     1        time
         1

                                                              11
                   CPTS ≈ 2                                                       CPTS ≈ 3
                                                                      Hidden state stored in memory
                                         1    1
                                                                      Forward computation
                                                                      Backward computation

  a)         Order of execution                b)               CPTS cost per time step in the number
                                                                      of forward operations

Figure 3: Illustration of the optimal policy for m = 4 and a) t = 4 and b) t = 10. Logical sequence
time goes from left to right, while execution happens from top to the bottom.

Equations can be solved exactly by using dynamic programming subject to the boundary conditions
established previously (e.g. as in Figure 2(a)). D(t, m) will determine the optimal policy to follow.
Pseudocode is given in the supplementary material. Figure 3 illustrates an optimal policy found for
two simple cases.

3.2    Backpropagation though time with selective internal state memorization (BPTT-ISM)

Saving internal RNN core states instead of hidden RNN states would allow us to save a single forward
operation during backpropagation in every divide-and-conquer step, but at a higher memory cost.


                                                    4

## Page 5

Suppose we have a memory capacity capable of saving exactly m internal RNN states. First, we need
to modify the boundary conditions: C(t, 1) = 12 t(t + 1) is a cost reflecting the minimal memory
approach, while C(t, m) = t for all m ≥ t when memory is plentiful (equivalent to standard BPTT).
As previously, C(t, m) is defined to be the computational cost for combined forward and backward
propagations over a sequence of length t with memory allowance m while following an optimal
memory usage policy. As before, the cost is measured in terms of the amount of total forward steps
made, because the number of backwards steps is constant. Similarly to BPTT-HSM, the process
can be divided into parts using divide-and-conquer approach (Fig 4). For any values of t and m
position of the first memorization y = D(t, m) is evaluated. y forward operations are executed and
an internal RNN core state is placed into memory. This step has the cost of y forward operations
(Step 1 in Figure 4). As the internal state also contains an output hidden state, the same algorithm can
be recurrently run on the high-time (right) side of the sequence while having on less memory slot
available (Step 2 in Figure 4). This step has the cost of C(t − y, m − 1) forward operations. Once
gradients are backpropagated through the right side of the sequence, backpropagation can be done
over the stored RNN core (Step 3 in Figure 4). This step has no additional cost as it involves no more
forward operations. The memory slot can now be released leaving m memory available. Finally, the
same algorithm is run on the left-side of the sequence (Step 4 in Figure 4). This final step has the cost
of C(y − 1, m) forward operations. Summing the costs gives us the following equation:
                             Q(t, m, y) = y + C(y − 1, m) + C(t − y, m − 1)                                    (4)
Recursion has a single base case: backpropagation over an empty sequence is a nil operation which
has no computational cost making C(0, m) = 0.

      Step 1: cost = y                                                     Legend
                                                                           Hidden state gets propagated
       1         ...   y-1         y         y+1       ...         t   t   Internal stat of RNN core at time t
                                                                           Internal RNN core state stored in
                                                                           memory (incl. output hidden state)
      Step 2:                                                              Hidden state is read from memory
      cost = C(t-y, m-1)           y         y+1       ...         t          Internal state is saved
                                                                              Internal state is removed

      Step 3:                              A single backwards                       Recursive application
      cost = 0                     y       operation, no forward
                                           operations involved.
                                                                                    of the algorithm
                                                                           Gradients get back-propagated
                                                                           A single initial RNN hidden state


       1     ...       y-1         y         Step 4:                         A single forward operation

                                             cost = C(y-1, m)                A single backward operation


            Figure 4: Illustration of the divide-and-conquer approach used by BPTT-ISM.

Compared to the previous section (20) stays the same while (19) is minimized over 1 ≤ y ≤ t instead
of 1 ≤ y < t. This is because it is meaningful to remember the last internal state while there was
no reason to remember the last hidden state. A numerical solution of C(t, m) for several different
memory capacities is shown in Figure 5(a).
                                       D(t, m) = argmin Q(t, m, y)                                             (5)
                                                    1≤y≤t


As seen in Figure 5(a), our methodology saves 95% of memory for sequences of 1000 (excluding input
vectors) while using only 33% more time per training-iteration than the standard BPTT (assuming a
single backward step being twice as expensive as a forward step).

3.3    Backpropagation though time with mixed state memorization (BPTT-MSM)

It is possible to derive an even more general model by combining both approaches as described in
Sections 3.1 and 3.2. Suppose we have a total memory capacity m measured in terms of how much a
single hidden states can be remembered. Also suppose that storing an internal RNN core state takes
α times more memory where α ≥ 2 is some integer number. We will choose between saving a single
hidden state while using a single memory unit and storing an internal RNN core state by using α


                                                      5

## Page 6

(a) BPTT-ISM (section 3.2).                     (b) BPTT-MSM (section 3.3).

Figure 5: Comparison of two backpropagation algorithms in terms of theoretical costs. Different
lines show the number of forward operations per time-step when the memory capacity is limited to
10 (red), 50 (green), 100 (blue), 500 (violet), 1000 (cyan) internal RNN core states. Please note that
the units of memory measurement are different than in Figure 2(a) (size of an internal state vs size of
a hidden state). It was assumed that the size of an internal core state is α = 5 times larger than the
size of a hidden state. The value of α influences only the right plot. All costs shown on the right plot
should be less than the respective costs shown on the left plot for any value of α.

times more memory. The benefit of storing an internal RNN core state is that we will be able to save
a single forward operation during backpropagation.
Define C(t, m) as a computational cost in terms of a total amount of forward operations when
running an optimal strategy. We use the following boundary conditions: C(t, 1) = 12 t(t + 1) as a
cost reflecting the minimal memory approach, while C(t, m) = t for all m ≥ αt when memory is
plentiful and C(t − y, m) = ∞ for all m ≤ 0 and C(0, m) = 0 for notational convenience. We use
a similar divide-and-conquer approach to the one used in previous sections.
Define Q1 (t, m, y) as the computational cost if we choose to firstly remember a hidden state at
position y and thereafter follow an optimal policy (identical to ( 18)):
                           Q1 (t, m, y) = y + C(y, m) + C(t − y, m − 1)                              (6)
Similarly, define Q2 (t, m, y) as the computational cost if we choose to firstly remember an internal
state at position y and thereafter follow an optimal policy (similar to ( 4) except that now the internal
state takes α memory units):
                        Q2 (t, m, y) = y + C(y − 1, m) + C(t − y, m − α)                             (7)
Define D1 as an optimal position of the next push assuming that the next state to be pushed is a
hidden state and define D2 as an optimal position if the next push is an internal core state. Note that
D2 has a different range over which it is minimized, for the same reasons as in equation 5:
               D1 (t, m) = argmin Q1 (t, m, y)         D2 (t, m) = argmin Q2 (t, m, y)               (8)
                             1≤y<t                                   1≤y≤t

Also define Ci (t, m) = Qi (t, m, D(t, m)) and finally:
                     C(t, m) = min Ci (t, m)         H(t, m) = argmin Ci (t, m)                      (9)
                                   i                                 i

We can solve the above equations by using simple dynamic programming. H(t, m) will indicate
whether the next state to be pushed into memory in a hidden state or an internal state, while the
respective values if D1 (t, m) and D2 (t, m) will indicate the position of the next push.

3.4   Removing double hidden-state memorization

Definition 3 of internal RNN core state would typically require for a hidden input state to be included
for each memorization. This may lead to the duplication of information. For example, when an
optimal strategy is to remember a few internal RNN core states in sequence, a memorized hidden
output of one would be equal to a memorized hidden input for the other one (see Definition 3).


                                                   6

## Page 7

Every time we want to push an internal RNN core state onto the stack and a previous internal state is
already there, we may omit pushing the input hidden state. Recall that an internal core RNN state
when an input hidden state is otherwise not known is α times larger than a hidden state. Define β ≤ α
as the space required to memorize the internal core state when an input hidden state is known. A
relationship between α and β is application-specific, but in many circumstances α = β + 1. We only
have to modify (7) to reflect this optimization:
                Q2 (t, m, y) = y + C(y − 1, m) + C(t − y, m − 1y>1 α − 1y=1 β)                      (10)
1 is an indicator function. Equations for H(t, m), Di (t, m) and C(t, m) are identical to (8) and (9).

3.5   Analytical upper bound for BPTT-HSM
                                                                                                1
We have established a theoretical upper bound for BPTT-HSM algorithm as C(t, m) ≤ mt1+ m . As
                                                                                                 1
the bound is not tight for short sequences, it was also numerically verified that C(t, m) < 4t1+ m for
                                          1
t < 105 and m < 103 , or less than 3t1+ m if the initial forward pass is excluded. In addition to that,
                                                                    m
we have established a different bound in the regime where t < mm! . For any integer value a and for
          a
all t < ma! the computational cost is bounded by C(t, m) ≤ (a + 1)t. The proofs are given in the
supplementary material. Please refer to supplementary material for discussion on the upper bounds
for BPTT-MSM and BPTT-ISM.

3.6   Comparison of the three different strategies




                   (a) Using 10α memory                      (b) Using 20α memory

Figure 6: Comparison of three strategies in the case when a size of an internal RNN core state is
α = 5 times larger than that of the hidden state, and the total memory capacity allows us remember
either 10 internal RNN states, or 50 hidden states or any arbitrary mixture of those in the left plot
and (20, 100) respectively in the right plot. The red curve illustrates BPTT-HSM, the green curve
- BPTT-ISM and the blue curve - BPTT-MSM. Please note that for large sequence lengths the red
curve out-performs the green one, and the blue curve outperforms the other two.

Computational costs for each previously described strategy and the results are shown in Figure 6.
BPTT-MSM outperforms both BPTT-ISM and BPTT-HSM. This is unsurprising, because the search
space in that case is a superset of both strategy spaces, while the algorothm finds an optimal strategy
within that space. Also, for a fixed memory capacity, the strategy memorizing only hidden states
outperforms a strategy memorizing internal RNN core states for long sequences, while the latter
outperforms the former for relatively short sequences.

4     Discussion
We used an LSTM mapping 256 inputs to 256 with a batch size of 64 and measured execution time for
a single gradient descent step (forward and backward operation combined) as a function of sequence
length (Figure 2(b)). Please note that measured computational time also includes the time taken by
backward operations at each time-step which dynamic programming equations did not take into the
account. A single backward operation is usually twice as expensive than a orward operation, because
it involves evaluating gradients both with respect to input data and internal parameters. Still, as the
number of backward operations is constant it has no impact on the optimal strategy.


                                                  7

## Page 8

4.1   Optimality

The dynamic program finds the optimal computational strategy by construction, subject to memory
constraints and a fairly general model that we impose. As both strategies proposed by Chen et al.
[2016] are consistent with all the assumptions that we have made in section 3.4 when applied to RNNs,
BPTT-MSM is guaranteed to perform at least as well under any memory budget and any sequence
length. This is because strategies proposed by Chen et al. [2016] can be expressed by providing a
(potentially suboptimal) policy Di (t, m), H(t, m) subject to the same equations for Qi (t, m).
                                             √
4.2   Numerical comparison with Chen’s t algorithm
        √                                    √                    √
Chen’s t algorithm requires to remember t hidden states and t internal RNN states (excluding
input hidden states), while the recursive approach requires to remember at least log2 t hidden states.
In other words, the model does not allow for a fine-grained control over memory usage and rather
saves some memory. In the meantime our proposed BPTT-MSM can fit within almost arbitrary
constant memory constraints, and this is the main advantage of our algorithm.




                                                   √
Figure 7: Left: memory consumption divided by t(1 + β) for a fixed computational
                                                                         √         cost C = 2.
Right: computational cost per time-step for a fixed memory consumption of t(1 + β). Red, green
and blue curves correspond to β = 2, 5, 10 respectively.
                              √
The non-recursive Chen’s t approach does not allow to match any particular memory budget
making a like-for-like comparison difficult. Instead of fixing the memory budge, it√is possible to fix
computational cost at 2 forwards iterations on average to match the cost of the  √ t algorithm and
observe how much memory   √    would  our  approach
                                                √   use. Memory    usage  by the   t algorithm would
be equivalent to saving t hidden states and t internal core states. Lets suppose that the internal
RNN core state is α times larger than hidden states. In this case the size of the internal RNN core
state excluding√ the input hidden
                             √     state is β = α − 1. This would
                                                              √      give a memory√usage of Chen’s
algorithm as t(1 + β) = t(α), as it needs to remember t hidden states and t internal states
where input hidden states√can be omitted to avoid duplication. Figure 7 illustrates memory usage by
our algorithm divided by t(1 + β) for a fixed execution speed of 2 as a function of sequence length
and for different values of parameter β. Values lower than 1 indicate memory savings. As it is seen,
we can save a significant amount of memory for the same computational cost.
                                                                                           √
Another experiment is to measure computational cost for a fixed memory consumption √    of   t(1 + β).
The results are shown in Figure 7. Computational cost of 2 corresponds to Chen’s t algorithm. This
illustrates that our approach
                          √ does not perform significantly faster (although it does not do any worse).
This is because Chen’s t strategy is actually near optimal for this particular memory budget. Still,
as seen from the previous paragraph, this memory budget is already in the regime of diminishing
returns and further memory reductions are possible for almost the same computational cost.

5     Conclusion
In this paper, we proposed a novel approach for finding optimal backpropagation strategies for
recurrent neural networks for a fixed user-defined memory budget. We have demonstrated that the
most general of the algorithms is at least as good as many other used common heuristics. The main
advantage of our approach is the ability to tightly fit to almost any user-specified memory constraints
gaining maximal computational performance.


                                                  8

## Page 9

References
Tianqi Chen, Bing Xu, Zhiyuan Zhang, and Carlos Guestrin. Training deep nets with sublinear
  memory cost. arXiv preprint arXiv:1604.06174, 2016.
Benjamin Dauvergne and Laurent Hascoët. The data-flow equations of checkpointing in reverse
  automatic differentiation. In Computational Science–ICCS 2006, pages 566–573. Springer, 2006.
Douglas Eck and Juergen Schmidhuber. A first look at music composition using LSTM recurrent
  neural networks. Istituto Dalle Molle Di Studi Sull Intelligenza Artificiale, 103, 2002.
Alan Graves, Abdel-rahman Mohamed, and Geoffrey Hinton. Speech recognition with deep recurrent
  neural networks. In Acoustics, Speech and Signal Processing (ICASSP), 2013 IEEE International
  Conference on, pages 6645–6649. IEEE, 2013.
Alex Graves. Supervised Sequence Labelling with Recurrent Neural Networks. Studies in Computa-
  tional Intelligence. Springer, 2012.
Alex Graves, Greg Wayne, and Ivo Danihelka.            Neural turing machines.       arXiv preprint
  arXiv:1410.5401, 2014.
Edward Grefenstette, Karl Moritz Hermann, Mustafa Suleyman, and Phil Blunsom. Learning to
  transduce with unbounded memory. In Advances in Neural Information Processing Systems, pages
  1819–1827, 2015.
Karol Gregor, Ivo Danihelka, Alex Graves, and Daan Wierstra. Draw: A recurrent neural network for
  image generation. arXiv preprint arXiv:1502.04623, 2015.
Sepp Hochreiter and Jürgen Schmidhuber. Long short-term memory. Neural computation, 9(8):
  1735–1780, 1997.
Volodymyr Mnih, Adria Puigdomenech Badia, Mehdi Mirza, Alex Graves, Timothy P Lillicrap, Tim
  Harley, David Silver, and Koray Kavukcuoglu. Asynchronous methods for deep reinforcement
  learning. In Proceedings of the International Conference on Machine Learning (ICML), 2016. To
  appear.
David E Rumelhart, Geoffrey E Hinton, and Ronald J Williams. Learning internal representations by
  error propagation. Technical report, DTIC Document, 1985.
Ivan Sorokin, Alexey Seleznev, Mikhail Pavlov, Aleksandr Fedorov, and Anastasiia Ignateva. Deep
  attention recurrent Q-network. arXiv preprint arXiv:1512.01693, 2015.
Ilya Sutskever, James Martens, and Geoffrey E Hinton. Generating text with recurrent neural networks.
   In Proceedings of the 28th International Conference on Machine Learning (ICML-11), pages
   1017–1024, 2011.
Paul J Werbos. Backpropagation through time: what it does and how to do it. Proceedings of the
  IEEE, 78(10):1550–1560, 1990.




                                                 9

## Page 10

A    Pseudocode for BPTT-HSM

   Below is a pseudocode of an algorithm which evaluates an optimal policy for BPTT-HSM. This
   algorithm has a complexity of O(t2 · m) but it is possible to optimize to to O(t · m) by exploiting
   convexity in t. In any case, this is a one-off computation which does not have to be repeated while
   training an RNN.

   Algorithm 1: BPTT-HSM strategy evaluation.
   input : tmax – maximum sequence length; mmax – maximum memory capacity
 1 E VALUATE S TRATEGY (tmax , mmax )
 2    Let C and D each be a 2D array of size tmax × mmax
 3    for r ∈ {1, . . . , tmax } do
 4        C[t][1] ← t(t+1) 2
 5        for m ∈ {t, . . . , mmax } do
 6            C[t][m] ← 2t − 1
 7            D[t][m] ← 1
 8    for m ∈ {2, . . . , mmax } do
 9        for t ∈ {m + 1, . . . , tmax } do
10            Cmin ← ∞
11            for y ∈ {1, . . . , t − 1} do
12                c ← y + C[y][m] + C[t − y][m − 1]
13                if c < Cmin then
14                      Cmin ← c
15                      D[t][m] ← y
16            C[t][m] ← Cmin
17    return (C, D)


  Algorithm 2, shown below, contains pseudocode which executes the precomputed policy.

   Algorithm 2: BPTT-HSM strategy execution.
   input : D – previously evaluated policy; rnnCore – mutable RNN core network; stack – a stack
             containing memorized hidden states; gradHidden – a gradient with respect to the last hidden
             state; m – memory capacity available in the stack; t – subsequence length; s – starting
             subsequence index;
 1 E XECUTE S TRATEGY (D, rnnCore, stack, gradHidden, m, t, s)
 2    hiddenState = P EEK(stack)
 3    if t = 0 then
 4         return gradHidden
 5    else if t = 1 then
 6         output ← F ORWARD(rnnCore, G ET I NPUT(s), hiddenState)
 7         gradOutput ← S ET O UTPUTA ND G ET G RAD O UTPUT(s + t, output)
 8         (gradInput, gradHiddenPrevious) ← BACKWARD(rnnCore, G ET I NPUT(s), hiddenState,
 9                                                           gradOuput, gradHidden)
10         S ET G RAD I NPUT(s + t, gradInput)
11         return gradHiddenPrevious
12    else
13         y ← D[t][m]
14         for i ∈ {0, . . . , t − 1} do
15             output, hiddenState ← F ORWARD(rnnCore, G ET I NPUT(s + i), hiddenState)
16         P USH(stack, hiddenState)
17         gradHiddenR ← E XECUTE S TRATEGY(D, rnnCore, stack, gradHidden, m − 1, t − y, s + y)
18         P OP(stack)
19         gradHiddenL ← E XECUTE S TRATEGY(D, rnnCore, stack, gradHiddenR, m, y, s)
20         return gradHiddenL



                                                    10

## Page 11

B     Upper bound of the computational costs for BPTT-SHM
B.1   General upper bound

Consider the following dynamic program
                       C(t, m) = min (y + C(t − y, m − 1) + C(y, m))                             (11)
                                       1≤y<t

with boundary conditions: C(t, 1) = 21 t(t + 2) and C(t, m) = 2t − 1 for all m ≥ t
Proposition 1. We have C(t, m) ≤ mt1+1/m for all t, m ≥ 1.

Proof. It is straightforward to check that the bound is satisfied at the boundaries. Now let us define
the boolean functions A(t, m) := {C(t, m) ≤ mt1+1/m } and A(m) := {∀t ≥ 1, C(t, m) ≤
mt1+1/m }.
Let us prove by induction on m that A(m) is true. Thus assume A(m) is true and let us prove that
A(m + 1) is also true. For that, we will prove by induction on t that A(t, m + 1) is true. Thus for
any t ≥ 2, assume A(y, m + 1) is true for all y < t and let us prove that A(t, m + 1) is also true.
We have
                                                                       
              C(t, m + 1)     =       min y + C(t − y, m) + C(y, m + 1)                          (12)
                                      1≤y<t

                                      min y + m(t − y)1+1/m + (m + 1)y 1+1/(m+1)
                                                                                
                              =                                                                  (13)
                                      1≤y<t

using our inductive assumption that A(y, m + 1) and A(t − y, m) are true.
For any real number y ∈ [1, t − 1], define g(y) = y + m(t − y)1+1/m + (m + 1)y 1+1/(m+1) . g is
convex (as the sum of 3 convex functions) and is smooth over [1, t − 1] with
                       g 0 (y) = 1 − (m + 1)(t − y)1/m + (m + 2)y 1/(m+1) ,
and
                                    m+1                     m + 2 1/(m+1)−1
                        g 00 (y) =         (t − y)1/m−1 +        y          .
                                     m                      m+1
Notice that g 00 is positive and convex, thus
                                                            m+1
             max |g 00 (s)| = max(g 00 (1), g 00 (t − 1)) ≤      (1 + (t − 1)1/m−1 ) ≤ 4.        (14)
           1≤s≤t−1                                           m
Let y ∗ the (unique) optimum of g (i.e., such that g 0 (y ∗ ) = 0). Then we have
          C(t, m + 1) ≤ g(by ∗ c)
                                                                1
                         ≤ g(y ∗ ) + (y ∗ − by ∗ c)g 0 (y ∗ ) + (y ∗ − by ∗ c)2 max |g 00 (s)|
                                                                2              1≤s≤t−1
                                 ∗
                         ≤ g(y ) + 2
                         ≤ g(ỹ) + 2
where ỹ defined as the unique solution to
                                              t − y = y m/(m+1) .                                (15)

Notice that for any t ≥ 2, ỹ ∈ [1, t). We deduce from (13) that
                C(t, m + 1)       ≤    ỹ + m(t − ỹ)1+1/m + (m + 1)ỹ 1+1/(m+1) + 2
                                  ≤    ỹ + mỹ + (m + 1)ỹ 1+1/(m+1) + 2                        (16)

Now, using the convexity of x 7→ x1+1/(m+1) and since y < t, we have
                                                                  1
                 t1+1/(m+1) ≥ ỹ 1+1/(m+1) + (t − ỹ)(1 +             )ỹ 1/(m+1)
                                                               m+1
                                                                    1
                                = ỹ 1+1/(m+1) + ỹ m/(m+1) (1 +           )ỹ
                                                                  m+1
                                                         1
                                = ỹ 1+1/(m+1) + (1 +         )ỹ                                (17)
                                                       m+1

                                                      11

## Page 12

(where the last equality derives from the definition of ỹ in (15)). Now putting (17) into (16) we
deduce:
                                                                          1
            C(t, m + 1) ≤ ỹ + mỹ + (m + 1) t1+1/(m+1) − (1 +
                                                                                 
                                                                               )ỹ + 2
                                                                        m+1
                           = (m + 1)t1+1/(m+1) − ỹ + 2
                             ≤    (m + 1)t1+1/(m+1) ,
as soon as ỹ ≥ 2, which happens when t ≥ 4. Now the cases t < 4 (which actually corresponds to
the 2 cases: (t = 3, m = 2) and (t = 3, m = 3)) are verified numerically.

B.2   Upper bound for short sequences

The algorithm described in the previous section finds an optimal solution using dynamic programming.
It is trival to show that C(t, m) is an increasing function in t and we will make use of this property.
It is possible to prove a computational upper bound by finding a potentially sub-optimal policy and
evaluating its cost. Alternatively, one can find a policy for a given computational cost, and then use
this as an upper bound for an optimal policy.
It was established that when memory equals to the sequence (t = m) length then C(t, m) = 2t − 1 <
2t. Define T (a, m) as the maximum sequence length t for which an average computational cost
C(t, m)/t ≤ a. Hence, we can clearly see that T (2, m) ≥ m.
                                        a−1
                                  m
Proposition 2. We have T (a, m) ≥ (a−1)!

Proof. This is clearly satisfied for the case a = 2. Assume that proposition is true for some value a.
We prove by induction that this is also satisfied for all other values of a.

   CPTS ≈ 2                time      CPTS ≈ 3                                                   time
                                                             t
        1     1                           1     1                 1                1      1
                                                                 T(2, m-1)

                                                                 11
                                              T(2, m)
                                                                                T(m, 3) = m(m+1)/2
             T(2, m) = m

                                          1     1                       Hidden state stored in memory

   Order of execution                                                   Forward computation
                                                                        Backward computation
                                                                        cost per time step in the number
 a)                                           b)                 CPTS   of forward operations

Figure 8: Illustration of the optimal strategy for two easy cases: a) t = 4, m = 4 and b) t = 10, m = 4.
T (a, m) is the maximum sequence length for which C(t, m) ≤ at, where a = CPTS (cost per time
step). Note that we can construct more expensive fixed-CPTS strategies by composing cheaper
fixed-CPTS strategies. Each sub-strategy in Figure b has one less memory slot available when going
to the right. In the case of arbitrary sequence lengths strategies may not look as nice.
                                    Pm
Consider a sequence of length t = i=1 T (a, i). We will make the first initial pass over the sequence
at the cost t and will memorize hidden states spaced at intervals T (a, m), T (a, m − 1) .. T (a, 2)
(Figure 8). Once the hidden states are memorized, we can run the same backpropagation algorithm
on each sub-sequence each time paying the cost of ≤ a per time-step (Proposition 2). This will make
the local cost of the algorithm C(t, a + 1) ≤ t + ta = (a + 1)t. As this makes the cost per time-step
                            Pm              Pm ia−1          a
≤ a, T (a + 1, m) ≥ t = i=1 T (a, i) ≥ i=1 (a−1)!       ≥ ma! .


                                                         a
This implies that C(t, m) ≤ (a + 1)t when t ≤ ma! . Please note that this is a much better result
comparing to a strategy when interval is sub-divided into equal-sub-intervals several times recursively,


                                                    12

## Page 13

a
as the later strategy would only give C(t, m) ≤ (a + 1)t for t ≤ m                    a
                                                                    aa while (a!  a ) for the same
computational cost. It turns out that it is non-trivial to invert this function to state computation
explicitly as a function of t, m.

B.3   Analytical upper bounds for BPTT-ISM and BPTT-MSM

When we are capable of memorizing internal core states instead of hidden states, we can apply almost
exactly the same calculation of the upper bound as in Section 3.5 while still being conservative. The
main difference though a removal of a single forward operation per time-step. This would give us
                                                                       a
the upper bound of the computational cost as C(t, m) ≤ at for t ≤ ma! . The same upper bound of
                  1                                                      a
C(t, m) ≤ mt1+ m can be assumed to be true for the case when t > ma! , because an internal state
also includes a hidden state, and the derived optimal algorithm can not do any worse for the same
number of m. Please note that in this case the same number of m constitutes for a larger actual
memory usage, as the units of measurement are different. T (a, m) is the maximum sequence length
for which a computational cost C(T (a, m), m) ≤ at.
Any upper bounds derived for the case of BPTT-HSM will also hold for the case of BPTT-MSM,
because the later is generalization of the former technique, and an optimal policy found will be at
least as good as.

C     Generalizing to deep feed-forward networks
BPTT-MSM can also be generalized to deep network architectures rather than RNNs as long as the
computational graph is a linear chain. The main difference is that different layers in deep architectures
are non-homogeneous (i.e., have different computational costs and memory requirements) while
cores within the same RNN are homogeneous. This difference can be addressed by modifying the
dynamic program formulation.
To start with, lets derive a strategy when only hidden states are stored. We can recall that an optimal
policy of BPTT-HSM algorithm could be found by solving given dynamic programming equations.
Cost if we choose to memorize next state at position y and thereafter we follow an optimal policy:
                           Q(t, m, y) = y + C(t − y, m − 1) + C(y, m)                               (18)

Optimal position of the next memorization:
                                    D(t, m) = argmin Q(t, m, y)                                     (19)
                                                 1≤y<t


Computational cost under the optimal policy:
                                     C(t, m) = Q(t, m, D(t, m))                                     (20)

As in the case of RNNs, we choose to remember only some of the intermediate output results (hidden
states) and recompute all internal states (and other hidden states) on demand while fitting within
some memory allowance. As sizes of internal representations of different layers are different, it is
necessary to include a size of a "working" network layer into our current memory allowance. In the
case of RNNs this constant factor could be comfortably ignored. In addition to that, hidden states
produced by different layers will also have different sizes.
Suppose that the cost of recomputing layer y is uy while the size of a hidden state computed after
step y has the size of sy . We also assume that the initial input vector is always available.
                     Px+y
Define U (x, y) = i=x+1 ui as a cumulative computational cost of forward propagation when
x bottom layers are cut-off and we are forward propagating over y layers . Also, define pi to be
the size of an internal state of some given network layer: this defined as the minimum memory
requirement to execute forward and backward operations on a given layer. Neither forward not
backward operation is impossible if we have less memory left that the operation requires. Define the
maximum memory usage when executing forward operation on layers from x + 1 to y inclusive as
P (x, y) = maxx<i≤y pi . For the reasons discussed previously it is convenient to set computational


                                                   13

## Page 14

cost to infinity when we have have less than required memory available: K(x, y, m) = 0 if P (x, y) ≤
m and K(x, y, m) = ∞ if P (x, y) > m.
Consider a part of the neural network with x bottom layers cut-off. Define C(t, m − 1, x) as a
computation cost of a combined forward and back-propagation on such network over t bottom layers.
The cost of a combined forward and back-propagation of the cut-off section assuming that the next
memorization happens at position y is:
      Q(t, m, y, x) = U (x, y) + K(x, y, m) + C(t − y, m − sx+y , x + y) + C(y, m, x)          (21)

K(x, y, m) prevents us from making an impossible back-propagation commitment when memory is
not enough.
It is now trivial to define position of the next memorization as:
                                 D(t, m, x) = argmin Q(t, m, y, x)                             (22)
                                                 1≤y<t


And hence we can evaluate a cost under the optimal policy:
                                C(t, m, x) = Q(t, m, D(t, m, x), x)                            (23)

As previously, we have to set boundary conditions:
When no extra memory left:
                                                   x+t
                                                   X
                                    C(t, 0, x) =         (t − i + 1)ui                         (24)
                                                   i=x
                                        Px+t
When the memory is plentiful (m >=         i=x si ):
                                                            x+t−1
                                                             X
                                    C(t, m, x) = ut +               2ui                        (25)
                                                             i=x


Another boundary condition applies when the network has zero depth: C(t, m, x) = 0 when
x + t > N and N is the number of layer in the network and also C(t, m, x) = 0 when t ≤ 0. It is
convenient to set C(t, m, x) = ∞ for m < 0 to emphasize that memory can never become negative.
We can solve the equations using dynamic programming, but unlike in the recurrent case when
dynamic programming required filling a 3D rather than a 2D array. This means that evaluation of the
strategy may become impractical for sequences longer than a few hundred, but a good thing is that a
strategy is a one-off computational.
The algorithm is executed as follows: if any any point we start a recursive call of the algorithm at
layer x while having memory allowance m, we evaluate y = D(t, m, x), forward-propagate states
until y, memorize the next state and call the algorithm recursively both parts of the sequence.
Similarly equations can be generalized for BPTT-ISM and BPTT-MSM algorithms,




                                                   14
