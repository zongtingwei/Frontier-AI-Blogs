# TF-Replicator: Distributed Machine Learning for Researchers

Source: https://arxiv.org/pdf/1902.00465

## Page 1

TF-R EPLICATOR : D ISTRIBUTED MACHINE LEARNING FOR RESEARCHERS


                                              Peter Buchlovsky* 1 David Budden* 1 Dominik Grewe* 1 Chris Jones* 1 John Aslanides 1 Frederic Besse 1
                                                 Andy Brock 1 Aidan Clark 1 Sergio Gómez Colmenarejo 1 Aedan Pope 1 Fabio Viola 1 Dan Belov 1


                                                                                                A BSTRACT
                                               We describe TF-Replicator, a framework for distributed machine learning designed for DeepMind researchers and
                                               implemented as an abstraction over TensorFlow. TF-Replicator simplifies writing data-parallel and model-parallel




arXiv:1902.00465v1 [cs.LG] 1 Feb 2019
                                               research code. The same models can be effortlessly deployed to different cluster architectures (i.e. one or many
                                               machines containing CPUs, GPUs or TPU accelerators) using synchronous or asynchronous training regimes. To
                                               demonstrate the generality and scalability of TF-Replicator, we implement and benchmark three very different
                                               models: (1) A ResNet-50 for ImageNet classification, (2) a SN-GAN for class-conditional ImageNet image
                                               generation, and (3) a D4PG reinforcement learning agent for continuous control. Our results show strong scalability
                                               performance without demanding any distributed systems expertise of the user. The TF-Replicator programming
                                               model will be open-sourced as part of TensorFlow 2.0 (see https://github.com/tensorflow/community/pull/25).

                                        1      I NTRODUCTION                                              The number of models not addressed by these abstractions
                                                                                                          is growing rapidly. In the original TensorFlow paper, the
                                        (Amodei & Hernandez, 2018) demonstrated that the amount           authors cited multi-loss methods and reinforcement learning
                                        of compute used for the largest machine learning training         (RL) agents as poorly suited to the parameter server-based
                                        runs has increased exponentially with a 3.5 month-doubling        model of its DistBelief predecessor (Dean et al., 2012).
                                        period since 2012 (compared to 18 months historically for         Since TensorFlow’s release, multi-loss methods have prolif-
                                        Moore’s Law). Although there have been noteworthy im-             erated, including proximal gradient TD-learning (Liu et al.,
                                        provements in the vertical scalability of machine learning        2016), multi-level optimization (Pfau & Vinyals, 2016), syn-
                                        systems (e.g. by leveraging GPUs, and recently the introduc-      thetic gradients (Jaderberg et al., 2016) and RL agents that
                                        tion of custom accelerators such as Google’s TPU (Jouppi          interact with multiple losses in increasingly complex ways
                                        et al., 2017)), researchers have been forced to scale hori-       (e.g. hierarchical RL (Vezhnevets et al., 2017)). Many
                                        zontally across massively distributed compute clusters to         popular machine learning frameworks provide low-level
                                        conduct experiments of this magnitude.                            primitives that can in principle be used to implement such
                                        Researchers faced with building a distributed system are          systems, but their usage requires a deep understanding of
                                        currently required to make a steep trade-off between sim-         distributed system architectures.
                                        plicity and generality. High-level abstractions have been         In this paper we present TF-Replicator, designed and de-
                                        developed to simplify common use-cases, e.g. the parameter        veloped in close collaboration with DeepMind researchers
                                        server model for synchronous SGD as supported by Ten-             across several machine learning disciplines. In Section 2,
                                        sorFlow’s combination of replica device setter                    we provide an overview of the low-level mechanisms and
                                        and SyncReplicasOptimizer. Horovod (Sergeev &                     common patterns for distributed TensorFlow, which are re-
                                        Del Balso, 2018) supports similar applications by spawn-          curring concepts throughout the remainder of the paper. In
                                        ing multiple data-parallel TensorFlow graphs, using MPI           Section 3 we provide an overview of TF-Replicator. Start-
                                        or NCCL all reduce implementations for efficient com-             ing with the API used to define a replica, we demonstrate
                                        munication of gradients (NVIDIA, 2017). The TensorFlow            painless generalization across different system architectures
                                        Estimator was developed to address certain models (e.g.           and devices, and show optional arguments to configure more
                                        generative adversarial networks (GANs) (Goodfellow et al.,        complex use-cases (e.g. combining data and model paral-
                                        2014)) in a device-agnostic manner, but deny researchers          lelism). Section 4 provides an overview of TF-Replicator’s
                                        the freedom of naturally defining their own run loops.            implementation details. The remainder of the paper demon-
                                          1
                                            DeepMind, London, UK. Correspondence to: David Budden         strates how TF-Replicator can be applied to achieve com-
                                        <budden@google.com>.                                              pelling, scalable performance for various machine learning
                                        *
                                                                                                          models in both GPU and TPU clusters.
                                            Denotes equal contribution

## Page 2

TF-Replicator: Distributed machine learning for researchers

2     T ENSOR F LOW                                                  job:coordinator        job:worker       job:worker         job:ps

                                                                      C        M               W         C          M            W
We start with a brief description of the underlying frame-
work. TensorFlow is a computation-graph based machine
                                                                     W       params          model       W        model         params
learning framework, wherein a user builds a graph consist-
ing of tensors, representing multidimensional arrays of data;
and operations (ops), which consume and produce tensors.                              (a)                                 (b)
A user can request to see the value of a tensor, entailing the
                                                                  Figure 1. Replication patterns for data parallelism in distributed
execution of any ancestor operations.
                                                                  TensorFlow: (a) in-graph replication, and (b) between-graph repli-
                                                                  cation. C = client, M = master service, W = worker service.
2.1    Distributed TensorFlow
Each machine in a distributed TensorFlow cluster launches         2.2     Graph Replicas
a TensorFlow server, communicating over gRPC. The server
exports two RPC services: the master, which coordinates           TensorFlow provides a versatile platform for distributed
and provides access to a set of distributed machines; and the     computing with a high degree of freedom, but little abstrac-
worker, responsible for executing subgraphs using its local       tion. To capture common use cases, we shall use the key
devices. On one or more machines, a client binary (usually        concept of a replica: a computation designed to be run
a Python script) defines a TensorFlow graph. Subgraphs            in parallel across many devices (e.g. one step of SGD),
are dispatched by the master to the workers for execution.        with different input to each device, and some shared state
One master can dispatch work to multiple workers, and one         accessible to all replicas (e.g. model parameters). Many
worker can perform work for multiple masters (e.g. the            machine learning techniques (e.g. Hogwild! (Recht et al.,
parameter server model (Li et al., 2014), whereby parameter       2011), Downpour SGD (Dean et al., 2012) and A3C (Mnih
server workers store and update variable weights accessible       et al., 2016)) can be seen as computations involving many
from many parallel replicas).                                     replicas with differing synchronicity of the shared param-
                                                                  eters. There are many ways to construct a system with
During graph construction, device strings are used to iden-
                                                                  replicas, but two common patterns are in-graph replication
tify devices (e.g. a specific GPU) in a cluster. When device
                                                                  and between-graph replication (illustrated in Figure 1).
“A” requires the result of an operation with device string “B”,
its master sends a gRPC to device “B” asking its worker to        For in-graph replication (Figure 1(a)), a single client bi-
run the operation. During preprocessing, TensorFlow iden-         nary constructs one replica on each device (all contained
tifies all tensors produced on one device but consumed by         in a massive multi-device graph), each sharing a set of pa-
an operation on another, and inserts send and recv nodes          rameters (resources) placed on the client’s own device. That
to transfer data between devices. The details depend on the       clients master service then coordinates synchronous execu-
devices in question, for example cudaMemcpyAsync for              tion of all replicas: feeding data and fetching outputs.
local CPU ↔ GPU and gRPC over TCP in the distributed
                                                                  For between-graph replication (Figure 1(b)), multiple ma-
setting (Abadi et al., 2016). Relative device strings are
                                                                  chines run a client binary, each creating a graph with a single
mapped to physical network addresses in a ClusterSpec
                                                                  replica on a local device, alongside resources on a shared
dictionary provided to each server at initialization.
                                                                  device (i.e. the parameter server model). Because this relies
                                                                  on TensorFlows name resolution to share state, care must
# Distributed TensorFlow with device strings .                    be taken to ensure each client creates resources identically.
with tf. device (’/job:ps/task :0 ’):
    w = tf. Variable (...)                                        2.3     Limitations
    b = tf. Variable (...)
                                                                  Though TensorFlow supports near-arbitrary replication, im-
with tf. device (’/job: worker /task :0 ’):
                                                                  plementation is often difficult. Handling state is non-trivial,
    inputs = ...
                                                                  with incorrect behavior often leading to silent error. Coor-
    y = tf.nn.relu(tf. matmul (inputs , w) + b)
                                                                  dinating heterogeneous behavior among replicas (not yet
                                                                  described), necessary for many methods in reinforcement
                                                                  learning, adds even more complexity.
So that two clients can share state, TensorFlow defines re-
sources (e.g. variables), objects with a unique name in ad-       Google recently unveiled its TPU v2 devices, each with
dition to their device string. If two clients define a resource   180 teraflops and 64 GB of high bandwidth memory across
with identical device and name, only a single resource is         four chips of two cores. These devices can be connected
allocated on the relevant device, and referring operations        in a 2-dimensional toroidal mesh network to form a 11.5
from either client will share the underlying data.                petaflop TPU “Pod” (Google, 2018). Leveraging the power

## Page 3

TF-Replicator: Distributed machine learning for researchers

of these devices demands a specific replication pattern, and      3.1    Deploying Replicas
requires the user to manually handle asynchronous data
                                                                  A summary of currently supported replica implementa-
transfer using InfeedQueue and OutfeedQueue ops.
                                                                  tions is provided in Table 1. Maximum workers refers
Building an efficient system within these constraints adds
                                                                  to the number of separate machines available to the dis-
further complexity to distributed TensorFlow, and was a
                                                                  tributed system, e.g. a server with many GPUs or a
key influence in our decision to build a new abstraction for
                                                                  TPU device constituting 8 cores split across 4 chips. De-
replicated machine learning computation.
                                                                  vices per worker refers to the number of physical devices
                                                                  available on each of these workers, e.g. each GPU on
3     TF-R EPLICATOR                                              a server. Note that for the MultiGpuReplicator,
                                                                  MultiWorkerReplicator and TpuReplicator,
TF-Replicator trivializes the process of building distributed
                                                                  the in-graph replication pattern is adopted for synchronous
machine learning systems by allowing researchers to nat-
                                                                  training.
urally define their model and run loop as per the single-
machine setting. This is achieved by providing a simple API       Machine learning workloads using asynchronous SGD are
for defining a (potentially model-parallel) replica, and a set    still common-place, as popularized by Hogwild! (Recht
of in-built Replicators that support deployment across differ-    et al., 2011). In addition to the performance benefits inher-
ent system architectures (in-graph versus between-graph),         ent to lock-free distributed communication, asynchronous
training regimes (synchronous versus asynchronous) and            systems adopting the between-graph replication pattern are
hardware (GPU and TPU). Unlike TensorFlow Estimator, it           more fault tolerant, as any worker can fail while the rest
makes few assumptions about model structure and is there-         continue unaffected. They also exhibit a reduced mem-
fore readily extensible to novel use cases.                       ory footprint, as the replica subgraph is not replicated on
                                                                  the master service for each device. This is of particular
In TF-Replicator, a replica is defined by two functions:
                                                                  importance for very large systems or models, as Tensor-
input fn for describing how a replica receives its in-
                                                                  Flow graphs serialized as protocol buffers have a maximum
put, and step fn for describing the computation per-
                                                                  size of 2GB. To address these scenarios we include the
formed by the replica (detailed in Section 3.2). To de-
                                                                  MultiWorkerAsyncReplicator, which implements
ploy a replica, the user builds one of the in-built Replicator
                                                                  the standard between-graph parameter server architecture.
implementations detailed in Table 1. Any resource con-
structed within the Replicator context is itself replicated,
e.g. the model and optimizer dataflow graphs. The Repli-          3.2    Defining Replicas
cator wrap optimizer function coordinates variable up-            To define a replica, users define an input fn (input
dates by all reduce averaging of the computed gradients.          pipeline for the replica) and a step fn (work performed
Note that TF-Replicator exposes several of these MPI-style        by the replica) in their TensorFlow client.
primitives for scenarios requiring inter-replica communi-
cation, as detailed in Section 3.3. Bringing the features         The input fn is a Python function that builds the input
together, a user might deploy an ImageNet classifier on a         pipeline for a single model step, and can return either a
single TPU v2 (8 cores across 4 chips) as follows:                tf.data.Dataset or a callable that returns an arbitrary
                                                                  nested structure of tensors.
# Deploying a model with TpuReplicator .
                                                                  # TF−Replicator input function .
repl = tf replicator . TpuReplicator (
                                                                  def input fn ( replica id ):
    num workers =1, num tpu cores per worker =8
                                                                     def dequeue trajectories ():
)
                                                                        # ... code to retrieve trajectory batch .
with repl. context ():
                                                                     return dequeue trajectories
    model = resnet model ()
    base optimizer = tf. train . AdamOptimizer ()
    optimizer = repl. wrap optimizer ( base optimizer )           TF-Replicator supports two types of input pipeline repli-
# ... code to define replica input fn and step fn .               cation: PER WORKER and PER REPLICA. In the for-
per replica loss = repl.run( step fn , input fn )                 mer, the datasets or callables produced by a single
train op = tf. reduce mean ( per replica loss )                   input fn instance are split across replicas according to
                                                                  an input split fn, which defaults to partitioning on
with tf.train. MonitoredSession () as session :                   the leading (batch) dimension. An example of where this
    repl.init( session )                                          function is useful to override is for batch-parallelism over
    for i in xrange ( num train steps ):                          time-major sequences to be used with recurrent networks.
      session .run( train op )                                    In the latter, each replica (e.g. GPU or TPU core) maintains
    repl. shutdown ( session )                                    its own copy of the input pipeline.

## Page 4

TF-Replicator: Distributed machine learning for researchers

The step fn is a Python function that builds the dataflow           such cross-replica communication is the aggregation of gra-
graph for one step of one replica. It ingests the data emitted      dients, as implemented in the wrap optimizer func-
by the input fn and is executed on the targeted accel-              tion. We achieve this in a similar manner to Horovod’s
erator device (e.g. GPU or TPU). The step fn output                 DistributedOptimizer (Sergeev & Del Balso, 2018),
can be any nested structure of tensors and is more general          by leveraging TF-Replicator’s all sum primitive within
than existing solutions as it allows the execution of arbitrary     the optimizer’s apply gradients function:
TensorFlow, e.g. multiple losses and optimizers:
                                                                    # Cross−replica gradient aggregation .
# Multi−optimizer TF−Replicator step function .                     def apply gradients (self , grads , ∗args , ∗∗kwargs ):
def step fn (trajs ):                                                   num repls = self. repl . num replicas
    critic loss = d4pg. critic loss ( trajs )                           mean grads = []
    actor loss = d4pg. actor loss (trajs , critic loss )                for grad , var in grads :
    critic op = critic optimizer . minimize ( critic loss )                 label = # ... a unique label for this gradient .
    actor op = actor optimizer . minimize ( actor loss )                    grad = self. repl . all sum (grad / num repls , label)
                                                                            mean grads . append (( grad , var ))
    with tf. control dependencies ([ critic op , actor op ]):
      losses = tf. tuple( critic loss , actor loss )                    return self. optimizer . apply gradients (
    return losses                                                           mean grads , ∗args , ∗∗kwargs
                                                                        )

3.3    Model Parallelism                                            All communication primitives are exposed to the user, al-
One motivation of TF-Replicator is to provide general sup-          lowing for the implementation of models that require cross-
port over both data and model parallel workloads. To ac-            replica statistics. For example, the all sum primitive can
complish this, we extend the notion of a replica to sup-            be used to perform cross-replica batch normalization:
port dataflow graphs that themselves span multiple devices,         # Cross−replica batch normalization .
e.g. as necessary for models with very large memory foot-           def batch norm (h):
prints (Krizhevsky et al., 2012). This is achieved by in-               mean = tf. reduce mean (h)
troducing a logical device function responsible for                     mean = repl. all sum (mean / repl. num replicas )
mapping logical device IDs within the replica step fn                   mean sq = tf. reduce mean (h ∗∗ 2)
to global device contexts. Such model parallelism can be                mean sq = repl. all sum ( mean sq / repl. num replicas )
combined with the data parallel features described above,
such as this example of deploying 4 data-parallel instances             return (h − mean) / tf.sqrt( mean sq − mean)
of a 2-device model-parallel replica:
# Combining model and data parallelism .
                                                                    Note that not all primitives are supported by the
repl = tf replicator . MultiGpuReplicator (
                                                                    MultiWorkerAsyncReplicator.
    num gpus =8, num gpus per replica =2
)                                                                   4       I MPLEMENTATION
# ... code to build model and optimizer (s).
def step fn ( inputs ):
                                                                    TF-Replicator users describe computation in terms of the
    y = inputs + 1 # on GPU :0.
                                                                    work performed by a single replica, including any commu-
    with repl. logical device (1):
                                                                    nication between replicas (e.g. gradient accumulation). The
      return inputs ∗ x # on GPU :1.
                                                                    implementation of such communication in TensorFlow is
                                                                    a non-trivial problem, as we allow the user to call these
                                                                    primitives anywhere within their Python step fn. If these
3.4    Communication Primitives                                     primitives were only allowed before or after the step fn
                                                                    was called, i.e. while there is a global view of all replica’s in-
Although replicated computation lends itself to most of
                                                                    puts or outputs, then cross-replica communication could be
our users’ machine learning workflows, there are use cases
                                                                    trivially stitched together. Instead, one replica’s step fn
where communication between replicas is necessary. To
                                                                    can call a primitive mid graph construction. Because Tensor-
address these scenarios, TF-Replicator supports MPI-style
                                                                    Flow constructs dataflow graphs in a feedforward manner,
primitives (similar to torch.distributed) that can
                                                                    this requires referring to data coming from another replica
be used to implement bespoke cross-replica reductions.
                                                                    that itself is yet to be built.
Specifically, TF-Replicator implements: all reduce,
all sum, all gather, broadcast, map reduce                          The details of how computation is distributed across devices,
and map gather. The most obvious example requiring                  and how communication primitives are implemented, de-

## Page 5

TF-Replicator: Distributed machine learning for researchers

        Implementation                     Maximum workers         Max devices per worker       Synchronous      Parameter Servers
 NonReplicator                                    1                           1                     N/A                No
 MultiGpuReplicator                               1                     All available               Yes                No
 MultiWorkerReplicator                        Unlimited                 All available               Yes                No
 MultiWorkerAsyncReplicator                   Unlimited                       1                     No                 Yes
 TpuReplicator                                 TPU Pod                  8 TPU cores                 Yes                No

              Table 1. Replicator implementations for supporting data parallelism across different system architectures.


pends on the specific Replicator instance (see Table 1). The         ∼5%. The ILSVRC15-winning Residual Neural Network
simplest case is MultiWorkerAsyncReplicator,                         (ResNet (He et al., 2016)) introduced the concept of skip
which only supports gradient accumulation between replicas           connections, allowing ConvNets many hundreds or thou-
but no other communication primitives. Each worker builds            sands of layers deep to be trained successfully. A 152-
its own graph according to the user-provided step fn.                layer ResNet exceeded human-level ImageNet performance
Asynchronous gradient accumulation is implemented by                 with a Top-5 error rate of 3.57%, and the slightly shallower
placing trainable variables on parameter servers that are            ResNet-50 architecture has since emerged as the gold stan-
shared across workers, as per the standard parameter server          dard for image classification problems.
model (Li et al., 2014). This corresponds to the between-
                                                                     Instead of attempting to improve classification accuracy,
graph replication pattern described in Section 2.2.
                                                                     many recent papers have focused on reducing the time taken
The              MultiGpuReplicator                       and        to achieve some performance threshold (typically ∼75%
MultiWorkerReplicator                classes      implement          Top-1 accuracy). Aside from the growing body of literature
the in-graph replication pattern. We therefore need to               on low-precision training (De Sa et al., 2018; Micikevicius
build a TensorFlow graph containing multiple instances               et al., 2017), these studies have typically leveraged weak
of the user-provided step fn (i.e. one per replica) and              scaling to train in fewer steps with very large batches. (Goyal
handle cross-replica communication in the dataflow graph             et al., 2017) trained a ResNet-50 in 1 hour with batch size
itself. One solution to the problem of feedforward graph             of 8K on 256 GPUs. Subsequent studies (Codreanu et al.,
construction in TensorFlow is to build all replicas in parallel      2017; Smith et al., 2017; You et al., 2018) reduced this time
in separate Python threads, inserting barriers where cross-          to 15 minutes through a combination of larger batches and
replica communication is required (i.e. as implemented               more GPUs (e.g. batch size 32K with 1024 Tesla P100s
in TensorFlow’s DistributionStrategy). Instead,                      in (Akiba et al., 2017)), along with algorithmic tricks such
we chose to insert placeholder ops into each graph at                as batch normalization and learning rate scheduling. (Baidu,
construction time where cross-replica communication                  2017) introduced the idea of a ring-based all-reduce for
is required. This allows each replica to be constructed              faster cross-replica gradient updates, and similar methods
independently and without the complexities of TensorFlow             have been applied successfully by (Sergeev & Del Balso,
thread safety, as the placeholders can be rewritten once all         2018) and (Jia et al., 2018), who reduced training time to
replica subgraphs are finalized.                                     6.6 minutes using 2048 Tesla P40 GPUs.
The TpuReplicator also uses the in-graph replication                 In this Section we demonstrate how TF-Replicator can be
across multiple TPU devices, and relies on Google’s Ac-              used to obtain competitive performance on these ImageNet
celerated Linear Algebra (XLA) compiler (Google, 2017)               benchmarks, using many GPUs or TPUs in an in-graph
to implement cross-replica communication (i.e. using the             replicated system to weak-scale a ResNet-50 ConvNet.
tf.contrib.tpu.cross replica sum op).
                                                                     5.1   Performance
5    C ASE S TUDY: I MAGE C LASSIFICATION                            We use TF-Replicator to implement a ResNetv1-50 model
Since the celebrated victory of AlexNet at the 2012 Large            matching that benchmarked in the Cloud TPU documenta-
Scale Visual Recognition Challenge (ILSVRC) (Krizhevsky              tion (Google, 2018; Goyal et al., 2017). Each TPU core
et al., 2012), ImageNet classification has become a stan-            or GPU receives a batch size of 64 images (32 for the
dard benchmark for evaluating deep convolutional neural              largest TPU configuration, 32x TPUv2). We use a Nes-
networks (ConvNets). Successive ILSVRC winners such                  terov momentum optimizer (Sutskever et al., 2013) with
as GoogLeNet (Szegedy et al., 2015) and VGG (Simonyan                a learning rate that “warms up” linearly over 6 epochs to
& Zisserman, 2014) dramatically improved classification              a maximum of batch size/2048, followed by 90% decay
performance, reducing Top-5 error rate from ∼15% to                  at epochs 30, 60 and 80. Note that this differs from the
                                                                     Cloud TPU example due to our use of cross-replica gradi-

## Page 6

TF-Replicator: Distributed machine learning for researchers

                  Log Loss                           Top-1 Accuracy                       Top-5 Accuracy


                                                                                                                    1x GPU (V100)
                                                                                                                    8x GPU
                                                                                                                    32x GPU (4x8)
                                                                                                                    64x GPU (8x8)
                                                                                                                    4x TPUv2
                                                                                                                    16x TPUv2
                                                                                                                    32x TPUv2


                   Hours                                Hours                                Hours


Figure 2. TF-Replicator ImageNet classification performance that results from scaling a ResNetv1-50 model across different devices.
Replicators used: MultiGpuReplicator (1, 8 GPUs), MultiWorkerReplicator (32, 64 GPUs), TpuReplicator (TPU v2).


          Device             Top-1 Accuracy   Time (min)              task in machine learning, and permits applications rang-
      1x GPU                     76.19%          7118                 ing from speech synthesis (Oord et al., 2016a) to image
      8x GPU                     76.14%          1049                 super-resolution (Ledig et al., 2017). For modeling im-
      32x GPU (4x8)              76.46%          330                  ages, likelihood-based methods (Dinh et al., 2016; Kingma
      64x GPU (8x8)              76.14%          182                  & Welling, 2013; Oord et al., 2016b) and implicit mod-
      4x TPUv2                   76.34%          188                  els (Goodfellow et al., 2014; Li et al., 2015; Mohamed &
      16x TPUv2                  75.64%           47                  Lakshminarayanan, 2016) are the dominant approaches.
      32x TPUv2                  75.62%           28
                                                                      Of particular recent interest are Generative Adversarial Net-
Table 2. Top-1 ImageNet classification accuracy and training time     works (GANs) (Goodfellow et al., 2014) which frame the
after 90 epochs. Published ResNetv1-50 Top-1 accuracy is 75.3%.       training process as a two-player minmax game wherein one
                                                                      network, the generator, attempts to produce realistic sam-
                                                                      ples that fool the other network, the discriminator, which
ent averaging (versus gradient summing in the TensorFlow              must learn to distinguish real and fake samples. Formally,
TPUEstimator). Importantly, our GPU and TPU imple-                    the vanilla GAN objective, V (G, D), is defined as:
mentations use the exact same code except for the targeting
of the MultiGpuReplicator and TpuReplicator                           V = Ex∼qdata (x) [log D(x)] + Ez∼p(z) [log(1 − D(G(z)))],
respectively, each with a PER WORKER-replicated input
                                                                      where typically z ∼ N (0, I), and G and D are ConvNet
pipeline (note that there is one TPU “host” per device, i.e.
                                                                      trained through alternating gradient descent.
per 4 chips / 8 cores).
                                                                      GANs are notoriously difficult to train, but with a recent tor-
Our ImageNet classification results are presented in Figure 2,
                                                                      rent of research into stabilizing the process (some focused
in terms of the standard log loss, Top-1 and Top-5 accuracy
                                                                      on modifying the objective (Arjovsky et al., 2017), others
measures. The final Top-1 accuracy and training time for 90
                                                                      focused on improving the network conditioning (Gulrajani
epochs is additionally presented in Table 2. Consistent with
                                                                      et al., 2017)) the community has settled on a reasonably ro-
previous studies, weak-scaling from 1 to many GPU or TPU
                                                                      bust setup, enabling training on even complex, multimodal
accelerators provides dramatic improvement in training time.
                                                                      datasets such as ImageNet. A particularly promising variant
TF-Replicator additionally allows us to deploy this model on
                                                                      is Spectral Normalization GAN (SN-GAN) (Miyato et al.,
Cloud TPU hardware, and on 32 TPUv2 devices we are able
                                                                      2018), which stabilizes training by normalizing each dis-
to match the published 75.3% Top-1 accuracy in less than
                                                                      criminator parameter by its top singular value, ensuring
30 minutes of training. Note that these results are obtained
                                                                      Lipschitz continuity and promoting convergence.
using the standard TF-Replicator implementation, without
any systems optimization specific to ImageNet classification.         In this Section, we benchmark a class-conditional SN-GAN
                                                                      trained on ImageNet. We leverage TF-Replicator to train
                                                                      on much larger batches than can fit on a single GPU, and
6    C ASE S TUDY: G ENERATIVE M ODELS                                find that this leads to sizable gains in sample quality (as
                                                                      measured by the Inception Score (Salimans et al., 2016) and
Generative models can be broadly characterized as mod-                Fréchet Inception Distance (Heusel et al., 2017)). Without
els which learn to produce samples from a target distri-              any adaptations such as changing the learning rate, simply
bution. The ability to directly model and sample from                 increasing the batch size from 64 (as in (Miyato et al., 2018))
complex, high-dimensional distributions is an important               to 512 improves the Inception Score by a relative ∼50%.

## Page 7

TF-Replicator: Distributed machine learning for researchers

                       batch size 8      batch size 16    batch size 32                         batch size 64       batch size 128      batch size 256         batch size 512




                                                                                                                                                     batch size 512 (4x TPUv2)




                                                                   Fréchet inception distance
                                                                                                                                                     batch size 512



  Inception score
                                                                                                                                                     batch size 256
                                                                                                                                                     batch size 128
                                                                                                                                                     batch size 64
                                                                                                                                                     batch size 32
                                                                                                                                                     batch size 16
                                                                                                                                                     batch size 8


                                      Hours                                                                     Hours


Figure 3. Sample quality (Inception score and FID) and example samples of a class-conditional SN-GAN trained on 128x128 ImageNet
samples. All models were trained using 8 NVIDIA Tesla V100 GPUs unless otherwise stated.


6.1                 Performance                                                                        7        C ASE S TUDY: R EINFORCEMENT
We implement SN-GAN using TF-Replicator using the same                                                          L EARNING
hyperparameters as (Zhang et al., 2018). Class conditioning                                            In a standard reinforcement learning (RL) setup, an agent
is provided via class-conditional BatchNorm (Dumoulin                                                  seeks to maximize the return (γ-discounted sum of future
et al., 2017) and Projection Discrimination (Miyato &                                                  rewards) accumulated by interacting with an environment
Koyama, 2018). As TF-Replicator is agnostic to the number                                              in discrete time. At each timestep t the agent makes obser-
of losses defined for a model, the alternating generator and                                           vation xt ∈ X , takes actions at ∈ A and receives rewards
discriminator optimization steps required no additional engi-                                          r(xt , at ) ∈ R. The behavior of the agent is controlled by
neering effort. We adopt the weak-scaling approach used for                                            a policy π : X → A, which maps each observation to an
ImageNet classification, scaling large batches across mul-                                             action. The state-action value function, Qπ describes the
tiple GPU and TPU devices. Our implementation further                                                  expected return conditioned on first taking an action a ∈ A
benefits from the application of cross-replica BatchNorm                                               from state x ∈ X and following the policy π thereafter:
(implemented with TF-Replicator’s all sum primitive),
yielding a further performance boost of 5-10%.                                                                                          "∞
                                                                                                                                         X
                                                                                                                                                               #
                                                                                                                                                 t
                                                                                                                        Qπ (x, a) = E           γ r(xt , at ) ,
Our SN-GAN sample quality results are presented in Figure
                                                                                                                                          t=0
3. By leveraging 8 GPUs (or a set of TPUv2 devices) we
are able to scale to larger batches than can be fit on a single                                        where x0 = x, a0 = a, xt ∼ p(.|xt−1 , at−1 ) and at =
GPU, yielding substantial improvement in sample quality.                                               π(xt ). In the scenario of discrete actions (e.g. Atari (Mnih
                                                                                                       et al., 2015)), the optimal policy can be derived by maximiz-
                                                                                                       ing Q with respect to a, where Q is learned via fixed-point
                                                                                                       iteration of a Bellman operator.

## Page 8

TF-Replicator: Distributed machine learning for researchers

                Cheetah (run)             Humanoid (walk)              Reacher (hard)                Walker (run)




                                                                                                                           1x TPUv2 (4 chips)

                                                                                                                           8x GPU (V100)

                                                                                                                           1x TPUv2 chip

                                                                                                                           1x GPU (V100)



 Reward




                   Hours                      Hours                        Hours                        Hours



Figure 4. TF-Replicator D4PG strong-scalability performance (total environment reward) on various DeepMind Control Suite tasks (Tassa
et al., 2018), trained from pixel observations with a fixed total batch size of 256. Results presented for: (green) a single TPUv2 device (4
chips, 8 cores); (yellow) 8x NVIDIA Tesla V100 GPUs; (blue) 1 TPUv2 chip (2 cores); and (red) a single V100 GPU.


RL is complicated by continuous actions (e.g. robotics),                7.1     Implementation
with many successful algorithms instead learning a pa-
                                                                        Decoupling the processes of acting and learning is key to
rameterized policy πθ directly by optimizing J(θ) =
                                                                        distributed RL agents, as both components can be indepen-
E [Qπθ (x, πθ (x))]. In the case of the deterministic policy
                                                                        dently and horizontally scaled. First, many independent
gradient (DPG) agent (Lillicrap et al., 2015; Silver et al.,
                                                                        actor processes can be deployed in parallel, each follow-
2014), the gradient of this objective is approximated as:
                                                                        ing an exploration policy to generate observation and re-
                                                                      ward statistics that can be added asynchronously to a global
          ∇θ J(θ) ≈ Eρ ∇θ πθ (x)∇a Qw (x, a)|a∼πθ (x) ,                 memory store (e.g. a replay buffer in the off-policy case).
                                                                        Previous RL agents built on distributed TensorFlow (e.g.
where an actor network parameterizes the policy, πθ , and a             IMPALA (Espeholt et al., 2018) and ApeX (Horgan et al.,
critic network approximates the true value of the current pol-          2018)) achieve this within a monolithic TensorFlow graph,
icy, Qw (x, a) ≈ Qπθ (x, a). Note that similar to our GAN               with careful application of device scopes and variable pin-
example, this use case requires us to support optimization              ning to enforce the intended behavior. Second, the learner
over multiple losses within the step fn. Additionally, we               process can be scaled in much the same way as a standard
do not require the state-visitation distribution, ρ, to be asso-        supervised learning workflow by performing SGD updates
ciated with the current policy. This allows us to decouple the          over larger batches of sampled actor data.
process of acting (following a stochastic policy to encourage           Our implementation of D4PG differs from the published
exploration) from learning the optimal deterministic policy.            version. Instead of an in-graph replay buffer, our replay
We accomplish this using a replay buffer of experiences, as             is implemented out-of-graph as a memcached-style key-
introduced in DQN (Mnih et al., 2015).                                  value store. Many independent actor processes interact
In this Section we describe and benchmark an implemen-                  with their own instance of the Control Suite environment to
tation of the D4PG agent (Barth-Maron et al., 2018) on                  asynchronously generate transitions and write them to a re-
the DeepMind Control Suite (Tassa et al., 2018), a stan-                play buffer. The learner is implemented as a TF-Replicator
dardized set of physically-realistic control tasks of varying           replica, with additional processes responsible for sampling
difficulty. D4PG is an off-policy actor-critic algorithm that           batches from replay and exposing a callable compatible
extends DPG with a set of recent algorithmic advancements,              with the replica input fn. This allows us to easily data-
e.g. a distributional Bellman operator. Importantly, unlike             parallelize batches using any of the architectures or Repli-
the benchmarks provided in the D4PG paper, the scalabil-                cators described in previous sections. The learner periodi-
ity of TF-Replicator allows us to quickly solve these tasks             cally serves out-of-graph variable update requests from RPC
purely from pixel observations rather than relying on a low-            clients maintained by each actor, ensuring that they follow
dimensional representation of joint positions and velocities.           a policy centred on the most recent model parameters.

## Page 9

TF-Replicator: Distributed machine learning for researchers

7.2   Performance                                                  despite extending earlier frameworks to store intermediate
                                                                   results in memory (Moritz et al., 2015).
Unlike the ResNet-50 and SN-GAN examples above, D4PG
is more difficult to scale as larger batch sizes do not nec-       Subsequent systems have extended the parameter server
essarily lead to better performance (in fact for many tasks        model, introduced by (Smola & Narayanamurthy, 2010)
in the Control Suite, we observe that larger batches have a        and later popularized by (Li et al., 2013; 2014) for machine
negative impact). We instead use this opportunity to assess        learning. This architecture separates tasks into two jobs:
TF-Replicator’s performance in scenarios requiring strong-         stateless workers, which perform model computations; and
scalability, i.e. a fixed total batch (256, the largest we could   stateful parameter servers, which store sharded network
fit on a single GPU) split across multiple devices.                weights. The parameter server itself was inspired largely by
                                                                   memcached (Fitzpatrick, 2004), exposing push(k,v) and
Consistent with the pixel benchmarking described in (Tassa
                                                                   pull(k) functions that can be used for applying gradient-
et al., 2018), we consider 84x84 RGB observations rep-
                                                                   based updates to shared neural network weights. Examples
resenting the default camera for each task. Noting that
                                                                   of parameter server-based systems for machine learning
previous studies have learnt from low-dimensional proprio-
                                                                   include DistBelief (Dean et al., 2012), GeePS (Cui et al.,
ceptive state that captures both the position and velocity of
                                                                   2016) and Project Adam (Chilimbi et al., 2014). A partic-
each actuator, we additionally frame-stack n = 3 frames to
                                                                   ularly noteworthy example is MXNet (Chen et al., 2015),
allow the inference of velocity information. Our agent uses
                                                                   which uses dataflow graphs to represent worker computation
the same actor and critic network architectures described
                                                                   in a similar manner to TensorFlow (Abadi et al., 2016).
in (Barth-Maron et al., 2018), and the input to each is the
length-64 embedding produced by a shared 9-layer ResNet            More        recent     frameworks         include     Mesh-
over the frame-stacked pixel observations. For each experi-        TensorFlow (Shazeer et al., 2018), which defines a
ment we use 32 actor and 8 sampler processes per learner           new language that simplifies data and model-parallelism
replica to maintain a roughly equivalent acting/learning ratio     by allowing the user to explicitly map sub-computations to
(to prevent over-fitting to stale data). All other hyperparam-     mesh-connected hardware; and Ray (Moritz et al., 2018),
eters are as per (Barth-Maron et al., 2018).                       which unifies simulation, training and serving for dis-
                                                                   tributed reinforcement learning models. Both frameworks
Figure 4 presents our D4PG agent performance (mean
                                                                   have demonstrated impressive scalability performance,
episode reward) as a function of wall-clock training time.
                                                                   e.g. Mesh-TensorFlow achieves state-of-the-art English-
It is evident that in this strong-scalability regime and with
                                                                   to-French translation by training a 5-billion parameter
a modest batch size of 256, TF-Replicator allows for sub-
                                                                   Transformer model on 512 TPU cores. TF-Replicator
stantial acceleration of agent training time. Consistent with
                                                                   instead aims to promote rapid iteration of research ideas,
our ResNet-50 and SN-GAN weak-scalability results, we
                                                                   allowing researchers to scale their existing, single-machine
observe that a single TPUv2 device (8 cores across 4 chips)
                                                                   models to a distributed system without the need to learn
provides competitive performance compared to 8 NVLink-
                                                                   new tools or reason explicitly about network topology.
connected Tesla V100 GPUs.

                                                                   9    C ONCLUSION
8     R ELATED W ORK
                                                                   We have presented TF-Replicator, and demonstrated that it
Early systems for distributed machine learning built upon
                                                                   is a useful abstraction that simplifies the process of scaling
the popular MapReduce batch dataflow architecture (Dean
                                                                   general machine learning models. Without any distributed
& Ghemawat, 2008). MapReduce adopts the functional
                                                                   systems expertise, the user is able to leverage the power
programming map(k1, v1) → list[k2, v2] and
                                                                   of clusters of GPUs or TPUs to achieve results competitive
reduce(k2, list[v2]) → list[v2] primitives,
                                                                   with complex hand-crafted systems. We believe that massive
and provides a fault tolerant architecture that could scale to
                                                                   scalability will continue to be an important ingredient of
many thousand machines. Examples of MapReduce-based
                                                                   machine learning research, and that TF-Replicator will be a
systems for machine learning include Mahout (Apache,
                                                                   useful tool for enabling impactful outcomes in this domain.
2012), based on Hadoop (Shvachko et al., 2010), and
MLI (Sparks et al., 2013), based on Spark (Zaharia et al.,
2012). Although these systems provided early success when          C ONTRIBUTIONS
scaled to tens of machines, the MapReduce paradigm is
                                                                   TF-Replicator design: F.B., P.B., D.G., C.J., F.V.; TF-
relatively ill-suited to scaling the iterative computation of
                                                                   Replicator implementation: P.B., C.J.; Experimental design
deep neural networks (Abadi et al., 2016). For example, the
                                                                   and paper writing: D.B.; ImageNet experiments: S.G.C.;
SparkNet system (based on Spark) requires 20 seconds to
                                                                   D4PG experiments: J.A., D.B., A.C.; GAN experiments:
broadcast weights and collect updates from just 5 workers,
                                                                   A.B.; General support: D.B., D.G., A.P.

## Page 10

TF-Replicator: Distributed machine learning for researchers

ACKNOWLEDGEMENTS                                               De Sa, C., Leszczynski, M., Zhang, J., Marzoev, A.,
                                                                 Aberger, C. R., Olukotun, K., and Ré, C. High-accuracy
Thanks to Tim Harley, Tom Hennigan, Karen Simonyan,              low-precision training. arXiv preprint arXiv:1803.03383,
Koray Kavukcuoglu and the entire DeepMind research com-          2018.
munity.
                                                               Dean, J. and Ghemawat, S. MapReduce: simplified data
R EFERENCES                                                      processing on large clusters. Communications of the
                                                                ACM, 51(1):107–113, 2008.
Abadi, M., Barham, P., Chen, J., Chen, Z., Davis, A., Dean,
  J., Devin, M., Ghemawat, S., Irving, G., Isard, M., et al.   Dean, J., Corrado, G., Monga, R., Chen, K., Devin, M.,
  Tensorflow: a system for large-scale machine learning.         Mao, M., Senior, A., Tucker, P., Yang, K., Le, Q. V., et al.
  In OSDI, volume 16, pp. 265–283, 2016.                         Large scale distributed deep networks. In Advances in
                                                                 neural information processing systems, pp. 1223–1231,
Akiba, T., Suzuki, S., and Fukuda, K. Extremely large            2012.
  minibatch SGD: Training ResNet-50 on ImageNet in 15
  minutes. arXiv preprint arXiv:1711.04325, 2017.              Dinh, L., Sohl-Dickstein, J., and Bengio, S. Density estima-
                                                                 tion using Real NVP. arXiv preprint arXiv:1605.08803,
Amodei, D. and Hernandez, D.        AI and Compute.              2016.
 https://blog.openai.com/ai-and-compute/, 2018.
                                                               Dumoulin, V., Shlens, J., and Kudlur, M. A learned repre-
Apache. Mahout Project. http://mahout.apache.org/, 2012.         sentation for artistic style. International Conference on
                                                                Learning Representations (ICLR), 2017.
Arjovsky, M., Chintala, S., and Bottou, L. Wasserstein
  GAN. arXiv preprint arXiv:1701.07875, 2017.                  Espeholt, L., Soyer, H., Munos, R., Simonyan, K., Mnih,
                                                                 V., Ward, T., Doron, Y., Firoiu, V., Harley, T., Dunning,
Baidu.      Bringing HPC techniques to deep learn-               I., et al. IMPALA: Scalable distributed Deep-RL with
  ing. http://research.baidu.com/bringing-hpc-techniques-        importance weighted actor-learner architectures. arXiv
  deep-learning, 2017.                                           preprint arXiv:1802.01561, 2018.
Barth-Maron, G., Hoffman, M. W., Budden, D., Dabney,           Fitzpatrick, B. Distributed caching with memcached. Linux
  W., Horgan, D., Muldal, A., Heess, N., and Lillicrap, T.        journal, 2004(124):5, 2004.
  Distributed distributional deterministic policy gradients.
  International Conference on Learning Representations         Goodfellow, I., Pouget-Abadie, J., Mirza, M., Xu, B.,
  (ICLR), 2018.                                                 Warde-Farley, D., Ozair, S., Courville, A., and Bengio,
                                                                Y. Generative adversarial nets. In Advances in neural
Chen, T., Li, M., Li, Y., Lin, M., Wang, N., Wang, M., Xiao,     information processing systems, pp. 2672–2680, 2014.
  T., Xu, B., Zhang, C., and Zhang, Z. MXNet: A flexible
  and efficient machine learning library for heterogeneous     Google.        XLA (Accelerated Linear Algebra).
  distributed systems. arXiv preprint arXiv:1512.01274,          https://www.tensorflow.org/performance/xla/, 2017.
  2015.
                                                               Google. Cloud TPU. https://cloud.google.com/tpu/, 2018.
Chilimbi, T. M., Suzue, Y., Apacible, J., and Kalyanaraman,
  K. Project Adam: Building an efficient and scalable          Goyal, P., Dollár, P., Girshick, R., Noordhuis, P.,
  deep learning training system. In OSDI, volume 14, pp.        Wesolowski, L., Kyrola, A., Tulloch, A., Jia, Y., and
  571–582, 2014.                                                 He, K. Accurate, large minibatch SGD: training imagenet
                                                                 in 1 hour. arXiv preprint arXiv:1706.02677, 2017.
Codreanu, V., Podareanu, D., and Saletore, V. Scale out
  for large minibatch SGD: Residual network training on        Gulrajani, I., Ahmed, F., Arjovsky, M., Dumoulin, V., and
  ImageNet-1K with improved accuracy and reduced time            Courville, A. C. Improved training of Wasserstein GANs.
  to train. arXiv preprint arXiv:1711.04291, 2017.               In Advances in Neural Information Processing Systems,
                                                                 pp. 5767–5777, 2017.
Cui, H., Zhang, H., Ganger, G. R., Gibbons, P. B., and Xing,
  E. P. GeePS: Scalable deep learning on distributed GPUs      He, K., Zhang, X., Ren, S., and Sun, J. Deep residual learn-
  with a GPU-specialized parameter server. In Proceed-           ing for image recognition. In Proceedings of the IEEE
  ings of the Eleventh European Conference on Computer           conference on computer vision and pattern recognition,
  Systems, pp. 4. ACM, 2016.                                     pp. 770–778, 2016.

## Page 11

TF-Replicator: Distributed machine learning for researchers

Heusel, M., Ramsauer, H., Unterthiner, T., Nessler, B., and       control with deep reinforcement learning. arXiv preprint
  Hochreiter, S. Gans trained by a two time-scale update          arXiv:1509.02971, 2015.
  rule converge to a local nash equilibrium. In Advances in
  Neural Information Processing Systems, pp. 6626–6637,         Liu, B., Liu, J., Ghavamzadeh, M., Mahadevan, S., and
  2017.                                                           Petrik, M. Proximal gradient temporal difference learning
                                                                  algorithms. In IJCAI, pp. 4195–4199, 2016.
Horgan, D., Quan, J., Budden, D., Barth-Maron, G., Hessel,
  M., Van Hasselt, H., and Silver, D. Distributed prioritized   Micikevicius, P., Narang, S., Alben, J., Diamos, G., Elsen,
  experience replay. International Conference on Learning        E., Garcia, D., Ginsburg, B., Houston, M., Kuchaev, O.,
  Representations (ICLR), 2018.                                  Venkatesh, G., et al. Mixed precision training. arXiv
                                                                 preprint arXiv:1710.03740, 2017.
Jaderberg, M., Czarnecki, W. M., Osindero, S., Vinyals, O.,
  Graves, A., Silver, D., and Kavukcuoglu, K. Decoupled         Miyato, T. and Koyama, M. cGANs with projection dis-
  neural interfaces using synthetic gradients. arXiv preprint    criminator. arXiv preprint arXiv:1802.05637, 2018.
  arXiv:1608.05343, 2016.
                                                                Miyato, T., Kataoka, T., Koyama, M., and Yoshida, Y. Spec-
Jia, X., Song, S., He, W., Wang, Y., Rong, H., Zhou, F.,         tral normalization for generative adversarial networks.
   Xie, L., Guo, Z., Yang, Y., Yu, L., et al. Highly scal-       arXiv preprint arXiv:1802.05957, 2018.
   able deep learning training system with mixed-precision:
   Training imagenet in four minutes. arXiv preprint            Mnih, V., Kavukcuoglu, K., Silver, D., Rusu, A. A., Veness,
   arXiv:1807.11205, 2018.                                       J., Bellemare, M. G., Graves, A., Riedmiller, M., Fidje-
                                                                 land, A. K., Ostrovski, G., et al. Human-level control
Jouppi, N. P., Young, C., Patil, N., Patterson, D., Agrawal,     through deep reinforcement learning. Nature, 518(7540):
  G., Bajwa, R., Bates, S., Bhatia, S., Boden, N., Borchers,     529, 2015.
  A., et al. In-datacenter performance analysis of a tensor
  processing unit. In Computer Architecture (ISCA), 2017        Mnih, V., Badia, A. P., Mirza, M., Graves, A., Lillicrap,
  ACM/IEEE 44th Annual International Symposium on, pp.           T., Harley, T., Silver, D., and Kavukcuoglu, K. Asyn-
  1–12, 2017.                                                    chronous methods for deep reinforcement learning. In
                                                                 International conference on machine learning, pp. 1928–
Kingma, D. P. and Welling, M. Auto-encoding variational          1937, 2016.
  bayes. arXiv preprint arXiv:1312.6114, 2013.
                                                                Mohamed, S. and Lakshminarayanan, B.        Learn-
Krizhevsky, A., Sutskever, I., and Hinton, G. E. Imagenet
                                                                 ing in implicit generative models. arXiv preprint
  classification with deep convolutional neural networks.
                                                                 arXiv:1610.03483, 2016.
  In Advances in neural information processing systems,
  pp. 1097–1105, 2012.                                          Moritz, P., Nishihara, R., Stoica, I., and Jordan, M. I.
                                                                 Sparknet: Training deep networks in spark. arXiv preprint
Ledig, C., Theis, L., Huszár, F., Caballero, J., Cunningham,
                                                                 arXiv:1511.06051, 2015.
  A., Acosta, A., Aitken, A. P., Tejani, A., Totz, J., Wang,
  Z., et al. Photo-realistic single image super-resolution      Moritz, P., Nishihara, R., Wang, S., Tumanov, A., Liaw,
  using a generative adversarial network. In CVPR, 2017.         R., Liang, E., Elibol, M., Yang, Z., Paul, W., Jordan,
Li, M., Zhou, L., Yang, Z., Li, A., Xia, F., Andersen, D. G.,    M. I., et al. Ray: A distributed framework for emerging
  and Smola, A. Parameter server for distributed machine         {AI} applications. In 13th {USENIX} Symposium on
  learning. In Big Learning NIPS Workshop, volume 6, pp.         Operating Systems Design and Implementation ({OSDI}
  2, 2013.                                                       18), pp. 561–577, 2018.

Li, M., Andersen, D. G., Park, J. W., Smola, A. J., Ahmed,      NVIDIA. NVIDIA Collective Communications Library
  A., Josifovski, V., Long, J., Shekita, E. J., and Su, B.-Y.    (NCCL). https://developer.nvidia.com/nccl, 2017.
  Scaling distributed machine learning with the parameter
                                                                Oord, A. v. d., Dieleman, S., Zen, H., Simonyan, K.,
  server. In OSDI, volume 14, pp. 583–598, 2014.
                                                                 Vinyals, O., Graves, A., Kalchbrenner, N., Senior, A.,
Li, Y., Swersky, K., and Zemel, R. Generative moment              and Kavukcuoglu, K. Wavenet: A generative model for
  matching networks. In International Conference on Ma-           raw audio. arXiv preprint arXiv:1609.03499, 2016a.
  chine Learning, pp. 1718–1727, 2015.
                                                                Oord, A. v. d., Kalchbrenner, N., and Kavukcuoglu,
Lillicrap, T. P., Hunt, J. J., Pritzel, A., Heess, N., Erez,      K. Pixel recurrent neural networks. arXiv preprint
  T., Tassa, Y., Silver, D., and Wierstra, D. Continuous          arXiv:1601.06759, 2016b.

## Page 12

TF-Replicator: Distributed machine learning for researchers

Pfau, D. and Vinyals, O. Connecting generative adversar-            A. Going deeper with convolutions. In Proceedings
  ial networks and actor-critic methods. arXiv preprint             of the IEEE conference on computer vision and pattern
  arXiv:1610.01945, 2016.                                           recognition, pp. 1–9, 2015.

Recht, B., Re, C., Wright, S., and Niu, F. Hogwild: A lock-       Tassa, Y., Doron, Y., Muldal, A., Erez, T., Li, Y., Casas, D.
  free approach to parallelizing stochastic gradient descent.       d. L., Budden, D., Abdolmaleki, A., Merel, J., Lefrancq,
  In Advances in neural information processing systems,             A., et al. Deepmind control suite. arXiv preprint
  pp. 693–701, 2011.                                                arXiv:1801.00690, 2018.

Salimans, T., Goodfellow, I., Zaremba, W., Cheung, V., Rad-       Vezhnevets, A. S., Osindero, S., Schaul, T., Heess, N.,
  ford, A., and Chen, X. Improved techniques for training           Jaderberg, M., Silver, D., and Kavukcuoglu, K. Feudal
  gans. In Advances in Neural Information Processing                networks for hierarchical reinforcement learning. arXiv
  Systems, pp. 2234–2242, 2016.                                     preprint arXiv:1703.01161, 2017.

Sergeev, A. and Del Balso, M. Horovod: fast and easy              You, Y., Zhang, Z., Hsieh, C.-J., Demmel, J., and Keutzer,
  distributed deep learning in tensorflow. arXiv preprint           K. ImageNet training in minutes. In Proceedings of the
  arXiv:1802.05799, 2018.                                           47th International Conference on Parallel Processing, pp.
                                                                    1. ACM, 2018.
Shazeer, N., Cheng, Y., Parmar, N., Tran, D., Vaswani, A.,
  Koanantakool, P., Hawkins, P., Lee, H., Hong, M., Young,        Zaharia, M., Chowdhury, M., Das, T., Dave, A., Ma, J.,
  C., et al. Mesh-tensorflow: Deep learning for supercom-           Mccauley, M., Franklin, M., Shenker, S., and Stoica, I.
  puters. In Advances in Neural Information Processing              Fast and interactive analytics over hadoop data with Spark.
  Systems, pp. 10435–10444, 2018.                                   Usenix Login, 37(4):45–51, 2012.

Shvachko, K., Kuang, H., Radia, S., and Chansler, R. The          Zhang, H., Goodfellow, I., Metaxas, D., and Odena, A. Self-
  hadoop distributed file system. In Mass storage systems           attention generative adversarial networks. arXiv preprint
  and technologies (MSST), 2010 IEEE 26th symposium                 arXiv:1805.08318, 2018.
  on, pp. 1–10. IEEE, 2010.

Silver, D., Lever, G., Heess, N., Degris, T., Wierstra, D., and
   Riedmiller, M. Deterministic policy gradient algorithms.
   In ICML, 2014.

Simonyan, K. and Zisserman, A. Very deep convolu-
  tional networks for large-scale image recognition. arXiv
  preprint arXiv:1409.1556, 2014.

Smith, S. L., Kindermans, P.-J., and Le, Q. V. Don’t decay
  the learning rate, increase the batch size. arXiv preprint
  arXiv:1711.00489, 2017.

Smola, A. and Narayanamurthy, S. An architecture for par-
  allel topic models. Proceedings of the VLDB Endowment,
  3(1-2):703–710, 2010.

Sparks, E. R., Talwalkar, A., Smith, V., Kottalam, J., Pan, X.,
  Gonzalez, J., Franklin, M. J., Jordan, M. I., and Kraska, T.
  MLI: An API for distributed machine learning. In Data
  Mining (ICDM), 2013 IEEE 13th International Confer-
  ence on, pp. 1187–1192. IEEE, 2013.

Sutskever, I., Martens, J., Dahl, G., and Hinton, G. On the
  importance of initialization and momentum in deep learn-
  ing. In International conference on machine learning, pp.
  1139–1147, 2013.

Szegedy, C., Liu, W., Jia, Y., Sermanet, P., Reed, S.,
  Anguelov, D., Erhan, D., Vanhoucke, V., and Rabinovich,
