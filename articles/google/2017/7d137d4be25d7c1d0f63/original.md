# Neural Message Passing for Quantum Chemistry

Source: https://arxiv.org/pdf/1704.01212

## Page 1

Neural Message Passing for Quantum Chemistry


                                                      Justin Gilmer 1 Samuel S. Schoenholz 1 Patrick F. Riley 2 Oriol Vinyals 3 George E. Dahl 1


                                                                   Abstract                                                                          Targets
                                                Supervised learning on molecules has incredi-                                     DFT
                                                ble potential to be useful in chemistry, drug dis-                         ⇠ 103 seconds E,!0 , ...




arXiv:1704.01212v2 [cs.LG] 12 Jun 2017
                                                covery, and materials science. Luckily, sev-
                                                eral promising and closely related neural network
                                                models invariant to molecular symmetries have                                  Message Passing Neural Net
                                                already been described in the literature. These
                                                models learn a message passing algorithm and
                                                aggregation procedure to compute a function of
                                                their entire input graph. At this point, the next
                                                step is to find a particularly effective variant of                                  ⇠ 10 2 seconds
                                                this general approach and apply it to chemical
                                                prediction benchmarks until we either solve them        Figure 1. A Message Passing Neural Network predicts quantum
                                                or reach the limits of the approach. In this pa-        properties of an organic molecule by modeling a computationally
                                                per, we reformulate existing models into a sin-         expensive DFT calculation.
                                                gle common framework we call Message Pass-
                                                ing Neural Networks (MPNNs) and explore ad-
                                                ditional novel variations within this framework.        Rupp et al., 2012; Rogers & Hahn, 2010; Montavon et al.,
                                                Using MPNNs we demonstrate state of the art re-         2012; Behler & Parrinello, 2007; Schoenholz et al., 2016)
                                                sults on an important molecular property predic-        has revolved around feature engineering. While neural net-
                                                tion benchmark; these results are strong enough         works have been applied in a variety of situations (Merk-
                                                that we believe future work should focus on             wirth & Lengauer, 2005; Micheli, 2009; Lusci et al., 2013;
                                                datasets with larger molecules or more accurate         Duvenaud et al., 2015), they have yet to become widely
                                                ground truth labels.                                    adopted. This situation is reminiscent of the state of image
                                                                                                        models before the broad adoption of convolutional neural
                                                                                                        networks and is due, in part, to a dearth of empirical evi-
                                         1. Introduction                                                dence that neural architectures with the appropriate induc-
                                         The past decade has seen remarkable success in the use         tive bias can be successful in this domain.
                                         of deep neural networks to understand and translate nat-       Recently, large scale quantum chemistry calculation and
                                         ural language (Wu et al., 2016), generate and decode com-      molecular dynamics simulations coupled with advances in
                                         plex audio signals (Hinton et al., 2012), and infer fea-       high throughput experiments have begun to generate data
                                         tures from real-world images and videos (Krizhevsky et al.,    at an unprecedented rate. Most classical techniques do
                                         2012). Although chemists have applied machine learn-           not make effective use of the larger amounts of data that
                                         ing to many problems over the years, predicting the prop-      are now available. The time is ripe to apply more power-
                                         erties of molecules and materials using machine learning       ful and flexible machine learning methods to these prob-
                                         (and especially deep learning) is still in its infancy. To     lems, assuming we can find models with suitable inductive
                                         date, most research applying machine learning to chemistry     biases. The symmetries of atomic systems suggest neu-
                                         tasks (Hansen et al., 2015; Huang & von Lilienfeld, 2016;      ral networks that operate on graph structured data and are
                                            1                                                           invariant to graph isomorphism might also be appropriate
                                             Google Brain 2 Google 3 Google DeepMind. Correspon-
                                         dence to: Justin Gilmer <gilmer@google.com>, George E. Dahl    for molecules. Sufficiently successful models could some-
                                         <gdahl@google.com>.                                            day help automate challenging chemical search problems
                                                                                                        in drug discovery or materials science.
                                         Proceedings of the 34 th International Conference on Machine
                                         Learning, Sydney, Australia, PMLR 70, 2017. Copyright 2017     In this paper, our goal is to demonstrate effective ma-
                                         by the author(s).                                              chine learning models for chemical prediction problems

## Page 2

Neural Message Passing for Quantum Chemistry

that are capable of learning their own features from molec-          true targets as measured by an extremely precise experi-
ular graphs directly and are invariant to graph isomorphism.         ment. The dataset containing the true targets on all 134k
To that end, we describe a general framework for super-              molecules does not currently exist. However, the ability
vised learning on graphs called Message Passing Neural               to fit the DFT approximation to within chemical accuracy
Networks (MPNNs) that simply abstracts the commonali-                would be an encouraging step in this direction. For all 13
ties between several of the most promising existing neural           targets, achieving chemical accuracy is at least as hard as
models for graph structured data, in order to make it easier         achieving DFT error. In the rest of this paper when we talk
to understand the relationships between them and come up             about chemical accuracy we generally mean with respect to
with novel variations. Given how many researchers have               our available ground truth labels.
published models that fit into the MPNN framework, we
                                                                     In this paper, by exploring novel variations of models in the
believe that the community should push this general ap-
                                                                     MPNN family, we are able to both achieve a new state of
proach as far as possible on practically important graph
                                                                     the art on the QM9 dataset and to predict the DFT calcula-
problems and only suggest new variations that are well
                                                                     tion to within chemical accuracy on all but two targets. In
motivated by applications, such as the application we con-
                                                                     particular, we provide the following key contributions:
sider here: predicting the quantum mechanical properties
of small organic molecules (see task schematic in figure 1).
                                                                       • We develop an MPNN which achieves state of the art
In general, the search for practically effective machine                 results on all 13 targets and predicts DFT to within
learning (ML) models in a given domain proceeds through                  chemical accuracy on 11 out of 13 targets.
a sequence of increasingly realistic and interesting bench-
marks. Here we focus on the QM9 dataset as such a bench-               • We develop several different MPNNs which predict
mark (Ramakrishnan et al., 2014). QM9 consists of 130k                   DFT to within chemical accuracy on 5 out of 13 tar-
molecules with 13 properties for each molecule which are                 gets while operating on the topology of the molecule
approximated by an expensive1 quantum mechanical simu-                   alone (with no spatial information as input).
lation method (DFT), to yield 13 corresponding regression
tasks. These tasks are plausibly representative of many im-            • We develop a general method to train MPNNs with
portant chemical prediction problems and are (currently)                 larger node representations without a corresponding
difficult for many existing methods. Additionally, QM9                   increase in computation time or memory, yielding a
also includes complete spatial information for the single                substantial savings over previous MPNNs for high di-
low energy conformation of the atoms in the molecule that                mensional node representations.
was used in calculating the chemical properties. QM9
therefore lets us consider both the setting where the com-           We believe our work is an important step towards making
plete molecular geometry is known (atomic distances, bond            well-designed MPNNs the default for supervised learning
angles, etc.) and the setting where we need to compute               on modestly sized molecules. In order for this to hap-
properties that might still be defined in terms of the spa-          pen, researchers need to perform careful empirical stud-
tial positions of atoms, but where only the atom and bond            ies to find the proper way to use these types of models
information (i.e. graph) is available as input. In the lat-          and to make any necessary improvements to them, it is
ter case, the model must implicitly fit something about the          not sufficient for these models to have been described in
computation used to determine a low energy 3D conforma-              the literature if there is only limited accompanying empir-
tion and hopefully would still work on problems where it is          ical work in the chemical domain. Indeed convolutional
not clear how to compute a reasonable 3D conformation.               neural networks existed for decades before careful empiri-
                                                                     cal work applying them to image classification (Krizhevsky
When measuring the performance of our models on QM9,                 et al., 2012) helped them displace SVMs on top of hand-
there are two important benchmark error levels. The first            engineered features for a host of computer vision problems.
is the estimated average error of the DFT approximation
to nature, which we refer to as “DFT error.” The sec-
ond, known as “chemical accuracy,” is a target error that            2. Message Passing Neural Networks
has been established by the chemistry community. Esti-               There are at least eight notable examples of models from
mates of DFT error and chemical accuracy are provided                the literature that we can describe using our Message Pass-
for each of the 13 targets in Faber et al. (2017). One im-           ing Neural Networks (MPNN) framework. For simplicity
portant goal of this line of research is to produce a model          we describe MPNNs which operate on undirected graphs
which can achieve chemical accuracy with respect to the              G with node features xv and edge features evw . It is triv-
   1
     By comparison, the inference time of the neural networks dis-   ial to extend the formalism to directed multigraphs. The
cussed in this work is 300k times faster.                            forward pass has two phases, a message passing phase and
                                                                     a readout phase. The message passing phase runs for T

## Page 3

Neural Message Passing for Quantum Chemistry

time steps and is defined in terms of message functions Mt         Recurrent Unit introduced in Cho et al. (2014). This work
and vertex update functions Ut . During the message pass-          used weight tying, so the same update function is used at
ing phase, hidden states htv at each node in the graph are         each time step t. Finally,
updated based on messages mt+1  v  according to                                   X                               
                                                                            R=         σ i(h(Tv
                                                                                                )
                                                                                                  , h0
                                                                                                     v )    j(h(T )
                                                                                                               v    )    (4)
                                                                                   v∈V
                         X
             mt+1
              v   =              Mt (htv , htw , evw )      (1)    where i and j are neural networks, and        denotes element-
                       w∈N (v)                                     wise multiplication.
              ht+1
               v   = Ut (htv , mt+1
                                v )                         (2)    Interaction Networks, Battaglia et al. (2016)

where in the sum, N (v) denotes the neighbors of v in graph        This work considered both the case where there is a tar-
G. The readout phase computes a feature vector for the             get at each node in the graph, and where there is a graph
whole graph using some readout function R according to             level target. It also considered the case where there are
                                                                   node level effects applied at each time step, in such a
                   ŷ = R({hTv | v ∈ G}).                   (3)    case the update function takes as input the concatenation
                                                                   (hv , xv , mv ) where xv is an external vector representing
The message functions Mt , vertex update functions Ut , and        some outside influence on the vertex v. The message func-
readout function R are all learned differentiable functions.       tion M (hv , hw , evw ) is a neural network which takes the
R operates on the set of node states and must be invariant to      concatenation (hv , hw , evw ). The vertex update function
permutations of the node states in order for the MPNN to be        U (hv , xv , mv ) is a neural network which takes as input
invariant to graph isomorphism. In what follows, we define         the concatenation (hv , xv , mv ). Finally,Pin the case where
previous models in the literature by specifying the message        there is a graph level output, R = f (        hTv ) where f is
function Mt , vertex update function Ut , and readout func-                                                  v∈G
tion R used. Note one could also learn edge features in            a neural network which takes the sum of the final hidden
an MPNN by introducing hidden states for all edges in the          states hTv . Note the original work only defined the model
graph htevw and updating them analogously to equations 1           for T = 1.
and 2. Of the existing MPNNs, only Kearnes et al. (2016)           Molecular Graph Convolutions, Kearnes et al. (2016)
has used this idea.
                                                                   This work deviates slightly from other MPNNs in
Convolutional Networks for Learning Molecular Fin-                 that it introduces edge representations etvw which
gerprints, Duvenaud et al. (2015)                                  are updated during the message passing phase.
The message function used is M (hv , hw , evw ) =                  The message function used for node messages is
(hw , evw ) where (., .) denotes concatenation. The vertex         M (htv , htw , etvw ) = etvw . The vertex update function
update function used is Ut (htv , mt+1
                                               deg(v) t+1
                                                     mv ),         is Ut (htv , mt+1v )   = α(W1 (α(W0 htv ), mt+1  v )) where
                                   v ) = σ(Ht
where σ is the sigmoid function, deg(v) is the degree of           (., .) denotes concatenation, α is the ReLU activation
vertex v and HtN is a learned matrix for each time step t          and W1 , W0 are learned weight matrices. The edge
and vertex degree N . R has skip connections to all previous       state update is defined by et+1vw     = Ut0 (etvw , htv , htw ) =
                                                                   α(W4 (α(W2 , etvw ), α(W3 (htv , htw )))) where the Wi are
                                                          !
               t                                        t
                                       P
hidden states hv and is equal to f       softmax(Wt hv ) ,         also learned weight matrices.
                                           v,t
where f is a neural network and Wt are learned readout             Deep Tensor Neural Networks, Schütt et al. (2017)
matrices, one for each time step t. This message pass-             The message from w to v is computed by
ing scheme may be problematic
                            P t Psince the resulting mes-
                                                                     Mt = tanh W f c ((W cf htw + b1 )       (W df evw + b2 ))
                                                                                                                                 
sage vector is mt+1v   =  (   hw , evw ) , which separately
sums over connected nodes and connected edges. It fol-
                                                                   where W f c , W cf , W df are matrices and b1 , b2 are bias
lows that the message passing implemented in Duvenaud
                                                                   vectors. The update function used is Ut (htv , mt+1v ) =
et al. (2015) is unable to identify correlations between edge
                                                                   htv + mt+1
                                                                           v . The readout function passes each node inde-
states and node states.
                                                                   pendently through a single hidden layer neural network and
Gated Graph Neural Networks (GG-NN), Li et al.                     sums the outputs, in particular
(2016)                                                                                       X
                                                                                        R=       NN(hTv ).
The message function used is Mt (htv , htw , evw ) = Aevw htw ,                                 v
where Aevw is a learned matrix, one for each edge label e
(the model assumes discrete edge types). The update func-          Laplacian Based Methods, Bruna et al. (2013); Deffer-
tion is Ut = GRU(htv , mt+1
                          v ), where GRU is the Gated              rard et al. (2016); Kipf & Welling (2016)

## Page 4

Neural Message Passing for Quantum Chemistry

These methods generalize the notion of the convolution op-      up to 8 hours. Empirical potentials have been developed,
eration typically applied to image datasets to an operation     such as the Stillinger-Weber potential (Stillinger & Weber,
that operates on an arbitrary graph G with a real valued ad-    1985), that are fast and accurate but must be created from
jacency matrix A. The operations defined in Bruna et al.        scratch, from first principles, for every new composition of
(2013); Defferrard et al. (2016) result in message functions    atoms.
of the form Mt (htv , htw ) = Cvwt
                                    htw , where the matrices
  t                                                             Hu et al. (2003) used neural networks to approximate a par-
Cvw are parameterized by the eigenvectors of the graph
                                                                ticularly troublesome term in DFT called the exchange cor-
laplacian L, and the learned parameters of the model. The
                                                                relation potential to improve the accuracy of DFT. How-
vertex update function used is Ut (htv , mt+1
                                           v ) = σ(mv )
                                                        t+1
                                                                ever, their method fails to improve upon the efficiency of
where σ is some pointwise non-linearity (such as ReLU).
                                                                DFT and relies on a large set of ad hoc atomic descriptors.
The Kipf & Welling (2016) model results in a mes-
                                                                Two more recent approaches by Behler & Parrinello (2007)
sage function Mt (htv , htw ) = cvw htw where cvw =
                  −1/2                                          and Rupp et al. (2012) attempt to approximate solutions
(deg(v)deg(w))         Avw . The vertex update function is      to quantum mechanics directly without appealing to DFT.
Uvt (htv , mt+1              t t+1
            v ) = ReLU(W mv ). For the exact expres-            In the first case single-hidden-layer neural networks were
                t
sions for the Cvw and the derivation of the reformulation of    used to approximate the energy and forces for configura-
these models as MPNNs, see the supplementary material.          tions of a Silicon melt with the goal of speeding up molec-
                                                                ular dynamics simulations. The second paper used Ker-
2.1. Moving Forward                                             nel Ridge Regression (KRR) to infer atomization energies
Given how many instances of MPNNs have appeared in the          over a wide range of molecules. In both cases hand en-
literature, we should focus on pushing this general fam-        gineered features were used (symmetry functions and the
ily as far as possible in a specific application of substan-    Coulomb matrix, respectively) that built physical symme-
tial practical importance. This way we can determine the        tries into the input representation. Subsequent papers have
most crucial implementation details and potentially reach       replaced KRR by a neural network.
the limits of these models to guide us towards future mod-      Both of these lines of research used hand engineered fea-
eling improvements.                                             tures that have intrinsic limitations. The work of Behler &
One downside of all of these approaches is computation          Parrinello (2007) used a representation that was manifestly
time. Recent work has adapted the GG-NN architecture to         invariant to graph isomorphism, but has difficulty when ap-
larger graphs by passing messages on only subsets of the        plied to systems with more than three species of atoms and
graph at each time step (Marino et al., 2016). In this work     fails to generalize to novel compositions. The represen-
we also present a MPNN modification that can improve the        tation used in Rupp et al. (2012) is not invariant to graph
computational costs.                                            isomorphism. Instead, this invariance must be learned by
                                                                the downstream model through dataset augmentation.

3. Related Work                                                 In addition to the eight MPNNs discussed in Section 2 there
                                                                have been a number of other approaches to machine learn-
Although in principle quantum mechanics lets us compute         ing on graphical data which take advantage of the symme-
the properties of molecules, the laws of physics lead to        tries in a number of ways. One such family of approaches
equations that are far too difficult to solve exactly. There-   define a preprocessing step which constructs a canonical
fore scientists have developed a hierarchy of approxima-        graph representation which can then be fed into into a stan-
tions to quantum mechanics with varying tradeoffs of speed      dard classifier. Examples in this family include Niepert
and accuracy, such as Density Functional Theory (DFT)           et al. (2016) and Rupp et al. (2012). Finally Scarselli et al.
with a variety of functionals (Becke, 1993; Hohenberg &         (2009) define a message passing process on graphs which
Kohn, 1964), the GW approximation (Hedin, 1965), and            is run until convergence, instead of for a finite number of
Quantum Monte-Carlo (Ceperley & Alder, 1986). Despite           time steps as in MPNNs.
being widely used, DFT is simultaneously still too slow to
be applied to large systems (scaling as O(Ne3 ) where Ne is
the number of electrons) and exhibits systematic as well as
                                                                4. QM9 Dataset
random errors relative to exact solutions to Schrödinger’s     To investigate the success of MPNNs on predicting chem-
equation. For example, to run the DFT calculation on a sin-     ical properties, we use the publicly available QM9 dataset
gle 9 heavy atom molecule in QM9 takes around an hour           (Ramakrishnan et al., 2014). Molecules in the dataset con-
on a single core of a Xeon E5-2660 (2.2 GHz) using a ver-       sist of Hydrogen (H), Carbon (C), Oxygen (O), Nitrogen
sion of Gaussian G09 (ES64L-G09RevD.01) (Bing et al.,           (N), and Flourine (F) atoms and contain up to 9 heavy (non
2017). For a 17 heavy atom molecule, computation time is        Hydrogen) atoms. In all, this results in about 134k drug-

## Page 5

Neural Message Passing for Quantum Chemistry

like organic molecules that span a wide range of chemistry.     chemical graphs we treat the graph as directed, where each
For each molecule DFT is used to find a reasonable low          original edge becomes both an incoming and outgoing edge
energy structure and hence atom “positions” are available.      with the same label. Note there is nothing special about the
Additionally a wide range of interesting and fundamental        direction of the edge, it is only relevant for parameter tying.
chemical properties are computed. Given how fundamen-           Treating undirected graphs as directed means that the size
tal some of the QM9 properties are, it is hard to believe       of the message channel is 2d instead of d.
success on more challenging chemical tasks will be possi-
                                                                The input to our MPNN model is a set of feature vectors
ble if we can’t make accurate statistical predictions for the
                                                                for the nodes of the graph, xv , and an adjacency matrix A
properties computed in QM9.
                                                                with vector valued entries to indicate different bonds in the
We can group the different properties we try to predict into    molecule as well as pairwise spatial distance between two
four broad categories. First, we have four properties re-       atoms. We experimented as well with the message func-
lated to how tightly bound together the atoms in a molecule     tion used in the GG-NN family, which assumes discrete
are. These measure the energy required to break up the          edge labels, in which case the matrix A has entries in a dis-
molecule at different temperatures and pressures. These         crete alphabet of size k. The initial hidden states h0v are set
include the atomization energy at 0K, U0 (eV), atomiza-         to be the atom input feature vectors xv and are padded up
tion energy at room temperature, U (eV), enthalpy of at-        to some larger dimension d. All of our experiments used
omization at room temperature, H (eV), and free energy of       weight tying at each time step t, and a GRU (Cho et al.,
atomization, G (eV).                                            2014) for the update function as in the GG-NN family.
Next there are properties related to fundamental vibrations
of the molecule, including the highest fundamental vibra-       5.1. Message Functions
tional frequency ω1 (cm−1 ) and the zero point vibrational      Matrix Multiplication: We started with the message func-
energy (ZPVE) (eV).                                             tion used in GG-NN which is defined by the equation
Additionally, there are a number of properties that concern     M (hv , hw , evw ) = Aevw hw .
the states of the electrons in the molecule. They include       Edge Network: To allow vector valued edge features
the energy of the electron in the highest occupied molecu-      we propose the message function M (hv , hw , evw ) =
lar orbital (HOMO) εHOMO (eV), the energy of the lowest         A(evw )hw where A(evw ) is a neural network which maps
unoccupied molecular orbital (LUMO) εLUMO (eV), and the         the edge vector evw to a d × d matrix.
electron energy gap (∆ε (eV)). The electron energy gap is
simply the difference εHOMO − εLUMO .                           Pair Message: One property that the matrix multiplication
                                                                rule has is that the message from node w to node v is a
Finally, there are several measures of the spatial distribu-    function only of the hidden state hw and the edge evw . In
tion of electrons in the molecule. These include the elec-      particular, it does not depend on the hidden state htv . In
tronic spatial extent hR2 i (Bohr2 ), the norm of the dipole    theory, a network may be able to use the message channel
moment µ (Debye), and the norm of static polarizability α       more efficiently if the node messages are allowed to de-
(Bohr3 ). For a more detailed description of these proper-      pend on both the source and destination node. Thus we
ties, see the supplementary material.                           also tried using a variant on the message function as de-
                                                                scribed in (Battaglia et al., 2016). Here the message from
5. MPNN Variants                                                w to v along edge e is mwv = f (htw , htv , evw ) where f is
                                                                a neural network.
We began our exploration of MPNNs around the GG-NN
model which we believe to be a strong baseline. We fo-          When we apply the above message functions to directed
cused on trying different message functions, output func-       graphs, there are two separate functions used, M in and an
tions, finding the appropriate input representation, and        M out . Which function is applied to a particular edge evw
properly tuning hyperparameters.                                depends on the direction of that edge.

For the rest of the paper we use d to denote the dimension      5.2. Virtual Graph Elements
of the internal hidden representation of each node in the
graph, and n to denote the number of nodes in the graph.        We explored two different ways to change how the mes-
Our implementation of MPNNs in general operates on di-          sages are passed throughout the model. The simplest mod-
rected graphs with a separate message channel for incom-        ification involves adding a separate “virtual” edge type for
ing and outgoing edges, in which case the incoming mes-         pairs of nodes that are not connected. This can be imple-
sage mv is the concatenation of min        out
                                  v and mv , this was also
                                                                mented as a data preprocessing step and allows information
used in Li et al. (2016). When we apply this to undirected      to travel long distances during the propagation phase.

## Page 6

Neural Message Passing for Quantum Chemistry

We also experimented with using a latent “master” node,
                                                                                          Table 1. Atom Features
which is connected to every input node in the graph with
a special edge type. The master node serves as a global                 Feature                    Description
scratch space that each node both reads from and writes to
in every step of message passing. We allow the master node              Atom type                  H, C, N, O, F (one-hot)
to have a separate node dimension dmaster , as well as sep-             Atomic number              Number of protons (integer)
arate weights for the internal update function (in our case             Acceptor                   Accepts electrons (binary)
a GRU). This allows information to travel long distances                Donor                      Donates electrons (binary)
during the propagation phase. It also, in theory, allows ad-            Aromatic                   In an aromatic system (binary)
ditional model capacity (e.g. large values of dmaster ) with-           Hybridization              sp, sp2, sp3 (one-hot or null)
out a substantial hit in performance, as the complexity of              Number of Hydrogens        (integer)
the master node model is O(|E|d2 + nd2master ).

                                                                       overall time complexity is O n2 d2 /k , with some addi-
                                                                                                             
5.3. Readout Functions
                                                                       tional overhead due to the mixing network. For k = 8,
We experimented with two readout functions. First is the               n = 9 and d = 200 we see a factor of 2 speedup in infer-
readout function used in GG-NN, which is defined by equa-              ence time over a k = 1, n = 9, and d = 200 architecture.
tion 4. Second is a set2set model from Vinyals et al. (2015).          This variation would be most useful for larger molecules,
The set2set model is specifically designed to operate on sets          for instance molecules from GDB-17 (Ruddigkeit et al.,
and should have more expressive power than simply sum-                 2012).
ming the final node states. This model first applies a linear
projection to each tuple (hTv , xv ) and then takes as input
the set of projected tuples T = {(hTv , xv )}. Then, after M           6. Input Representation
steps of computation, the set2set model produces a graph               There are a number of features available for each atom in
level embedding qt∗ which is invariant to the order of the of          a molecule which capture both properties of the electrons
the tuples T . We feed this embedding qt∗ through a neural             in the atom as well as the bonds that the atom participates
network to produce the output.                                         in. For a list of all of the features see table 1. We experi-
                                                                       mented with making the hydrogen atoms explicit nodes in
5.4. Multiple Towers                                                   the graph (as opposed to simply including the count as a
                                                                       node feature), in which case graphs have up to 29 nodes.
One issue with MPNNs is scalability. In particular, a sin-
                                                                       Note that having larger graphs significantly slows training
gle step of the message passing phase for a dense graph
                                                                       time, in this case by a factor of roughly 10. For the adja-
requires O(n2 d2 ) floating point multiplications. As n or d
                                                                       cency matrix there are three edge representations used de-
get large this can be computationally expensive. To address
                                                                       pending on the model.
this issue we break the d dimensional node embeddings htv
into k different d/k dimensional embeddings ht,k          v and run    Chemical Graph: In the abscence of distance information,
a propagation step on each of the k copies separately to get           adjacency matrix entries are discrete bond types: single,
temporary embeddings {h̃vt+1,k , v ∈ G}, using separate                double, triple, or aromatic.
message and update functions for each copy. The k tem-
                                                                       Distance bins: The matrix multiply message function as-
porary embeddings of each node are then mixed together
                                                                       sumes discrete edge types, so to include distance informa-
according to the equation
                                                                       tion we bin bond distances into 10 bins, the bins are ob-
                                                                       tained by uniformly partitioning the interval [2, 6] into 8
                                                             
      ht,1   t,2          t,k
                                = g h̃t,1   t,2           t,k
                              
        v , hv , . . . , hv           v , h̃v , . . . , h̃v      (5)
                                                                       bins, followed by adding a bin [0, 2] and [6, ∞]. These
                                                                       bins were hand chosen by looking at a histogram of all dis-
where g denotes a neural network and (x, y, . . .) denotes
                                                                       tances. The adjacency matrix then has entries in an alpha-
concatenation, with g shared across all nodes in the graph.
                                                                       bet of size 14, indicating bond type for bonded atoms and
This mixing preserves the invariance to permutations of
                                                                       distance bin for atoms that are not bonded. We found the
the nodes, while allowing the different copies of the graph
                                                                       distance for bonded atoms to be almost completely deter-
to communicate with each other during the propagation
                                                                       mined by bond type.
phase. This can be advantageous in that it allows larger
hidden states for the same number of parameters, which                 Raw distance feature: When using a message function
yields a computational speedup in practice. For exam-                  which operates on vector valued edges, the entries of the
ple, when the message function is matrix multiplication                adjacency matrix are then 5 dimensional, where the first di-
(as in GG-NN) a propagation step of a single copy takes               mension indicates the euclidean distance between the pair
O n2 (d/k)2 time, and there are k copies, therefore the                of atoms, and the remaining four are a one-hot encoding of

## Page 7

Neural Message Passing for Quantum Chemistry

the bond type.                                                    In table 2 we compare the performance of our best MPNN
                                                                  variant (denoted with enn-s2s) and the corresponding en-
7. Training                                                       semble (denoted with enn-s2s-ens5) with the previous state
                                                                  of the art on this dataset as reported in Faber et al. (2017).
Each model and target combination was trained using a uni-        For clarity the error ratios of the best non-ensemble mod-
form random hyper parameter search with 50 trials. T was          els are shown in bold. This previous work performed
constrained to be in the range 3 ≤ T ≤ 8 (in practice, any        a comparison study of several existing ML models for
T ≥ 3 works). The number of set2set computations M                QM9 and we have taken care to use the same train, val-
was chosen from the range 1 ≤ M ≤ 12. All models were             idation, and test split. These baselines include 5 differ-
trained using SGD with the ADAM optimizer (Kingma &               ent hand engineered molecular representations, which then
Ba (2014)), with batch size 20 for 3 million steps ( 540          get fed through a standard, off-the-shelf classifier. These
epochs). The initial learning rate was chosen uniformly be-       input representations include the Coulomb Matrix (CM,
tween 1e−5 and 5e−4 . We used a linear learning rate decay        Rupp et al. (2012)), Bag of Bonds (BoB, Hansen et al.
that began between 10% and 90% of the way through train-          (2015)), Bonds Angles, Machine Learning (BAML, Huang
ing and the initial learning rate l decayed to a final learning   & von Lilienfeld (2016)), Extended Connectivity Finger-
rate l ∗ F , using a decay factor F in the range [.01, 1].        prints (ECPF4, Rogers & Hahn (2010)), and “Projected
                                                                  Histograms” (HDAD, Faber et al. (2017)) representations.
The QM-9 dataset has 130462 molecules in it. We ran-
                                                                  In addition to these hand engineered features we include
domly chose 10000 samples for validation, 10000 samples
                                                                  two existing baseline MPNNs, the Molecular Graph Con-
for testing, and used the rest for training. We use the vali-
                                                                  volutions model (GC) from Kearnes et al. (2016), and the
dation set to do early stopping and model selection and we
                                                                  original GG-NN model Li et al. (2016) trained with dis-
report scores on the test set. All targets were normalized
                                                                  tance bins. Overall, our new MPNN achieves chemical ac-
to have mean 0 and variance 1. We minimize the mean
                                                                  curacy on 11 out of 13 targets and state of the art on all 13
squared error between the model output and the target, al-
                                                                  targets.
though we evaluate mean absolute error.
                                                                  Training Without Spatial Information: We also experi-
8. Results                                                        mented in the setting where spatial information is not in-
                                                                  cluded in the input. In general, we find that augmenting the
In all of our tables we report the ratio of the mean ab-          MPNN with some means of capturing long range interac-
solute error (MAE) of our models with the provided esti-          tions between nodes in the graph greatly improves perfor-
mate of chemical accuracy for that target. Thus any model         mance in this setting. To demonstrate this we performed 4
with error ratio less than 1 has achieved chemical accu-          experiments, one where we train the GG-NN model on the
racy for that target. In the supplementary material we list       sparse graph, one where we add virtual edges, one where
the chemical accuracy estimates for each target, these are        we add a master node, and one where we change the graph
the same estimates that were given in Faber et al. (2017).        level output to a set2set output. The error ratios averaged
In this way, the MAE of our models can be calculated as           across the 13 targets are shown in table 3. Overall, these
(Error Ratio) × (Chemical Accuracy). Note, unless other-          three modifications help on all 13 targets, and the Set2Set
wise indicated, all tables display result of models trained       output achieves chemical accuracy on 5 out of 13 targets.
individually on each target (as opposed to training one           For more details, consult the supplementary material. The
model to predict all 13).                                         experiments shown tables 3 and 4 were run with a partial
                                                                  charge feature as a node input. This feature is an output of
We performed numerous experiments in order to find the
                                                                  the DFT calculation and thus could not be used in an ap-
best possible MPNN on this dataset as well as the proper
                                                                  plied setting. The state of art numbers we report in table 2
input representation. In our experiments, we found that in-
                                                                  do not use this feature.
cluding the complete edge feature vector (bond type, spatial
distance) and treating hydrogen atoms as explicit nodes in        Towers: Our original intent in developing the towers vari-
the graph to be very important for a number of targets. We        ant was to improve training time, as well as to allow the
also found that training one model per target consistently        model to be trained on larger graphs. However, we also
outperformed jointly training on all 13 targets. In some          found some evidence that the multi-tower structure im-
cases the improvement was up to 40%. Our best MPNN                proves generalization performance. In table 4 we com-
variant used the edge network message function, set2set           pare GG-NN + towers + set2set output vs a baseline GG-
output, and operated on graphs with explicit hydrogens. We        NN + set2set output when distance bins are used. We do
were able to further improve performance on the test set by       this comparison in both the joint training regime and when
ensembling the predictions of the five models with lowest         training one model per target. The towers model outper-
validation error.                                                 forms the baseline model on 12 out of 13 targets in both

## Page 8

Neural Message Passing for Quantum Chemistry


              Table 2. Comparison of Previous Approaches (left) with MPNN baselines (middle) and our methods (right)
        Target      BAML       BOB      CM      ECFP4        HDAD    GC      GG-NN      DTNN      enn-s2s    enn-s2s-ens5
        mu          4.34       4.23     4.49    4.82         3.34    0.70    1.22       -         0.30       0.20
        alpha       3.01       2.98     4.33    34.54        1.75    2.27    1.55       -         0.92       0.68
        HOMO        2.20       2.20     3.09    2.89         1.54    1.18    1.17       -         0.99       0.74
        LUMO        2.76       2.74     4.26    3.10         1.96    1.10    1.08       -         0.87       0.65
        gap         3.28       3.41     5.32    3.86         2.49    1.78    1.70       -         1.60       1.23
        R2          3.25       0.80     2.83    90.68        1.35    4.73    3.99       -         0.15       0.14
        ZPVE        3.31       3.40     4.80    241.58       1.91    9.75    2.52       -         1.27       1.10
        U0          1.21       1.43     2.98    85.01        0.58    3.02    0.83       -         0.45       0.33
        U           1.22       1.44     2.99    85.59        0.59    3.16    0.86       -         0.45       0.34
        H           1.22       1.44     2.99    86.21        0.59    3.19    0.81       -         0.39       0.30
        G           1.20       1.42     2.97    78.36        0.59    2.95    0.78       .842      0.44       0.34
        Cv          1.64       1.83     2.36    30.29        0.88    1.45    1.19       -         0.80       0.62
        Omega       0.27       0.35     1.32    1.47         0.34    0.32    0.53       -         0.19       0.15
        Average     2.17       2.08     3.37    53.97        1.35    2.59    1.36       -         0.68       0.52


                                                                     designed to benefit from using pair messages. Also, when
       Table 3. Models Trained Without Spatial Information
                                                                     trained jointly on the 13 targets the edge network function
       Model                      Average Error Ratio
                                                                     outperforms pair message on 11 out of 13 targets, and has
       GG-NN                      3.47
                                                                     an average error ratio of 1.53 compared to 3.98 for pair
       GG-NN + Virtual Edge       2.90
                                                                     message. Given the difficulties with training this function
       GG-NN + Master Node        2.62
                                                                     we did not pursue it further. For performance on smaller
       GG-NN + set2set            2.57
                                                                     sized training sets, consult the supplementary material.


   Table 4. Towers vs Vanilla GG-NN (no explicit hydrogen)           9. Conclusions and Future Work
 Model                                Average Error Ratio
                                                                     Our results show that MPNNs with the appropriate mes-
 GG-NN + joint training               1.92
                                                                     sage, update, and output functions have a useful induc-
 towers8 + joint training             1.75
                                                                     tive bias for predicting molecular properties, outperforming
 GG-NN + individual training          1.53
                                                                     several strong baselines and eliminating the need for com-
 towers8 + individual training        1.37
                                                                     plicated feature engineering. Moreover, our results also re-
                                                                     veal the importance of allowing long range interactions be-
                                                                     tween nodes in the graph with either the master node or the
individual and joint target training. We believe the benefit         set2set output. The towers variation makes these models
of towers is that it resembles training an ensemble of mod-          more scalable, but additional improvements will be needed
els. Unfortunately, our attempts so far at combining the             to scale to much larger graphs.
towers and edge network message function have failed to
further improve performance, possibly because the combi-             An important future direction is to design MPNNs that can
nation makes training more difficult. Further training de-           generalize effectively to larger graphs than those appear-
tails, and error ratios on all targets can be found in the sup-      ing in the training set or at least work with benchmarks
plementary material.                                                 designed to expose issues with generalization across graph
                                                                     sizes. Generalizing to larger molecule sizes seems partic-
Additional Experiments: In preliminary experiments, we               ularly challenging when using spatial information. First of
tried disabling weight tying across different time steps.            all, the pairwise distance distribution depends heavily on
However, we found that the most effective way to increase            the number of atoms. Second, our most successful ways
performance was to tie the weights and use a larger hidden           of using spatial information create a fully connected graph
dimension d. We also early on found the pair message func-           where the number of incoming messages also depends on
tion to perform worse than the edge network function. This           the number of nodes. To address the second issue, we be-
included a toy pathfinding problem which was originally              lieve that adding an attention mechanism over the incom-
   2
    As reported in Schütt et al. (2017). The model was trained      ing message vectors could be an interesting direction to ex-
on a different train/test split with 100k training samples vs 110k   plore.
used in our experiments.

## Page 9

Neural Message Passing for Quantum Chemistry

Acknowledgements                                                Lilienfeld, O. Anatole. Fast machine learning mod-
                                                                els of electronic and energetic properties consistently
We would like to thank Lukasz Kaiser, Geoffrey Irving,          reach approximation errors better than dft accuracy.
Alex Graves, and Yujia Li for helpful discussions. Thank        https://arxiv.org/abs/1702.05532, 2017.
you to Adrian Roitberg for pointing out an issue with the
use of partial charges in an earlier version of this paper.   Hansen, Katja, Biegler, Franziska, Ramakrishnan, Raghu-
                                                                nathan, Pronobis, Wiktor, von Lilienfeld, O. Anatole,
References                                                      Mller, Klaus-Robert, and Tkatchenko, Alexandre. Ma-
                                                                chine learning predictions of molecular properties: Ac-
Battaglia, Peter, Pascanu, Razvan, Lai, Matthew, Rezende,       curate many-body potentials and nonlocality in chem-
  Danilo Jimenez, and Kavukcuoglu, Koray. Interac-              ical space. The journal of physical chemistry let-
  tion networks for learning about objects, relations and       ters, 6(12):2326–2331, 2015. doi: 10.1021/acs.jpclett.
  physics. In Advances in Neural Information Processing         5b00831. URL http://dx.doi.org/10.1021/
  Systems, pp. 4502–4510, 2016.                                 acs.jpclett.5b00831.
Becke, Axel D. Density-functional thermochemistry. iii.
  the role of exact exchange. The Journal of Chemi-           Hedin, Lars. New method for calculating the one-particle
  cal Physics, 98(7):5648–5652, 1993. doi: 10.1063/1.           green’s function with application to the electron-gas
  464913. URL http://dx.doi.org/10.1063/1.                      problem. Phys. Rev., 139:A796–A823, Aug 1965. doi:
  464913.                                                       10.1103/PhysRev.139.A796. URL http://link.
                                                                aps.org/doi/10.1103/PhysRev.139.A796.
Behler, Jörg and Parrinello, Michele.          General-
  ized neural-network representation of high-dimensional      Hinton, Geoffrey, Deng, Li, Yu, Dong, Dahl, George E.,
  potential-energy surfaces.     Phys. Rev. Lett., 98:          Mohamed, Abdel-rahman, Jaitly, Navdeep, Senior, An-
  146401, Apr 2007. doi: 10.1103/PhysRevLett.98.                drew, Vanhoucke, Vincent, Nguyen, Patrick, Sainath,
  146401. URL http://link.aps.org/doi/10.                       Tara N, et al. Deep neural networks for acoustic mod-
  1103/PhysRevLett.98.146401.                                   eling in speech recognition: The shared views of four
                                                                research groups. IEEE Signal Processing Magazine, 29
Bing, Huang, von Lillenfeld, O. Anatole, and Bakowies,          (6):82–97, 2012.
  Dirk. personal communication, 2017.
                                                              Hohenberg, P. and Kohn, W. Inhomogeneous electron gas.
Bruna, Joan, Zaremba, Wojciech, Szlam, Arthur, and Le-
                                                                Phys. Rev., 136:B864–B871, Nov 1964. doi: 10.1103/
  Cun, Yann. Spectral networks and locally connected net-
                                                                PhysRev.136.B864. URL http://link.aps.org/
  works on graphs. arXiv preprint arXiv:1312.6203, 2013.
                                                                doi/10.1103/PhysRev.136.B864.
Ceperley, David and Alder, B. Quantum monte carlo. Sci-
  ence, 231, 1986.                                            Hu, LiHong, Wang, XiuJun, Wong, LaiHo, and Chen,
                                                                GuanHua. Combined first-principles calculation and
Cho, Kyunghyun, Van Merriënboer, Bart, Bahdanau,               neural-network correction approach for heat of forma-
  Dzmitry, and Bengio, Yoshua. On the properties of neu-        tion. The Journal of Chemical Physics, 119(22):11501–
  ral machine translation: Encoder-decoder approaches.          11507, 2003.
  arXiv preprint arXiv:1409.1259, 2014.
                                                              Huang, Bing and von Lilienfeld, O. Anatole. Commu-
Defferrard, Michaël, Bresson, Xavier, and Vandergheynst,
                                                                nication: Understanding molecular representations in
  Pierre. Convolutional neural networks on graphs with
                                                                machine learning: The role of uniqueness and target
  fast localized spectral filtering. In Advances in Neural
                                                                similarity. The Journal of Chemical Physics, 145(16):
  Information Processing Systems, pp. 3837–3845, 2016.
                                                                161102, 2016. doi: 10.1063/1.4964627. URL http:
Duvenaud, David K, Maclaurin, Dougal, Iparraguirre,             //dx.doi.org/10.1063/1.4964627.
  Jorge, Bombarell, Rafael, Hirzel, Timothy, Aspuru-
  Guzik, Alán, and Adams, Ryan P. Convolutional net-         Kearnes, Steven, McCloskey, Kevin, Berndl, Marc, Pande,
  works on graphs for learning molecular fingerprints. In       Vijay, and Riley, Patrick. Molecular graph convolutions:
  Advances in neural information processing systems, pp.        Moving beyond fingerprints. Journal of Computer-Aided
  2224–2232, 2015.                                              Molecular Design, 30(8):595–608, 2016.

Faber, Felix, Hutchison, Luke, Huang, Bing, Gilmer,           Kingma, Diederik and Ba, Jimmy.              Adam: A
  Justin, Schoenholz, Samuel S., Dahl, George E., Vinyals,      method for stochastic optimization.      arXiv preprint
  Oriol, Kearnes, Steven, Riley, Patrick F., and von            arXiv:1412.6980, 2014.

## Page 10

Neural Message Passing for Quantum Chemistry

Kipf, T. N. and Welling, M. Semi-Supervised Classifi-          database gdb-17. Journal of chemical information and
  cation with Graph Convolutional Networks. ArXiv e-           modeling, 52(11):2864–2875, 2012.
  prints, September 2016.
                                                             Rupp, Matthias, Tkatchenko, Alexandre haand Müller,
Krizhevsky, Alex, Sutskever, Ilya, and Hinton, Geoffrey E.     Klaus-Robert, and von Lilienfeld, O. Anatole. Fast
  Imagenet classification with deep convolutional neural       and accurate modeling of molecular atomization ener-
  networks. In Advances in neural information processing       gies with machine learning. Physical review letters, 108
  systems, pp. 1097–1105, 2012.                                (5):058301, Jan 2012. URL http://dx.doi.org/
                                                               10.1103/PhysRevLett.108.058301.
Li, Yujia, Tarlow, Daniel, Brockschmidt, Marc, and Zemel,
  Richard. Gated graph sequence neural networks. ICLR,       Scarselli, Franco, Gori, Marco, Tsoi, Ah Chung, Hagen-
  2016.                                                        buchner, Markus, and Monfardini, Gabriele. The graph
                                                               neural network model. IEEE Transactions on Neural
Lusci, Alessandro, Pollastri, Gianluca, and Baldi, Pierre.
                                                               Networks, 20(1):61–80, 2009.
  Deep architectures and deep learning in chemoinformat-
  ics: the prediction of aqueous solubility for drug-like    Schoenholz, Samuel S., Cubuk, Ekin D., Sussman,
  molecules. Journal of chemical information and mod-          Daniel M, Kaxiras, Efthimios, and Liu, Andrea J. A
  eling, 53(7):1563–1575, 2013.                                structural approach to relaxation in glassy liquids. Na-
                                                               ture Physics, 2016.
Marino, Kenneth, Salakhutdinov, Ruslan, and Gupta, Ab-
 hinav. The more you know: Using knowledge graphs for        Schütt, Kristof T, Arbabzadah, Farhad, Chmiela, Stefan,
 image classification. arXiv preprint arXiv:1612.04844,        Müller, Klaus R, and Tkatchenko, Alexandre. Quantum-
 2016.                                                         chemical insights from deep tensor neural networks. Na-
                                                               ture Communications, 8, 2017.
Merkwirth, Christian and Lengauer, Thomas. Automatic
 generation of complementary descriptors with molecular      Stillinger, Frank H. and Weber, Thomas A. Computer sim-
 graph networks. Journal of chemical information and            ulation of local order in condensed phases of silicon.
 modeling, 45(5):1159–1168, 2005.                               Phys. Rev. B, 31:5262–5271, Apr 1985. doi: 10.1103/
                                                                PhysRevB.31.5262. URL http://link.aps.org/
Micheli, Alessio. Neural network for graphs: A contex-
                                                                doi/10.1103/PhysRevB.31.5262.
 tual constructive approach. IEEE Transactions on Neu-
 ral Networks, 20(3):498–511, 2009.                          Vinyals, Oriol, Bengio, Samy, and Kudlur, Manjunath.
Montavon, Grégoire, Hansen, Katja, Fazli, Siamac,             Order matters: Sequence to sequence for sets. arXiv
 Rupp, Matthias, Biegler, Franziska, Ziehe, Andreas,           preprint arXiv:1511.06391, 2015.
 Tkatchenko, Alexandre, von Lilienfeld, O. Anatole, and      Wu, Yonghui, Schuster, Mike, Chen, Zhifeng, Le, Quoc V.,
 Müller, Klaus-Robert. Learning invariant representa-        Norouzi, Mohammad, Macherey, Wolfgang, Krikun,
 tions of molecules for atomization energy prediction. In     Maxim, Cao, Yuan, Gao, Qin, Macherey, Klaus, et al.
 Advances in Neural Information Processing Systems, pp.       Google’s neural machine translation system: Bridging
 440–448, 2012.                                               the gap between human and machine translation. arXiv
Niepert, Mathias, Ahmed, Mohamed, and Kutzkov, Kon-           preprint arXiv:1609.08144, 2016.
  stantin. Learning convolutional neural networks for
  graphs. In Proceedings of the 33rd annual international
  conference on machine learning. ACM, 2016.                 10. Appendix
Ramakrishnan, Raghunathan, Dral, Pavlo O, Rupp,              10.1. Interpretation of Laplacian based models as
  Matthias, and Von Lilienfeld, O Anatole.     Quan-               MPNNs
  tum chemistry structures and properties of 134 kilo        Another family of models defined in Defferrard et al.
  molecules. Scientific data, 1, 2014.                       (2016), Bruna et al. (2013), Kipf & Welling (2016) can be
Rogers, David and Hahn, Mathew. Extended-connectivity        interpreted as MPNNs. These models generalize the notion
  fingerprints. Journal of chemical information and mod-     of convolutions a general graph G with N nodes. In the
  eling, 50(5):742–754, 2010.                                language of MPNNs, these models tend to have very simple
                                                             message functions and are typically applied to much larger
Ruddigkeit, Lars, Van Deursen, Ruud, Blum, Lorenz C,         graphs such as social network data. We closely follow the
  and Reymond, Jean-Louis. Enumeration of 166 bil-           notation defined in Bruna et al. (2013) equation (3.2). The
  lion organic small molecules in the chemical universe      model discussed in Defferrard et al. (2016) (equation 5)

## Page 11

Neural Message Passing for Quantum Chemistry

and Kipf & Welling (2016) can be viewed as special cases.                 Here Ã = A + IN where A is the real valued adjacency
Given an adjacency matrix W ∈ RN ×N we define the                         matrix for an undirected graph G. Adding the identity ma-
graph Laplacian to be L = In − D−1/2 W D−1/2 where                        trix IN Pcorresponds to adding self loops to the graph. Also
D is the diagonal degree matrix with Dii = deg(vi ). Let                  D̃ii = j Ãij denotes the degree matrix for the graph with
V denote the eigenvectors of L, ordered by eigenvalue. Let                self loops, W l ∈ RD×D is a layer-specific trainable weight
σ be a real valued nonlinearity (such as ReLU). We now                    matrix, and σ(·) denotes a real valued nonlinearity. Each
define an operation which transforms an input vector x of                 H l is a RN ×D dimensional matrix indicating the D dimen-
size N × d1 to a vector y of size N × d2 (the full model                  sional node states for the N nodes in the graph.
can defined as stacking these operations).
                                                                          In what follows, given a matrix M we use M(v) to denote
                                        !                                 the row in M indexed by v (v will always correspond to a
                  d1
                  X                                                       node in the graph G). Let L = D̃−1/2 ÃD̃−1/2 . To get the
        yj = σ          V Fi,j V T xi           (j = 1 . . . d2 )   (6)
                                                                          updated node state for node v we have
                  i=1
                                                                                          l+1
Here yj and xi are all N dimensional vectors correspond-                                      = σ L(v) H l W l
                                                                                                               
                                                                                       H(v)
ing to a scalar feature at each node. The matrices Fi,j are all                                                      !
diagonal N × N matrices and contain all of the learned pa-
                                                                                                    X
                                                                                                               l   l
                                                                                              =σ        Lvw H(w) W
rameters in the layer. We now expand equation 6 in terms                                              w
of the full N × d1 vector x and N × d2 vector y, using
v and w to index nodes in the graph G and i, j to index
the dimensions of the node states. In this way xw,i de-                                                l+1
                                                                          Relabelling the row vector H(v)  as an N dimensional col-
notes the i’th dimension of node w, and yv,j denotes the                               t+1
                                                                          umn vector hv the above equation is equivalent to
j’th dimension of node v, furthermore we use xw to de-                                                               !
note the d1 dimensional vector for node state w, and yv to                              t+1           l T
                                                                                                          X
                                                                                                                   t
denote the d2 dimensional vector for node v. Define the                                hv = σ (W )            Lvw hw            (8)
                                                                                                            w
rank 4 tensor L̃ of dimension N × N × d1 × d2 where
L̃v,w,i,j = (V Fi,j V T )v,w . We will use L̃i,j to denote the            which is equivalent to a message function
N × N dimensional matrix where (L̃i,j )v,w = L̃v,w,i,j
                                                                           Mt (htv , htw ) = Lvw htw = Ãvw (deg(v)deg(w))−1/2 htw ,
and L̃v,w to denote the d1 × d2 dimensional matrix where
(L̃v,w )i,j = L̃v,w,i,j . Writing equation 6 in this notation             and update function
we have
                                                                                      Ut (htv , mt+1       t T t+1
                                                                                                 v ) = σ((W ) m    ).

                                            !                             Note that the Lvw are all scalar valued, so this model corre-
                           d1
                           X                                              sponds to taking a certain weighted average of neighboring
               yj = σ            L̃i,j xi
                                                                          nodes at each time step.
                           i=1
                                                       
                             dX
                              1 ,N
                                                                          10.2. A More Detailed Description of the Quantum
             yv,j = σ                L̃v,w,i,j xw,i 
                                                                                Properties
                           i=1,w=1
                           N
                           X
                                                !                         First there the four atomization energies.
               yv = σ            L̃v,w xw           .
                           w=1                                              • Atomization energy at 0K U0 (eV): This is the en-
                                                                              ergy required to break up the molecule into all of its
                                                                              constituent atoms if the molecule is at absolute zero.
Relabelling yv as ht+1v   and xw as htw this last line can be in-             This calculation assumes that the molecules are held
terpreted as the message passing update in an MPNN where                      at fixed volume.
M (htv , htw ) = L̃v,w htw and U (htv , mt+1
                                         v ) = σ(mv ).
                                                       t+1
                                                                            • Atomization energy at room temperature U (eV):
10.1.1. T HE SPECIAL CASE OF K IPF AND W ELLING                               Like U0 , this is the energy required to break up the
        (2016)                                                                molecule if it is at room temperature.

Motivated as a first order approximation of the graph lapla-                • Enthalpy of atomization at room temperature H (eV):
cian methods, Kipf & Welling (2016) propose the follow-                       The enthalpy of atomization is similar in spirit to the
ing layer-wise propagation rule:                                              energy of atomization, U . However, unlike the energy
                                                                            this calculation assumes that the constituent molecules
           H l+1 = σ D̃−1/2 ÃD̃−1/2 H l W l             (7)                  are held at fixed pressure.

## Page 12

Neural Message Passing for Quantum Chemistry

  • Free energy of atomization G (eV): Once again this
                                                                        Table 5. Chemical Accuracy For Each Target
    is similar to U and H, but assumes that the system
                                                                      Target     DFT Error     Chemical Accuracy
    is held at fixed temperature and pressure during the
                                                                      mu         .1            .1
    dissociation.
                                                                      alpha      .4            .1
                                                                      HOMO       2.0           .043
Next there are properties related to fundamental vibrations           LUMO       2.6           .043
of the molecule:                                                      gap        1.2           .043
                                                                      R2         -             1.2
  • Highest fundamental vibrational frequency ω1                      ZPVE       .0097         .0012
    (cm−1 ): Every molecule has fundamental vibrational               U0         .1            .043
    modes that it can naturally oscillate at. ω1 is the mode          U          .1            .043
    that requires the most energy.                                    H          .1            .043
                                                                      G          .1            .043
  • Zero Point Vibrational Energy (ZPVE) (eV): Even
                                                                      Cv         .34           .050
    at zero temperature quantum mechanical uncertainty
                                                                      Omega      28            10.0
    implies that atoms vibrate. This is known as the
    zero point vibrational energy and can be calculated
    once the allowed vibrational modes of a molecule are
                                                                    the charge is distributed (and hence the strength of the
    known.
                                                                    field far from the molecule). This degree of anisotropy
                                                                    is in turn related to a number of material properties
Additionally, there are a number of properties that concern         (for example hydrogen bonding in water causes the
the states of the electrons in the molecule:                        dipole moment to be large which has a large effect on
                                                                    dynamics and surface tension).
  • Highest Occupied Molecular Orbital (HOMO) εHOMO
    (eV): Quantum mechanics dictates that the allowed            • Norm of the static polarizability α (Bohr3 ): α mea-
    states that electrons can occupy in a molecule are dis-        sures the extent to which a molecule can sponta-
    crete. The Pauli exclusion principle states that no two        neously incur a dipole moment in response to an ex-
    electrons may occupy the same state. At zero temper-           ternal field. This is in turn related to the degree to
    ature, therefore, electrons stack in states from lowest        which i.e. Van der Waals interactions play a role in
    energy to highest energy. HOMO is the energy of the            the dynamics of the medium.
    highest occupied electronic state.
  • Lowest Unoccupied Molecular Orbital (LUMO)                 10.3. Chemical Accuracy and DFT Error
    εLUMO (eV): Like HOMO, LUMO is the lowest en-              In Table 5 we list the mean absolute error numbers for
    ergy electronic state that is unoccupied.                  chemical accuracy. These are the numbers used to com-
  • Electron energy gap ∆ε (eV): This is the difference in     pute the error ratios of all models in the tables. The mean
    energy between LUMO and HOMO. It is the lowest             absolute errors of our models can thus be calculated as
    energy transition that can occur when an electron is       (Error Ratio) × (Chemical Accuracy). We also include
    excited from an occupied state to an unoccupied state.     some estimates of the mean absolute error for the DFT cal-
    ∆ε also dictates the longest wavelength of light that      culation to the ground truth. Both the estimates of chem-
    the molecule can absorb.                                   ical accruacy and DFT error were provided in Faber et al.
                                                               (2017).
Finally, there are several measures of the spatial distribu-
tion of electrons in the molecule:                             10.4. Additional Results
                                                               In Table 6 we compare the performance of the best archi-
  • Electronic Spatial Extent hR2 i (Bohr2 ): The elec-        tecture (edge network + set2set output) on different sized
     tronic spatial extent is the second moment of the         training sets. It is surprising how data efficient this model
                                                     2
    Rcharge2 distribution, ρ(r), or in other words hR i =      is on some targets. For example, on both R2 and Omega
       drr ρ(r).                                               our models are equal or better with 11k samples than the
                                                               best baseline is with 110k samples.
  • Norm of the dipoleR moment µ (Debye): The dipole
    moment, p(r) = dr0 p(r0 )(r − r0 ), approximates           In Table 7 we compare the performance of several mod-
    the electric field far from a molecule. The norm of        els trained without spatial information. The left 4 columns
    the dipole moment is related to how anisotropically        show the results of 4 experiments, one where we train the

## Page 13

Neural Message Passing for Quantum Chemistry


Table 6. Results from training the edge network + set2set model on different sized training sets (N denotes the number of training
samples)
                                  Target      N=11k     N=35k      N=58k    N=82k      N=110k
                                  mu          1.28      0.55       0.44     0.32       0.30
                                  alpha       2.76      1.59       1.26     1.09       0.92
                                  HOMO        2.33      1.50       1.34     1.19       0.99
                                  LUMO        2.18      1.47       1.19     1.10       0.87
                                  gap         3.53      2.34       2.07     1.84       1.60
                                  R2          0.28      0.22       0.21     0.21       0.15
                                  ZPVE        2.52      1.78       1.69     1.68       1.27
                                  U0          1.24      0.69       0.58     0.62       0.45
                                  U           1.05      0.69       0.60     0.52       0.45
                                  H           1.14      0.64       0.65     0.53       0.39
                                  G           1.23      0.62       0.64     0.49       0.44
                                  Cv          1.99      1.24       0.93     0.87       0.80
                                  Omega       0.28      0.25       0.24     0.15       0.19


GG-NN model on the sparse graph, one where we add vir-
tual edges (ve), one where we add a master node (mn), and          Table 7. Comparison of models when distance information is ex-
one where we change the graph level output to a set2set            cluded
                                                                           Target     GG-NN       ve       mn       s2s
output (s2s). In general, we find that it’s important to al-
                                                                           mu         3.94        3.76     4.02     3.81
low the model to capture long range interactions in these
                                                                           alpha      2.43        2.07     2.01     2.04
graphs.
                                                                           HOMO       1.80        1.60     1.67     1.71
In Table 8 we compare GG-NN + towers + set2set output                      LUMO       1.73        1.48     1.48     1.41
(tow8) vs a baseline GG-NN + set2set output (GG-NN)                        gap        2.48        2.33     2.23     2.26
when distance bins are used. We do this comparison in both                 R2         14.74       17.11    13.16    13.67
the joint training regime (j) and when training one model                  ZPVE       5.93        3.21     3.26     3.02
per target (i). For joint training of the baseline we used                 U0         1.98        0.89     0.90     0.72
100 trials with d = 200 as well as 200 trials where d was                  U          2.48        0.93     0.99     0.79
chosen randomly in the set {43, 73, 113, 153}, we report                   H          2.19        0.86     0.95     0.80
the minimum test error across all 300 trials. For individual               G          2.13        0.85     1.02     0.74
training of the baseline we used 100 trials where d was cho-               Cv         1.96        1.61     1.63     1.71
sen uniformly in the range [43, 200]. The towers model was                 Omega      1.28        1.05     0.78     0.78
always trained with d = 200 and k = 8, with 100 tuning                     Average    3.47        2.90     2.62     2.57
trials for joint training and 50 trials for individual training.
The towers model outperforms the baseline model on 12
out of 13 targets in both individual and joint target training.        Table 8. Towers vs Vanilla Model (no explicit hydrogen)
                                                                      Target      GG-NN-j       tow8-j    GG-NN-i      tow8-i
In Table 9 right 2 columns compare the edge network (enn)
                                                                      mu          2.73          2.47      2.16         2.23
with the pair message network (pm) in the joint training
                                                                      alpha       1.66          1.50      1.47         1.34
regime (j). The edge network consistently outperforms the
                                                                      HOMO        1.33          1.19      1.27         1.20
pair message function across most targets.
                                                                      LUMO        1.28          1.12      1.24         1.11
In Table 10 we compare our MPNNs with different input                 gap         1.73          1.55      1.78         1.68
featurizations. All models use the Set2Set output and GRU             R2          6.07          6.16      4.78         4.11
update functions. The no distance model uses the matrix               ZPVE        4.07          3.43      2.70         2.54
multiply message function, the distance models use the                U0          1.00          0.86      0.71         0.55
edge neural network message function.                                 U           1.01          0.88      0.65         0.52
                                                                      H           1.01          0.88      0.68         0.50
                                                                      G           0.99          0.85      0.66         0.50
                                                                      Cv          1.40          1.27      1.27         1.09
                                                                      Omega       0.66          0.62      0.57         0.50
                                                                      Average     1.92          1.75      1.53         1.37

## Page 14

Neural Message Passing for Quantum Chemistry




  Table 9. Pair Message vs Edge Network in joint training
               Target       pm-j      enn-j
               mu           2.10      2.24
               alpha        2.30      1.48
               HOMO         1.20      1.30
               LUMO         1.46      1.20
               gap          1.80      1.75
               R2           10.87     2.41
               ZPVE         16.53     3.85
               U0           3.16      0.92
               U            3.18      0.93
               H            3.20      0.93
               G            2.97      0.92
               Cv           2.17      1.28
               Omega        0.83      0.74
               Average      3.98      1.53




  Table 10. Performance With Different Input Information
Target     no distance     distance    dist + exp hydrogen
mu         3.81            0.95        0.30
alpha      2.04            1.18        0.92
HOMO       1.71            1.10        0.99
LUMO       1.41            1.06        0.87
gap        2.26            1.74        1.60
R2         13.67           0.57        0.15
ZPVE       3.02            2.57        1.27
U0         0.72            0.55        0.45
U          0.79            0.55        0.45
H          0.80            0.59        0.39
G          0.74            0.55        0.44
Cv         1.71            0.99        0.80
Omega      0.78            0.41        0.19
Average    2.57            0.98        0.68
