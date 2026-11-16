# Perceiver: General Perception with Iterative Attention

Source: https://arxiv.org/pdf/2103.03206

## Page 1

Perceiver: General Perception with Iterative Attention


                                                Andrew Jaegle 1 Felix Gimeno 1 Andrew Brock 1 Andrew Zisserman 1 Oriol Vinyals 1 Joao Carreira 1


                                                                    Abstract                                One glaring issue with strong architectural priors is that they
                                                                                                            are often modality-specific. For example, if we assume that
                                                Biological systems perceive the world by simulta-           the input is a single image, we can use our knowledge of
                                                neously processing high-dimensional inputs from




arXiv:2103.03206v2 [cs.CV] 23 Jun 2021
                                                                                                            its 2D grid structure and build an efficient architecture that
                                                modalities as diverse as vision, audition, touch,           relies on 2D convolutional operations. But if we move to a
                                                proprioception, etc. The perception models used             stereo pair, we must decide how to modify this structure to
                                                in deep learning on the other hand are designed             jointly process the pixels from both sensors: should we use
                                                for individual modalities, often relying on domain-         an early or late fusion architecture (Karpathy et al., 2014)
                                                specific assumptions such as the local grid struc-          or should we sum or concatenate features? If we move to
                                                tures exploited by virtually all existing vision            audio, then the merits of a 2D grid are no longer as clear,
                                                models. These priors introduce helpful induc-               and a different type of model, such as 1D convolutions
                                                tive biases, but also lock models to individual             or an LSTM (Hochreiter & Schmidhuber, 1997; Graves
                                                modalities. In this paper we introduce the Per-             et al., 2013), may be warranted instead. If we want to
                                                ceiver – a model that builds upon Transformers              process point clouds – a common concern for self-driving
                                                and hence makes few architectural assumptions               cars equippped with Lidar sensors – then we can longer rely
                                                about the relationship between its inputs, but that         on models that scale best for fixed, low-resolution grids. In
                                                also scales to hundreds of thousands of inputs,             short, using standard tools, we are forced to redesign the
                                                like ConvNets. The model leverages an asymmet-              architecture we use every time the input changes.
                                                ric attention mechanism to iteratively distill inputs
                                                into a tight latent bottleneck, allowing it to scale        In this paper we introduce the Perceiver, a model designed
                                                to handle very large inputs. We show that this              to handle arbitrary configurations of different modalities
                                                architecture is competitive with or outperforms             using a single Transformer-based architecture. Transform-
                                                strong, specialized models on classification tasks          ers (Vaswani et al., 2017) are very flexible architectural
                                                across various modalities: images, point clouds,            blocks that make few assumptions about their inputs, but
                                                audio, video, and video+audio. The Perceiver                that also scale quadratically with the number of inputs, in
                                                obtains performance comparable to ResNet-50                 terms of both memory and computation. Recent work has
                                                and ViT on ImageNet without 2D convolutions                 shown impressive performance using Transformers on im-
                                                by directly attending to 50,000 pixels. It is also          ages, but this work relies on the pixels’ grid structure to
                                                competitive in all modalities in AudioSet.                  reduce computational complexity, by first processing pix-
                                                                                                            els using a 2D convolution (Dosovitskiy et al., 2021; Tou-
                                                                                                            vron et al., 2020), factorizing the image into columns and
                                         1. Introduction                                                    rows (Ho et al., 2019; Child et al., 2019), or by aggressive
                                                                                                            subsampling (Chen et al., 2020a). Instead, we propose a
                                         Inductive biases such as spatial locality in early vision are      mechanism that can handle high-dimensional inputs while
                                         clearly valuable and are famous for drastically increasing         retaining the expressivity and flexibility needed to deal with
                                         the efficiency of learning perceptual models. But, given the       arbitrary input configurations.
                                         increasing availability of large datasets, is the choice to bake
                                                                                                            Our core idea is to introduce a small set of latent units that
                                         such biases into our models with hard architectural decision
                                                                                                            forms an attention bottleneck through which the inputs must
                                         the correct one? Or are we better off building in as much
                                                                                                            pass (Fig. 1). This eliminates the quadratic scaling problem
                                         flexibility as possible, and encouraging the data to speak for
                                                                                                            of all-to-all attention of a classical Transformer and decou-
                                         itself (LeCun et al., 2015)?
                                                                                                            ples the network depth from the input’s size, allowing us
                                            1
                                            DeepMind – London, UK. Correspondence to: Andrew Jaegle         to construct very deep models. By attending to the inputs
                                         <drewjaegle@deepmind.com>.                                         iteratively, the Perceiver can channel its limited capacity to
                                                                                                            the most relevant inputs, informed by previous steps. But
                                         Proceedings of the 38 th International Conference on Machine
                                         Learning, PMLR 139, 2021. Copyright 2021 by the author(s).         spatial or temporal information is crucial for many modali-

## Page 2

Perceiver: General Perception with Iterative Attention

                                         i¡ ÒÌįºÅÒ¡ºµy®®èįÌ yÈį ÒâµįÈÅyÒÌ



5yÒµÒįyÈÈyè                ÈºÌÌ                5yÒµÒ                       ÈºÌÌ                5yÒµÒ
                                                                                                                               áÈy   5º¡ÒÌ
                                                                                                              ĉĉĉ
  Ę<įçįę         N
                          ÒÒµÒ¡ºµ           YÈyµÌºÈ´È
                                                                     N
                                                                            ÒÒµÒ¡ºµ           YÈyµÌºÈ´È


                          3 h                                                3 h
èÒįyÈÈyè
Ę;įçįę


Figure 1. The Perceiver is an architecture based on attentional principles that scales to high-dimensional inputs such as images, videos,
audio, point-clouds, and multimodal combinations without making domain-specific assumptions. The Perceiver uses a cross-attention
module to project an high-dimensional input byte array to a fixed-dimensional latent bottleneck (the number of input indices M is much
larger than the number of latent indices N ) before processing it using a deep stack of Transformer-style self-attention blocks in the latent
space. The Perceiver iteratively attends to the input byte array by alternating cross-attention and latent self-attention blocks.

ties, and it is often essential to distinguish input from one            Efficient attention architectures. Transformers are amaz-
modality or another in multimodal contexts. We can com-                  ingly flexible but scale poorly with the input size because
pensate for the lack of explicit structures in our architecture          all self-attention layers have the same number of inputs and
by associating position and modality-specific features with              standard self-attention compares each input to every other
every input element (e.g. every pixel, or each audio sam-                input at all layers. Nevertheless, self-attention has been
ple) – these can be learned or constructed using high-fidelity           rapidly percolating into perception, for example as pieces
Fourier features (Mildenhall et al., 2020; Tancik et al., 2020;          of otherwise convolutional models for images (Bello et al.,
Vaswani et al., 2017). This is a way of tagging input units              2019; Cordonnier et al., 2020; Srinivas et al., 2021) and
with a high-fidelity representation of position and modal-               videos (Wang et al., 2018; Girdhar et al., 2019). A vari-
ity, similar to the labeled lined strategy used to construct             ety of strategies have been proposed to reduce the size of
topographic and cross-sensory maps in biological neural                  the input to the Transformer so it can be used on domains
networks by associating the activity of a specific unit with a           that are otherwise too large, including subsampling the in-
semantic or spatial location (Kandel et al. 2012, Ch. 21).               put (Chen et al., 2020a) or by first preprocessing the input
                                                                         using convolutions (e.g. Wu et al. 2020). This is the strategy
We demonstrate performance comparable to strong models
                                                                         taken by the Vision Transformer (ViT) (Dosovitskiy et al.,
such as ResNet-50 and ViT when training on ImageNet for
                                                                         2021), which first reduces the input size to ∼ 200 using a
classification; competitive performance on the AudioSet
                                                                         2D convolutional layer (referred to as “linear projection of
sound event classification benchmark (using raw audio,
                                                                         flattened patches” in that work) and then applying a Trans-
video, or both); and strong performance relative to compara-
                                                                         former on the resulting inputs along with a BERT-like class
ble approaches on ModelNet-40 point cloud classification.
                                                                         token (Devlin et al., 2019). ViT produces impressive results
                                                                         on ImageNet but this preprocessing strategy restricts it to
2. Related Work                                                          image-like domains with grid-like sampling patterns.
ConvNets (Fukushima, 1980; LeCun et al., 1998; Cireşan                  Several groups have proposed to modify the internals of
et al., 2011; Krizhevsky et al., 2012) have been the dominant            the Transformer’s self-attention module to gain greater effi-
family of architectures for perceptual tasks for nearly a full           ciency (see Appendix Sec. A for a discussion). Most closely
decade, thanks to their good performance and scalability.                related to our work is the Set Transformer (Lee et al., 2019).
They can handle high-resolution images while using rela-                 The Set Transformer uses cross-attention to project a large
tively few parameters and relatively little compute by using             input array to a smaller array, either to reduce the com-
convolutions to share weights in 2D and limit each unit’s                putation within a module or to project inputs to a target
computation to a local 2D neighborhood. However, as dis-                 output shape (e.g. mapping an input set to logits). Like this
cussed in the previous section, they offer limited flexibility           work, the Perceiver uses cross-attention over an auxiliary
when combining multiple signals, unlike the attention-based              low-dimensional array to reduce the complexity of attention
models dominant in language, as exemplified by Transform-                from quadratic to linear in the input size. In a similar vein
ers (Vaswani et al., 2017).                                              (but without using cross-attention), Linformer (Wang et al.,

## Page 3

LÈ¡áyÒįŘįºµòµÒ¡y®




                                       Perceiver: General Perception with Iterative Attention




Figure 2. We train the Perceiver architecture on images from ImageNet (Deng et al., 2009) (left), video and audio from AudioSet (Gemmeke
et al., 2017) (considered both multi- and uni-modally) (center), and 3D point clouds from ModelNet40 (Wu et al., 2015) (right). Essentially
no architectural changes are required to use the model on a diverse range of input data.

2020b) produces linear-complexity self-attention modules               is a hyperparameter which is typically much smaller (e.g.
by projecting key and value inputs to arrays with a size               we use 512 latents on ImageNet). Our model applies the
smaller than the input. Unlike this prior work, the Perceiver          cross-attention module and the Transformer in alternation.
uses cross-attention not only to get linear complexity layers,         This corresponds to projecting the higher-dimensional byte
but also to decouple network depth from the input size. As             array through a lower-dimension attention bottleneck before
discussed in Sec. 3, it is this decoupling and not merely              processing it with a deep Transformer, and then using the
linear scaling that allows us to build very deep architec-             resulting representation to query the input again. The model
tures, which appear to be essential for good performance               can also be seen as performing a fully end-to-end clustering
on challenging tasks in a range of domains. We discuss the             of the inputs with latent positions as cluster centres, lever-
relationship between the Perceiver and the Set Transformer             aging a highly asymmetric cross-attention layer. Because
and related models in more detail in Appendix Sec. A.                  we optionally share weights between each instance of the
                                                                       Transformer tower (and between all instances of the cross-
Multimodal architectures. In current approaches to multi-
                                                                       attention module but the first), our model can be interpreted
modal processing, separate feature extractors are used for
                                                                       as a recurrent neural network (RNN), but unrolled in depth
each modality (Kaiser et al., 2017; Arandjelovic & Zisser-
                                                                       using the same input, rather than in time. All attention mod-
man, 2018; Wang et al., 2020c; Chen et al., 2020b; Alayrac
                                                                       ules in the Perceiver are non-causal: we use no masks. The
et al., 2020; Lee et al., 2020; Xiao et al., 2020) – it is gen-
                                                                       Perceiver architecture is illustrated in Fig. 1.
erally not sensible to concatenate an audio spectrogram or
a raw audio waveform with an image and pass it through a               Taming quadratic complexity with cross-attention. We
ConvNet. This approach leads to a variety of architectural             structure our architecture around attention because it is both
choices – such as when to fuse modalities – that need to be            generally applicable (making less restrictive assumptions
re-tuned for each application. Because of this state of affairs,       about the structure of the input data than e.g. ConvNets; it’s
best-practice architectures for vision cannot be ported to all         all you need) and powerful in practice. The main challenge
domains, and specialized models have been developed to                 addressed by our architecture’s design is scaling attention
handle domains like point clouds (Qi et al., 2017; Guo et al.,         architectures to very large and generic inputs. Both cross-
2020). The Perceiver is designed to very flexibly handle a             attention and Transformer modules are structured around the
wide range of inputs out of the box even if they come from             use of query-key-value (QKV) attention (Graves et al., 2014;
very different modalities, including high-bandwidth ones               Weston et al., 2015; Bahdanau et al., 2015). QKV attention
such as images and audio (as illustrated by Fig. 2).                   applies three networks – the query, key, and value networks,
                                                                       which are typically multi-layer perceptrons (MLPs) – to
3. Methods                                                             each element of an input array, producing three arrays that
                                                                       preserve the index dimensionality (or sequence length) M
3.1. The Perceiver architecture                                        of their inputs. The main difficulty of using Transformers on
                                                                       large-scale inputs like images is that the complexity of QKV
Overview. We build our architecture from two components:
                                                                       self-attention is quadratic in the input index dimensionality,
(i) a cross-attention module that maps a byte array (e.g. an
                                                                       but the index dimensionality M of images is typically very
pixel array) and a latent array to a latent array, and (ii) a
                                                                       large (M = 50176 for 224 × 224 ImageNet images). The
Transformer tower that maps a latent array to a latent array.
                                                                       challenge is similar for audio: 1 second of audio at standard
The size of the byte array is determined by the input data
                                                                       sampling rates corresponds to around 50,000 raw audio
and is generally large (e.g. ImageNet images at resolution
                                                                       samples. This problem compounds dramatically for multi-
224 have 50,176 pixels), while the size of the latent array
                                                                       modal inputs.

## Page 4

Perceiver: General Perception with Iterative Attention

For this reason, prior work that uses attention to process                 ResNet-50 (He et al., 2016)                  77.6
images avoids directly applying standard QKV attention to                  ViT-B-16 (Dosovitskiy et al., 2021)          77.9
the input pixel array (see Sec. 2 and Appendix Sec. A for an               ResNet-50 (FF)                               73.5
overview). Here, we apply attention directly to the inputs                 ViT-B-16 (FF)                                76.7
by introducing an asymmetry into the attention operation.                  Transformer (64x64, FF)                      57.0
To see how this works, first note that for Q ∈ RM ×D ,                     Perceiver (FF)                               78.0
K ∈ RM ×C , and V ∈ RM ×C , (where C and D are channel
dimensions) the complexity of the QKV attention operation          Table 1. Top-1 validation accuracy (in %) on ImageNet. Models
– essentially, softmax(QK T )V – is O(M 2 ), as it involves        that use 2D convolutions exploit domain-specific grid structure
                                                                   architecturally, while models that only use global attention do not.
two matrix multiplications with matrices of large dimension
                                                                   The first block reports standard performance from pixels – these
M .1 So we introduce asymmetry: while K and V are                  numbers are taken from the literature. The second block shows
projections of the input byte array, Q is a projection of a        performance when the inputs are RGB values concatenated with
learned latent array with index dimension N  M , where            2D Fourier features (FF) – the same that the Perceiver receives.
the latent’s index dimension N is a hyperparameter. The            This block uses our implementation of the baselines. The Perceiver
resulting cross-attention operation has complexity O(M N ).        is competitive with standard baselines on ImageNet without relying
                                                                   on domain-specific architectural assumptions.
Uncoupling depth with a latent Transformer. The output
of the cross-attention module takes the shape of the input
to the Q network: that is, the cross-attention layer induces       necessary details from the input signal. To hedge against
a bottleneck. We exploit this bottleneck by building deep          this effect, the Perceiver may be structured with multiple
(and hence expressive) Transformers in the latent space:           cross-attend layers, which allow the latent array to iter-
they come at the low cost of O(N 2 ). This design allows           atively extract information from the input image as it is
Perceiver-based architectures to make use of much deeper           needed. This allows us to tune the model to balance ex-
Transformers than efficient Transformers that use linear-          pensive, but informative cross-attends against cheaper, but
complexity layers, without relying on domain-specific as-          potentially redundant latent self-attends. As shown in Ap-
sumptions. This is because a Transformer built on bytes            pendix Tab. 6, more cross-attends leads to better perfor-
has complexity O(LM 2 ) while a latent Transformer has             mance, but increases the computational requirements of the
complexity O(LN 2 ) (where N  M ), when considered                model because it increases the number of layers with linear
as a function of the number of layers L in addition to index       dependence on the input size.
dimensionality.                                                    Finally, in virtue of the iterative structure of the resulting
This results in an architecture with complexity O(M N +            architecture, we can increase the parameter efficiency of the
LN 2 ), and this is key: by decoupling the input size and          model by sharing weights between the corresponding blocks
the depth, we can add additional Transformer layers at a           of each latent Transformer and/or between cross-attend mod-
cost that’s independent of the input size. This allows us          ules. Latent self-attention blocks can still be shared if only
to construct very large networks on large-scale data. For          a single cross-attend is used. In our ImageNet experiments,
example, our best ImageNet results use a network with 48           weight sharing results in an approximately 10x reduction in
latent Transformer blocks, which is infeasible with networks       the number of parameters, while reducing overfitting and
that couple input size and depth (e.g. see Tab. 5).                boosting validation performance. The resulting architecture
                                                                   has the functional form of an RNN with a cross-attention
Our latent Transformer uses the GPT-2 architecture (Rad-           input projection, a bottlenecked latent dimensionality, and
ford et al., 2019), which itself is based on the decoder of the    a latent Transformer recurrent core. We note that weight
original Transformer architecture (Vaswani et al., 2017). In       sharing has been used for similar goals in Transformers
our experiments, we use values of N ≤ 1024, which makes            (Dehghani et al., 2019; Lan et al., 2020).
our latent Transformer comparable in input size to models
in wide-spread use in language. The latent array itself is         3.2. Position encodings
initialized using a learned position encoding (Gehring et al.,
2017) (see Appendix Sec. C for details).                           Permutation invariance and position information. At-
                                                                   tention is a permutation-invariant operation, and this prop-
Iterative cross-attention & weight sharing. The size of            erty is preserved by the Perceiver and related models (Lee
the latent array allows us to directly model pixels and to         et al., 2019). A pure attention model will return the same
build deeper Transformers, but the severity of the bottle-         output regardless of the order of its inputs, leaving no trace
neck may restrict the network’s ability to capture all of the      of the input’s ordering on its outputs. This property makes
   1
     We ignore the contributions of the channel dimensions C and   attention-based architectures well-suited for many types
D here, as they are generally small relative to M .                of data, as they make no assumptions about which spatial
                                                                   relationships or symmetries to prioritize. In contrast, the

## Page 5

Perceiver: General Perception with Iterative Attention

                                   Raw     Perm.      Input RF        By allowing the network to resolve all positions in an input
  ResNet-50 (FF)                   73.5    39.4       49              array, we can encourage it to learn to compare the values of
  ViT-B-16 (FF)                    76.7    61.7       256             bytes at any positions in the input array. xd is the value of
  Transformer (64x64) (FF)         57.0    57.0       4,096           the input position along the dth dimension (e.g. for images
  Perceiver:                                                          d = 2 and for video d = 3). xd takes values in [−1, 1] for
     (FF)                          78.0    78.0       50,176          each dimension. We concatenate the raw position value xd
     (Learned pos.)                70.9    70.9       50,176          to produce the final representation of position. This results
                                                                      in a position encoding of size d(2K + 1).
Table 2. Top-1 validation accuracy (in %) on standard (raw) and
permuted ImageNet (higher is better). Position encodings (in          This parameterization is related to the NeRF position encod-
parentheses) are constructed before permutation, see text for de-     ing scheme (Mildenhall et al., 2020), which is built around
tails. While models that only use global attention are stable under   frequency bands with increasing powers of two (the k th band
permutation, models that use 2D convolutions to process local         has frequency 2k ). This leads to very high frequencies for
neighborhoods are not. The size of the local neighborhood at input
                                                                      even modest numbers of bands, and in some experiments,
is given by the input receptive field (RF) size, in pixels.
                                                                      we encountered numerical instability when using this pa-
ConvNets that are typically used in image processing – such           rameterization beyond around k = 15 bands.
as residual networks (ResNets) (He et al., 2016) – bake in            In language modelling, Transformer inputs are typically pro-
2D spatial structure in several ways, including by using fil-         duced by adding a position encoding to the input encoding
ters that look only at local regions of space (which makes            (the size of the position encoding is tailored to the encoding
it easier to capture the relationship between nearby pixels           used). We found it beneficial to instead concatenate the
than between distant pixels), by sharing weights across both          position and input features before passing them into the
spatial dimensions (which helps to model data with statistics         Perceiver. This difference is perhaps explained by the fact
that are invariant to translation), and by repeatedly applying        that input features in language tend to be larger and sparser
small filters (which helps to model data with statistics that         than the modalities considered here.
are invariant to scale).
                                                                      Position encodings are generally applicable. Does the
But permutation invariance means that the Perceiver’s archi-          use of position encodings undermine our claim to be mov-
tecture cannot in and of itself exploit spatial relationships in      ing from a more domain-specific architecture built to exploit
the input data. Spatial relationships are essential for sensory       2D structure to a more general ones? No, for three reasons.
reasoning (Kant, 1781) and this limitation is clearly unsat-          First, while the architectural imposition of position informa-
isfying. In the attention literature, position information is         tion hard codes a specific positional prior, the feature-based
typically injected by tagging position encodings onto the             approach allows the network to learn how to use (or ig-
input features (Vaswani et al., 2017); we pursue this strategy        nore) the position structure. This is in accord with the idea
here as well. While position information is typically used            that greater generality follows from making as much of a
to encode sequence position in the context of language, it            system learnable as possible (Sutton, 2019). Second, it is
can also be used to encode spatial, temporal, and modality            possible to redesign architectural priors for data domains
identity.                                                             with different structures, such as videos (Tran et al., 2015)
Scalable Fourier features. Here, we use a strategy that               or audio (Ford et al., 2019), or for groups other than the
has recently gained renewed prominence, both in language              group of linear translations (e.g. Cohen & Welling 2016;
and in vision: Fourier feature position encodings (Stanley,           Bronstein et al. 2017; Esteves et al. 2018)); this however
2007; Vaswani et al., 2017; Parmar et al., 2018; Tancik et al.,       often requires a tremendous amount of researcher time and
2020; Mildenhall et al., 2020). We use a parameterization             expertise. In contrast, a position encoding can be easily
of Fourier features that allows us to (i) directly represent the      adapted to a new domain: Fourier features are trivial to
position structure of the input data (preserving 1D temporal          adapt as long as the input dimensionality is relatively small
or 2D spatial structure for audio or images, respectively,            and known. In the broader Transformer literature, simple
or 3D spatiotemporal structure for videos), (ii) control the          learned position encoding have proven to be sufficient for
number of frequency bands in our position encoding inde-              good results in many settings. We find that a similar strat-
pendently of the cutoff frequency, and (iii) uniformly sample         egy produces reasonable results on ImageNet (see Table 2,
all frequencies up to a target resolution.                            bottom row) even though it has no knowledge whatsoever
                                                                      about the input 2D structure. Third, position encodings can
We parametrize the frequency encoding to take the values              be naturally extended to multimodal data: each domain can
[sin(fk πxd ), cos(fk πxd )], where the frequency fk is the k th      use a position encoding with the correct dimensionality for
band of a bank of frequencies spaced equally between 1 and            its data, with learned encodings used to distinguish domains
µ µ
 2 . 2 can be naturally interpreted as the Nyquist frequency          (we use this strategy for multimodal Audioset, see Sec. 4.2).
(Nyquist, 1928) corresponding to a target sampling rate of µ.

## Page 6

Perceiver: General Perception with Iterative Attention

4. Experiments                                                    we found it easier to optimize Perceiver models using the
                                                                  LAMB optimizer (You et al., 2020), which was developed
The next few subsections are organized by the modalit{y,          for optimizing Transformer-based models. We trained mod-
ies} used (illustrated in Fig. 2). We evaluate the effect         els for 120 epochs with an initial learning rate of 0.004,
of model configuration and hyperparameters on ImageNet            decaying it by a factor of 10 at [84, 102, 114] epochs. The
classification in the supplement (Sec. B). As baselines we        best-performing Perceiver we identified on ImageNet at-
consider ResNet-50 (He et al., 2016), a very widely model         tends to the input image 8 times, each time processing the
for both vision and audio and possibly the closest thing to       full 50,176-pixel input array using a cross-attend module
a general perceptual architecture so far. We also consider        and a latent Transformer with 6 blocks and one cross-attend
two Transformer variants, the recently proposed ViT (Doso-        module with a single head per block. We found that sharing
vitskiy et al., 2021), and a stack of Transformers (Vaswani       the initial cross-attention with subsequent cross-attends led
et al., 2017). All experiments were conducted using JAX           to instability in training, so we share all cross-attends after
(Bradbury et al., 2018) and the DeepMind JAX ecosystem            the first. The dense subblock of each Transformer block
(Babuschkin et al., 2020).                                        doesn’t use a bottleneck. We used a latent array with 512 in-
                                                                  dices and 1024 channels, and position encodings generated
4.1. Images – ImageNet                                            with 64 bands and a maximum resolution of 224 pixels. On
First, we consider the task of single-image classification        ImageNet, we found that models of this size overfit without
using the ILSVRC 2012 split of the ImageNet dataset               weight sharing, so we use a model that shares weights for
(Deng et al., 2009). ImageNet has been a crucial bell-            all but the first cross-attend and latent Transformer mod-
wether in the development of architectures for image recog-       ules. The resulting model has ∼ 45 million parameters,
nition (Krizhevsky et al., 2012; Simonyan & Zisserman,            making it comparable in size to convolutional models used
2015; Szegedy et al., 2015; He et al., 2016) and, until re-       on ImageNet.
cently, it has been dominated by ConvNet architectures.           Standard ImageNet. As shown in Table 1, the Perceiver
Each image on ImageNet has a single label so we use soft-         model we trained on ImageNet obtains results that are com-
max outputs and a cross-entropy loss to train for the classifi-   petitive with models specifically designed for processing
cation task. As is standard practice, we evaluate our model       images. We include ResNet-50 results from (Cubuk et al.,
and all baselines using the top-1 accuracy on the held-out        2020), as these numbers use RandAugment and hence better
validation set (the test set is not publicly available). We       match our training protocol. To account for the Perceiver’s
train our model using images sampled by Inception-style           use of Fourier features at input, we trained versions of the
preprocessing (Szegedy et al., 2015), including standard          benchmark models with this input as well and found that
224 × 224 pixel crops. Additionally, we augment all images        it produced comparable, if slightly worse, performance to
using RandAugment (Cubuk et al., 2020) at training time.          models trained solely on RGB input. Additionally, we tested
Position encodings. We generate position encodings by             the performance of a pure Transformer model. Because
first using the (x, y) positions on the 224 × 224 input crop.     Transformers cannot handle ImageNet-scale data, we first
(x, y) coordinates are standardized to [-1, 1] for each di-       downsampled the input images to 64 × 64 before passing
mension of a crop (see Appendix Fig. 4). In Inception-style       it into the Transformer (we obtained similar results using
preprocessing, the raw crop can have a non-uniform as-            96x96 inputs, which however is much slower to train and
pect ratio, which may lead to aspect ratio distortion in both     more memory-intensive so we could not use as many layers).
the input crop and in the (x, y) coordinates used to gener-       The Transformer model we consider has the same architec-
ate the position encoding. In early experiments, we tried         ture as the latent Transformer of the Perceiver, differing only
using image coordinates rather than crop coordinates as           in hyperparameters (we swept each model independently),
the basis of the position encoding, but we found that this        for more details please consult the Appendix. Note that
led to model overfitting. We suspect that this occurs be-         state-of-the art on ImageNet without pretraining was 86.5%
cause the Perceiver’s architecture may allow it to memorize       top-1 accuracy at submission (Brock et al., 2021).
training-set image by latching onto a small number of input       Permuted ImageNet. To evaluate how important domain-
pixels, if they are always associated with the same (RGB,         specific assumptions about grid structure are to the perfor-
position) feature. By using crops, we effectively introduce       mance of the benchmark methods, we evaluate all methods
augmentation in both position and aspect ratio, which breaks      on permuted ImageNet. To generate permutations, we use a
correlations between RGB values and position features and         single, shared permutation pattern for all images. The per-
makes it much harder to associate an image label with a           mutation is performed after position features are generated.
small number of pixels.                                           We make this choice because it still allows each network
Optimization and hyperparameters. Although it is typi-            to infer the spatial relationship between points (using the
cal to train convolutional networks on ImageNet using SGD,        position encoding), but prevents the network from using an

## Page 7

Perceiver: General Perception with Iterative Attention




Figure 3. Attention maps from the first, second, and eighth (final) cross-attention layers of a model on ImageNet with 8 cross-attention
modules. Cross-attention modules 2-8 share weights in this model. Row 1: Original image and close-ups of one attention map from each
of these layers. Rows 2-4: Overview of the attention maps of the cross-attention modules. Attention maps appear to scan the input image
using tartan-like patterns at a range of spatial frequencies. The visualized attention maps are not overlaid on the input image: any apparent
image structure is present in the attention map itself (the dog is clearly visible in several of the first module’s attention maps).

architectural inductive bias to do so. In other words, under             of Table 2. The position encoding used here is initialized
these conditions, networks that use 2D convolutions cannot               randomly and trained end-to-end along with the network
exploit the local neighorhood structure of inputs to reason              (using the same initialization type used for the latent array’s
about space, but must reason in terms of features, just like             position encoding, see Appendix Sec. C). Because the posi-
structure-agnostic architectures like Transformers and Per-              tion encodings used here are unaware of the structure of the
ceivers. The results of this experiment are shown in Table 2.            input, it makes no difference whether inputs are permuted
As the Transformer and Perceiver effectively treat any input             before or after the position encoding is constructed. We
as a permuted input, their results are not affected, but we              found that the network with 8 cross-attends had stability is-
find that the performance of both ViT and ResNet suffer                  sues when learned position encodings are used, so we report
dramatically after permutation, even though these models                 results from a network with a single cross-attend.
have access to position encodings. Both of these models still
                                                                         On the face of it, this experiment may appear contrived –
perform far above chance, suggesting they are able to rea-
                                                                         we know the grid structure, so why don’t we use it? But
son in terms of position features. ViT is more stable under
                                                                         the permuted settings provides a convenient model of the
permutation than the ResNet model: this is likely because
                                                                         challenges presented by modalities that are challenging and
ViT uses a single 2D convolution layer with a fairly large
                                                                         large-scale (like ImageNet) but aren’t naturally mapped
receptive field (16 × 16 = 256 pixels) followed by a Trans-
                                                                         to a 2D grid (e.g. point clouds, olfactory inputs, touch
former, while ResNet-50 uses an initial convolution with a
                                                                         inputs, Lidar, etc.) or that include modalities that don’t
relatively small receptive field (7 × 7 = 49 pixels) and an
                                                                         share a common grid (e.g. images + language, video +
architecture essentially entirely composed of convolutions.
                                                                         audio, somatosensory inputs + motor feedback, etc.).
The Perceiver architecture itself makes no assumptions
                                                                         Attention maps. Fig. 3 visualizes the attention maps at
about the spatial structure of its input, but the Fourier fea-
                                                                         several cross-attention modules for a sample image from
tures position encoding we use by default does. By replacing
                                                                         ImageNet (we include additional results in the Appendix).
these features with a fully learned, 128-dimensional position
                                                                         Each attention map shows the output of the QK T opera-
encoding, we can evaluate the performance of a Perceiver
                                                                         tion at each of the model’s 512 latent indices and each input
with no knowledge of the spatial structure of the inputs.
                                                                         pixel. We visualize attention maps before the softmax, as the
The results of this experiment are shown in the bottom row

## Page 8

Perceiver: General Perception with Iterative Attention

                    Model / Inputs                                                   Audio     Video     A+V
                    Benchmark (Gemmeke et al., 2017)                                 31.4      -         -
                    Attention (Kong et al., 2018)                                    32.7      -         -
                    Multi-level Attention (Yu et al., 2018)                          36.0      -         -
                    ResNet-50 (Ford et al., 2019)                                    38.0      -         -
                    CNN-14 (Kong et al., 2020)                                       43.1      -         -
                    CNN-14 (no balancing & no mixup) (Kong et al., 2020)             37.5      -         -
                    G-blend (Wang et al., 2020c)                                     32.4      18.8      41.8
                    Attention AV-fusion (Fayek & Kumar, 2020)                        38.4      25.7      46.2
                    Perceiver (raw audio)                                            38.3      25.8      43.5
                    Perceiver (mel spectrogram)                                      38.4      25.8      43.2
                    Perceiver (mel spectrogram - tuned)                              -         -         44.2

              Table 3. Perceiver performance on AudioSet, compared to state-of-the-art models (mAP, higher is better).

softmax outputs are very sparse and hard to interpret. This         Audio only. We use audio sampled at 48Khz resulting in
model uses unshared weights in its initial cross-attention,         61,440 audio samples over 1.28s of video. We experimented
but shares weights for all subsequent layers. The initial           with two settings: in the first we divide the raw signal into
and later cross-attention layers produce qualitatively differ-      segments of 128 elements, for a total of 480 128-d vectors
ent attention maps: while the early modules shows clear             and input these to the Perceiver; the second setting uses a
traces of the input image (the dog pops out in many atten-          mel spectrogram resulting in 4800 inputs to the Perceiver,
tion maps), the attention maps of later modules manifest as         once flattened. As augmentations, for raw audio we simply
high-frequency plaid lattices. While the attention maps for         sample in time, consistently with the video sampling. For
modules 2 and 7 show similar structure, the specific details        spectrograms we use also specaugment (Park et al., 2019).
of corresponding maps do vary, which suggests the net-
                                                                    Video. A full 32 frame clip at 224x224 resolution has more
work attends to different sets of pixels at subsequent stages.
                                                                    than 2 million pixels. We experimented using tiny space-
The banded, variable-frequency structure of the attention
                                                                    time patches with dimensions 2x8x8, resulting in a total
maps appears to reflect the spatial frequency structure of
                                                                    of 12,544 inputs to the Perceiver. We compute Fourier
the Fourier feature position encodings used on ImageNet.
                                                                    features for horizontal, vertical and time coordinates (scaled
This tartan-like pattern is not present in networks with fully
                                                                    to [-1, 1]), and concatenated them with the RGB values.
learned position encodings, suggesting it is at least in part
                                                                    We use the same model as in the audio experiments but
due to the Fourier features.
                                                                    now taking space-time patches as input rather than audio.
                                                                    We performed color augmentation, inception-type resizing,
4.2. Audio and video – AudioSet                                     randomly flipping, and cropped to 224x224 resolution.
We experimented with audio event classification in video            Audio + video. In this experiment we feed the Perceiver
using AudioSet (Gemmeke et al., 2017), a large dataset with         both the 12,544 space-time patches and either 480 raw audio
1.7M 10s long training videos and 527 classes. Videos may           vectors or 4,800 spectrogram values. Since modalities are
have multiple labels so we use a sigmoid cross entropy loss         fused at input, audio and video inputs need to have the same
and evaluate using mean average precision (mAP). We eval-           number of channels. We achieve this by concatenating a
uate the Perceiver using audio (using either the raw audio          learned, modality-specific encoding to each input. As video
waveform or mel spectrogram), video, and audio + video as           has more channels, we use an embedding of size 4 for video
inputs. We sample 32-frame clips (1.28s at 25fps) in train-         inputs and make the audio encoding as large as necessary
ing; for evaluation we split the videos into 16 overlapping         for the input channels between the two input arrays. This
32-frame clips, covering the whole 10s, and average the             encoding doubles as a modality-specific position encoding
scores. We train models for 100 epochs.                             (as discussed in Sec. 3.2), and we found it worked better
Given the scale of the dataset we used a faster version of the      than simply passing the audio encoding through a linear
ImageNet model with only 2 attention iterations instead of          layer to match the video. Another thing that proved useful
8, but 8 self-attention layers per Transformer block instead        was video dropout – entirely zeroing out the video stream
of 6. We omit weight sharing to compensate for the smaller          during training with some probability – a 30% probability
size. We experimented briefly with temporal unrolling – e.g.        for each example in each batch worked well. This may
processing one frame per cross-attend – and found that it           help the network to not overfit to video: these inputs pro-
worked well and efficiently for video, but hurt performance         vide a larger but less discriminative signal on Audioset. We
for audio. Audio may require longer attention context.              observed a more than 3% improvement by using this proce-

## Page 9

Perceiver: General Perception with Iterative Attention

dure; without it the spectrogram-based model scored 39.9%                                                      Accuracy
mAP (vs. 43.2%) and the raw audio model scored 39.7%                       PointNet++ (Qi et al., 2017)        91.9
(vs. 43.5%). After the ICML camera-ready deadline we                       ResNet-50 (FF)                      66.3
tuned the spectrogram model further, and improved results                  ViT-B-2 (FF)                        78.9
to 44.2 by turning off specaugment and also dropping the                   ViT-B-4 (FF)                        73.4
spectrogram modality with 10% probability.                                 ViT-B-8 (FF)                        65.3
                                                                           ViT-B-16 (FF)                       59.6
Results. Table 3 shows that the Perceiver obtains near state-
                                                                           Transformer (44x44)                 82.1
of-the-art results on both video- and audio-only experiments.
                                                                           Perceiver                           85.7
On raw audio the Perceiver gets 38.4, better than most Con-
vNet models except CNN-14 (Kong et al., 2020) which uses         Table 4. Top-1 test-set classification accuracy (in %) on Model-
extra AugMix (Hendrycks et al., 2019) and class-balances         Net40. Higher is better. We report best result per model class,
the data – we hope to incorporate this in future work. With-     selected by test-set score. There are no RGB features nor a natural
out these improvements the CNN-14 model does slightly            grid structure on this dataset. We compare to the generic baselines
worse than the Perceiver (37.5 mAP). Most previous meth-         considered in previous sections with Fourier feature encodings of
ods use spectrograms as input but we find we can obtain          positions, as well as to a specialized model: PointNet++ (Qi et al.,
similar performance even when using raw audio.                   2017). PointNet++ uses extra geometric features and performs
                                                                 more advanced augmentations that we did not consider here and
Audio+video fusion leads to solid improvements over single       are not used for the models in blue.
modalities (and outperforms specialized fusion optimization
approaches (Wang et al., 2020c)) but is still lower than the     more sophisticated data augmentation / feature engineering
state-of-the-art approach that uses separate models with late    procedures, including fitting surfaces to the point clouds
fusion (Fayek & Kumar, 2020). We will investigate this in        and using face normals as additional points (Qi et al., 2017).
future work. We visualize video and audio attention maps         Here we are mostly interested in comparing to more generic
in Appendix Sec. E.                                              models such as the ImageNet baselines and to assess how
                                                                 the various models deal with data that does not conform to
4.3. Point clouds – ModelNet40                                   a grid. Results of the Perceiver compared to the baselines
ModelNet40 (Wu et al., 2015) is a dataset of point clouds        are shown in Tab. 4. We arrange each point cloud into a 2D
derived from 3D triangular meshes spanning 40 object cate-       grid randomly, then feed it through each model. For ViT we
gories. The task is to predict the class of each object, given   varied the size of the patch size used at input.
the coordinates of ∼ 2000 points in 3D space. ModelNet is
small compared to other datasets used in our experiments:        5. Discussion
it has 9,843 training examples and 2,468 testing examples.
To apply our model, we first preprocess point clouds by          We have presented the Perceiver, a Transformer-based
zero-centering them. To augment in training we apply ran-        model that scales to more than a hundred thousand inputs.
dom per-point scaling (between 0.99 and 1.01) followed by        This opens new avenues for general perception architec-
zero-mean and unit-cube normalization. We also explored          tures that make few assumptions about their inputs and that
random per-point translation (between -0.02 and 0.02) and        can handle arbitrary sensor configurations, while enabling
random point-cloud rotation, but we found this did not im-       fusion of information at all levels.
prove performance.                                               With great flexibility comes great overfitting, and many of
We used an architecture with 2 cross-attentions and 6 self-      our design decisions were made to mitigate this. In future
attention layers for each block and otherwise used the same      work, we would like to pre-train our image classification
architectural settings as ImageNet. We used a higher max-        model on very large scale data (Dosovitskiy et al., 2021). We
imum frequency than for image data to account for the            obtain strong results on the large AudioSet dataset, which
irregular sampling structure of point clouds - we used a max     has 1.7M examples and where the Perceiver performed com-
frequency of 1120 (10× the value used on ImageNet). We           petitively with strong and recent state-of-the-art entries on
obtained the best results using 64 frequency bands, and we       audio, video and both combined. On ImageNet the model
noticed that values higher than 256 generally led to more        performs on par with ResNet-50 and ViT. When comparing
severe overfitting. We used a batch size of 512 and trained      these models across all different modalities and combina-
with LAMB with a constant learning rate of 1 × 10−3 : mod-       tions considered in the paper, the Perceiver does best overall.
els saturated in performance within 50,000 training steps.       While we reduced the amount of modality-specific prior
Note that state-of-the-art methods on this benchmark are         knowledge in the model, we still employ modality-specific
quite small and specialized and typically perform much           augmentation and position encoding. End-to-end modality-
                                                                 agnostic learning remains an interesting research direction.

## Page 10

Perceiver: General Perception with Iterative Attention

Acknowledgements                                                    of IEEE Conference on Computer Vision and Pattern
                                                                    Recognition Workshops (CVPRW), 2004.
We are grateful to Sander Dieleman and Matt Botvinick for
reviewing drafts of the paper, to Adrià Recasens Continente      Bradbury, J., Frostig, R., Hawkins, P., Johnson, M. J., Leary,
and Luyu Wang for help with AudioSet (especially Luyu for           C., Maclaurin, D., Necula, G., Paszke, A., VanderPlas, J.,
identifying an evaluation bug we had), and to Chris Burgess,        Wanderman-Milne, S., and Zhang, Q. JAX: composable
Fede Carnevale, Mateusz Malinowski, Loı̈c Matthey, David            transformations of Python+NumPy programs, 2018. URL
Pfau, Adam Santoro, Evan Shelhamer, Greg Wayne, Chen                http://github.com/google/jax.
Yan, Daniel Zoran and others at DeepMind for helpful con-
versations and suggestions. We thank Irwan Bello, James           Brock, A., De, S., Smith, S. L., and Simonyan, K. High-
Betker, Andreas Kirsch, Christian Szegedy, Weidi Xie and            performance large-scale image recognition without nor-
others for comments on an earlier draft.                            malization. arXiv preprint arXiv:2102.06171, 2021.

                                                                  Bronstein, M., Bruna, J., LeCun, Y., Szlam, A., and Van-
References                                                          dergheynst, P. Geometric deep learning: Going beyond
Adelson, E. H. and Bergen, J. R. Spatiotemporal energy              Euclidean data. IEEE Signal Processing Magazine, 34
  models for the perception of motion. Journal of the               (4):18–42, 2017.
 Optical Society of America A, 2(2):284–299, 1985.
                                                                  Carion, N., Massa, F., Synnaeve, G., Usunier, N., Kirillov,
Alayrac, J.-B., Recasens, A., Schneider, R., Arandjelović,         A., and Zagoruyko, S. End-to-end object detection with
  R., Ramapuram, J., De Fauw, J., Smaira, L., Dieleman,             Transformers. In Proceedings of European Conference
  S., and Zisserman, A. Self-supervised multimodal ver-             on Computer Vision (ECCV), 2020.
  satile networks. In Proceedings of Neural Information
  Processing Systems (NeurIPS), 2020.                             Carreira, J., Agrawal, P., Fragkiadaki, K., and Malik, J.
                                                                    Human pose estimation with iterative error feedback. In
Arandjelovic, R. and Zisserman, A. Objects that sound.              Proceedings of IEEE Conference on Computer Vision and
  In Proceedings of the European conference on computer             Pattern Recognition (CVPR), 2016.
  vision (ECCV), 2018.
                                                                  Chen, M., Radford, A., Child, R., Wu, J., Jun, H., Luan,
Ba, J. L., Kiros, J. R., and Hinton, G. E. Layer normalization.     D., and Sutskever, I. Generative pretraining from pixels.
  arXiv preprint arXiv:1607.06450, 2016.                            In Proceedings of International Conference on Machine
Babuschkin, I., Baumli, K., Bell, A., Bhupatiraju, S., Bruce,       Learning (ICML), 2020a.
  J., Buchlovsky, P., Budden, D., Cai, T., Clark, A., Dani-       Chen, Y.-C., Li, L., Yu, L., El Kholy, A., Ahmed, F., Gan,
  helka, I., Fantacci, C., Godwin, J., Jones, C., Hennigan,         Z., Cheng, Y., and Liu, J. UNITER: Learning UNiversal
  T., Hessel, M., Kapturowski, S., Keck, T., Kemaev, I.,            Image-TExt Representations. In Proceedings of European
  King, M., Martens, L., Mikulik, V., Norman, T., Quan,             Conference on Computer Vision (ECCV), 2020b.
  J., Papamakarios, G., Ring, R., Ruiz, F., Sanchez, A.,
  Schneider, R., Sezener, E., Spencer, S., Srinivasan, S.,        Child, R., Gray, S., Radford, A., and Sutskever, I. Gener-
  Stokowiec, W., and Viola, F. The DeepMind JAX Ecosys-             ating long sequences with sparse Transformers. arXiv
  tem, 2020. URL http://github.com/deepmind.                        preprint arXiv:1904.10509, 2019.
Bahdanau, D., Cho, K., and Bengio, Y. Neural machine              Choromanski, K., Likhosherstov, V., Dohan, D., Song, X.,
  translation by jointly learning to align and translate. In        Gane, A., Sarlos, T., Hawkins, P., Davis, J., Mohiuddin,
  Proceedings of International Conference on Learning               A., Kaiser, L., Belanger, D., Colwell, L., and Weller, A.
  Representations (ICLR), 2015.                                     Rethinking attention with Performers. In Proceedings of
Bello, I., Zoph, B., Vaswani, A., Shlens, J., and Le, Q. V.         International Conference on Learning Representations
  Attention augmented convolutional networks. In Pro-               (ICLR), 2021.
  ceedings of IEEE International Conference on Computer
                                                                  Cireşan, D. C., Meier, U., Masci, J., Gambardella, L. M.,
  Vision (ICCV), 2019.
                                                                    and Schmidhuber, J. High-performance neural networks
Beltagy, I., Peters, M. E., and Cohan, A.        Long-              for visual object classification. Technical report, IDSIA,
  former: The long-document Transformer. arXiv preprint             2011.
  arXiv:2004.05150, 2020.
                                                                  Cohen, T. and Welling, M. Group equivariant convolutional
Borenstein, E., Sharon, E., and Ullman, S. Combining                networks. In Proceedings of International Conference on
  top-down and bottom-up segmentation. In Proceedings               Machine Learning (ICML), 2016.

## Page 11

Perceiver: General Perception with Iterative Attention

Cordonnier, J.-B., Loukas, A., and Jaggi, M. On the rela-         Ford, L., Tang, H., Grondin, F., and Glass, J. R. A deep
  tionship between self-attention and convolutional layers.         residual network for large-scale acoustic scene analysis.
  In Proceedings of International Conference on Learning            In Proceedings of Interspeech, pp. 2568–2572, 2019.
  Representations (ICLR), 2020.
                                                                  Fukushima, K. Neocognitron: A self-organizing neural
Correia, G. M., Niculae, V., and Martins, A. F. Adaptively          network model for a mechanism of pattern recognition
  sparse Transformers. In Conference on Empirical Meth-             unaffected by shift in position. Biological Cybernetics,
  ods in Natural Language Processing (EMNLP), 2019.                 (36):193—-202, 1980.

Cubuk, E. D., Zoph, B., Shlens, J., and Le, Q. V. Ran-            Gehring, J., Auli, M., Grangier, D., Yarats, D., and Dauphin,
  daugment: Practical automated data augmentation with a            Y. N. Convolutional sequence to sequence learning. In
  reduced search space. In Proceedings of IEEE Conference           Proceedings of International Conference on Machine
  on Computer Vision and Pattern Recognition Workshops              Learning (ICML), 2017.
 (CVPRW), 2020.                                                   Gemmeke, J. F., Ellis, D. P., Freedman, D., Jansen, A.,
Dai, Z., Yang, Z., Yang, Y., Carbonell, J., Le, Q. V., and          Lawrence, W., Moore, R. C., Plakal, M., and Ritter, M.
  Salakhutdinov, R. Transformer-XL: Attentive language              Audio Set: An ontology and human-labeled dataset for
  models beyond a fixed-length context. In Annual Meet-             audio events. In IEEE International Conference on Acous-
  ings of the Association for Computational Linguistics,            tics, Speech and Signal Processing (ICASSP), 2017.
  2019.                                                           Girdhar, R., Carreira, J., Doersch, C., and Zisserman, A.
                                                                    Video action Transformer network. In Proceedings of
Dehghani, M., Gouws, S., Vinyals, O., Uszkoreit, J., and
                                                                    IEEE Conference on Computer Vision and Pattern Recog-
  Kaiser, L. Universal Transformers. In Proceedings of
                                                                    nition (CVPR), 2019.
  International Conference on Learning Representations
 (ICLR), 2019.                                                    Goyal, A., Didolkar, A., Lamb, A., Badola, K., Ke,
                                                                    N. R., Rahaman, N., Binas, J., Blundell, C., Mozer,
Deng, J., Dong, W., Socher, R., Li, L.-J., Li, K., and Fei-Fei,     M., and Bengio, Y. Coordination among neural mod-
  L. ImageNet: A large-scale hierarchical image database.           ules through a shared global workspace. arXiv preprint
  In Proceedings of IEEE Conference on Computer Vision              arXiv:2103.01197, 2021.
  and Pattern Recognition (CVPR), 2009.
                                                                  Graves, A., Mohamed, A., and Hinton, G. Speech recog-
Devlin, J., Chang, M.-W., Lee, K., and Toutanova, K. BERT:          nition with deep recurrent neural networks. In IEEE In-
  Pre-training of deep bidirectional Transformers for lan-          ternational Conference on Acoustics, Speech and Signal
  guage understanding. In Annual Conference of the North            Processing (ICASSP), 2013.
  American Chapter of the Association for Computational
  Linguistics (NAACL), 2019.                                      Graves, A., Wayne, G., and Danihelka, I. Neural Turing
                                                                    machines. arXiv preprint arXiv:1410.5401, 2014.
Dosovitskiy, A., Beyer, L., Kolesnikov, A., Weissenborn,
  D., Zhai, X., Unterthiner, T., Dehghani, M., Minderer, M.,      Guo, M.-H., Cai, J.-X., Liu, Z.-N., Mu, T.-J., Martin, R. R.,
  Heigold, G., Gelly, S., et al. An image is worth 16x16            and Hu, S.-M. Pct: Point Cloud Transformer. arXiv
 words: Transformers for image recognition at scale. In             preprint arXiv:2012.09688, 2020.
 Proceedings of International Conference on Learning              He, K., Zhang, X., Ren, S., and Sun, J. Deep residual
 Representations (ICLR), 2021.                                      learning for image recognition. In Proceedings of IEEE
Esteves, C., Allen-Blanchette, C., Makadia, A., and Dani-           Conference on Computer Vision and Pattern Recognition
  ilidis, K. Learning SO(3) equivariant representations with       (CVPR), 2016.
  spherical CNNs. In Proceedings of European Conference           Hendrycks, D. and Gimpel, K. Gaussian error linear units
  on Computer Vision (ECCV), 2018.                                  (GELUs). arXiv preprint arXiv:1606.08415, 2016.
Fayek, H. M. and Kumar, A. Large scale audiovisual learn-         Hendrycks, D., Mu, N., Cubuk, E. D., Zoph, B., Gilmer,
  ing of sounds with weakly labeled data. In Proceedings of         J., and Lakshminarayanan, B. AugMix: A simple data
  International Joint Conference on Artificial Intelligence,        processing method to improve robustness and uncertainty.
  2020.                                                             arXiv preprint arXiv:1912.02781, 2019.
Felleman, D. J. and Essen, D. C. V. Distributed hierarchi-        Ho, J., Kalchbrenner, N., Weissenborn, D., and Salimans, T.
  cal processing in the primate cerebral cortex. Cerebral           Axial attention in multidimensional Transformers. arXiv
  Cortex, 1(1):1–47, 1991.                                          preprint arXiv:1912.12180, 2019.

## Page 12

Perceiver: General Perception with Iterative Attention

Hochreiter, S. and Schmidhuber, J. Long short-term memory.       Kumar, M. P., Ton, P., and Zisserman, A. Obj cut. In
  Neural computation, 9(8):1735–1780, 1997.                       Proceedings of IEEE Conference on Computer Vision
                                                                   and Pattern Recognition (CVPR), 2005.
Hu, P. and Ramanan, D. Bottom-up and top-down reasoning
  with hierarchical rectified gaussians. In Proceedings of       Lan, Z., Chen, M., Goodman, S., Gimpel, K., Sharma, P.,
  IEEE Conference on Computer Vision and Pattern Recog-            and Soricut, R. Albert: A lite BERT for self-supervised
  nition (CVPR), 2016.                                             learning of language representations. In Proceedings of
                                                                   International Conference on Learning Representations
Kaiser, L., Gomez, A. N., Shazeer, N., Vaswani, A., Parmar,        (ICLR), 2020.
  N., Jones, L., and Uszkoreit, J. One model to learn them
  all. arXiv preprint arXiv:1706.05137, 2017.                    LeCun, Y., Bottou, L., Bengio, Y., and Haffner, P. Gradient-
                                                                   based learning applied to document recognition. Proceed-
Kandel, E., Schwartz, J., Jessell, T., Siegelbaum, S., and         ings of the IEEE, 86(11):2278–2324, 1998.
  Hudspeth, A. Principles of Neural Science. McGraw-Hill
                                                                 LeCun, Y., Bengio, Y., and Hinton, G. Deep learning. Na-
  Education, Fifth edition, 2012.
                                                                   ture, 521(7553):436–444, 2015.
Kant, I. Critique of Pure Reason. 1781.                          Lee, J., Lee, Y., Kim, J., Kosiorek, A., Choi, S., and Teh,
                                                                   Y. W. Set Transformer: A framework for attention-based
Kaplan, J., McCandlish, S., Henighan, T., Brown, T. B.,            permutation-invariant neural networks. In Proceedings of
  Chess, B., Child, R., Gray, S., Radford, A., Wu, J., and         International Conference on Machine Learning (ICML),
  Amodei, D. Scaling laws for neural language models.              2019.
  arXiv preprint arXiv:2001.08361, 2020.
                                                                 Lee, M. A., Zhu, Y., Zachares, P., Tan, M., Srinivasan, K.,
Karpathy, A., Toderici, G., Shetty, S., Leung, T., Sukthankar,     Savarese, S., Fei-Fei, L., Garg, A., and Bohg, J. Making
  R., and Fei-Fei, L. Large-scale video classification with        sense of vision and touch: Learning multimodal repre-
  convolutional neural networks. In Proceedings of IEEE            sentations for contact-rich tasks. IEEE Transactions on
  Conference on Computer Vision and Pattern Recognition            Robotics, 36(3), 2020.
  (CVPR), 2014.
                                                                 Lin, X., Ma, L., Liu, W., and Chang, S.-F. Context-gated
Katharopoulos, A., Vyas, A., Pappas, N., and Fleuret, F.           convolution. In Proceedings of European Conference on
  Transformers are RNNs: Fast autoregressive Transform-            Computer Vision (ECCV), 2020.
  ers with linear attention. In Proceedings of International
  Conference on Machine Learning (ICML), 2020.                   Locatello, F., Weissenborn, D., Unterthiner, T., Mahendran,
                                                                   A., Heigold, G., Uszkoreit, J., Dosovitskiy, A., and Kipf,
Kitaev, N., Kaiser, L., and Levskaya, A. Reformer: The             T. Object-centric learning with slot attention. In Proceed-
  efficient Transformer. In Proceedings of International           ings of Neural Information Processing Systems (NeurIPS),
  Conference on Learning Representations (ICLR), 2020.             2020.

                                                                 Lollo, V. D., Enns, J. T., and Rensink, R. A. Competition for
Köhler, W. Gestalt psychology. Psychologische Forschung,
                                                                   consciousness among visual events: The psychophysics
  31(1):XVIII–XXX, 1967.
                                                                   of reentrant visual processes. Journal of Experimental
Kong, Q., Xu, Y., Wang, W., and Plumbley, M. D. Audio set          Psychology, 129(4):481–507, 2000.
  classification with attention model: A probabilistic per-      Mildenhall, B., Srinivasan, P. P., Tancik, M., Barron, J. T.,
  spective. In IEEE International Conference on Acoustics,        Ramamoorth, R., and Ng, R. Nerf: Representing scenes
  Speech and Signal Processing (ICASSP), 2018.                    as neural radiance fields for view synthesis. In Pro-
                                                                  ceedings of European Conference on Computer Vision
Kong, Q., Cao, Y., Iqbal, T., Wang, Y., Wang, W., and
                                                                  (ECCV), 2020.
  Plumbley, M. D. Panns: Large-scale pretrained audio
  neural networks for audio pattern recognition. IEEE/ACM        Nyquist, H. Certain topics in telegraph transmission the-
 Transactions on Audio, Speech, and Language Process-              ory. Transactions of the American Institute of Electrical
  ing, 2020.                                                      Engineers, 47(2):617–644, 1928.

Krizhevsky, A., Sutskever, I., and Hinton, G. E. Imagenet        Olshausen, B. A., Anderson, C. H., and Van Essen, D. C. A
  classification with deep convolutional neural networks.          neurobiological model of visual attention and invariant
  Advances in neural information processing systems, 25,           pattern recognition based on dynamic routing of informa-
  2012.                                                            tion. Journal of Neuroscience, 13(11):4700–4719, 1993.

## Page 13

Perceiver: General Perception with Iterative Attention

Park, D. S., Chan, W., Zhang, Y., Chiu, C.-C., Zoph, B.,         Srinivas, A., Lin, T.-Y., Parmar, N., Shlens, J., Abbeel,
  Cubuk, E. D., and Le, Q. V. SpecAugment: A simple data           P., and Vaswani, A. Bottleneck Transformers for visual
  augmentation method for automatic speech recognition.            recognition. arXiv preprint arXiv:2101.11605, 2021.
  In Proceedings of Interspeech, 2019.
                                                                 Stanley, K. O. Compositional pattern producing networks: A
Parmar, N., Vaswani, A., Uszkoreit, J., Kaiser, L., Shazeer,       novel abstraction of development. Genetic programming
  N., Ku, A., and Tran, D. Image Transformer. In Proceed-          and evolvable machines, 8(20):131 – 162, 2007.
  ings of International Conference on Machine Learning
                                                                 Sukhbaatar, S., Grave, E., Bojanowski, P., and Joulin, A.
  (ICML), 2018.
                                                                   Adaptive attention span in Transformers. In Annual Meet-
Peng, H., Pappas, N., Yogatama, D., Schwartz, R., Smith, N.,       ings of the Association for Computational Linguistics,
  and Kong, L. Random feature attention. In Proceedings            2019.
  of International Conference on Learning Representations
                                                                 Sutton, R. The bitter lesson. http://www. incompleteideas.
  (ICLR), 2021.
                                                                   net/IncIdeas/BitterLesson, 2019.
Qi, C. R., Yi, L., Su, H., and Guibas, L. J. PointNet++: Deep    Szegedy, C., Liu, W., Jia, Y., Sermanet, P., Reed, S.,
  hierarchical feature learning on point sets in a metric          Anguelov, D., Erhan, D., Vanhoucke, V., and Rabinovich,
  space. In Proceedings of Neural Information Processing           A. Going deeper with convolutions. In Proceedings of
  Systems (NeurIPS), 2017.                                         IEEE Conference on Computer Vision and Pattern Recog-
Radford, A., Wu, J., Child, R., Luan, D., Amodei, D., and          nition (CVPR), 2015.
  Sutskever, I. Language models are unsupervised multitask       Tancik, M., Srinivasan, P. P., Mildenhall, B., Fridovich-Keil,
  learners. Technical report, OpenAI, 2019.                        S., Raghavan, N., Singhal, U., Ramamoorthi, R., Barron,
                                                                   J. T., and Ng, R. Fourier features let networks learn
Rae, J. W., Potapenko, A., Jayakumar, S. M., Hillier, C., and
                                                                   high frequency functions in low dimensional domains. In
  Lillicrap, T. P. Compressive transformers for long-range
                                                                   Proceedings of Neural Information Processing Systems
  sequence modelling. In Proceedings of International
                                                                   (NeurIPS), 2020.
  Conference on Learning Representations (ICLR), 2020.
                                                                 Tay, Y., Dehghani, M., Bahri, D., and Metzler, D.
Ramachandran, P., Parmar, N., Vaswani, A., Bello, I., Lev-
                                                                   Efficient Transformers: A survey. arXiv preprint
  skaya, A., and Shlens, J. Stand-alone self-attention in
                                                                   arXiv:2009.06732, 2020.
  vision models. In Proceedings of Neural Information
  Processing Systems (NeurIPS), 2019.                            Tay, Y., Bahri, D., Metzler, D., Juan, D.-C., Zhao, Z., and
                                                                   Zheng, C. Synthesizer: Rethinking self-attention in Trans-
Roy, A., Saffar, M., Vaswani, A., and Grangier, D. Efficient       former models. In Proceedings of International Confer-
  content-based sparse attention with routing Transformers.        ence on Machine Learning (ICML), 2021a.
  In Transactions of the Association for Computational
  Linguistics (TACL), 2020.                                      Tay, Y., Dehghani, M., Abnar, S., Shen, Y., Bahri, D., Pham,
                                                                   P., Rao, J., Yang, L., Ruder, S., and Metzler, D. Long
Santoro, A., Faulkner, R., Raposo, D., Rae, J., Chrzanowski,       Range Arena: A benchmark for efficient Transformers.
  M., Weber, T., Wierstra, D., Vinyals, O., Pascanu, R., and       In Proceedings of International Conference on Learning
  Lillicrap, T. Relational recurrent neural networks. In           Representations (ICLR), 2021b.
  Proceedings of Neural Information Processing Systems
  (NeurIPS), 2018.                                               Touvron, H., Cord, M., Douze, M., Massa, F., Sablayrolles,
                                                                   A., and Jégou, H. Training data-efficient image Trans-
Shi, J. and Malik, J. Normalized cuts and image segmenta-          formers & distillation through attention. arXiv preprint
  tion. IEEE Transactions on Pattern Analysis and Machine          arXiv:2012.12877, 2020.
  Intelligence, 22(8):888–905, 2000.
                                                                 Tran, D., Bourdev, L., Fergus, R., Torresani, L., and Paluri,
Simoncelli, E. P. and Heeger, D. J. A model of neuronal            M. Learning spatiotemporal features with 3D convolu-
  responses in visual area MT. Vision Research, 38(5):             tional networks. In Proceedings of IEEE International
  743–761, 1998.                                                   Conference on Computer Vision (ICCV), 2015.

Simonyan, K. and Zisserman, A. Very deep convolutional           Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones,
  networks for large-scale image recognition. In Proceed-          L., Gomez, A. N., Kaiser, L., and Polosukhin, I. Attention
  ings of International Conference on Learning Represen-           is all you need. In Proceedings of Neural Information
  tations (ICLR), 2015.                                            Processing Systems (NeurIPS), 2017.

## Page 14

Perceiver: General Perception with Iterative Attention

Wang, H., Zhu, Y., Green, B., Adam, H., Yuille, A., and         Ye, Z., Guo, Q., Gan, Q., Qiu, X., and Zhang, Z. BP-
 Chen, L.-C. Axial-DeepLab: Stand-alone axial-attention           Transformer: Modelling long-range context via binary
 for panoptic segmentation. In Proceedings of European            partitioning. arXiv preprint arXiv:1911.04070, 2019.
 Conference on Computer Vision (ECCV), 2020a.
                                                                You, Y., Li, J., Reddi, S., Hseu, J., Kumar, S., Bhojana-
Wang, H., Zhu, Y., Adam, H., Yuille, A., and Chen, L.-C.          palli, S., Song, X., Demmel, J., Keutzer, K., and Hsieh,
 Max-deeplab: End-to-end panoptic segmentation with               C.-J. Large batch optimization for deep learning: Train-
 mask transformers. In Proceedings of IEEE Conference             ing bert in 76 minutes. In Proceedings of International
 on Computer Vision and Pattern Recognition (CVPR),               Conference on Learning Representations (ICLR), 2020.
 2021.
                                                                Yu, C., Barsim, K. S., Kong, Q., and Yang, B. Multi-level at-
Wang, S., Li, B. Z., Khabsa, M., Fang, H., and Ma, H.             tention model for weakly supervised audio classification.
 Linformer: Self-attention with linear complexity. arXiv          In DCASE2018 Workshop on Detection and Classifica-
 preprint arXiv:2006.04768, 2020b.                                tion of Acoustic Scenes and Events, 2018.

Wang, W., Tran, D., and Feiszli, M. What makes training         Zhao, H., Jia, J., and Koltun, V. Exploring self-attention for
 multi-modal classification networks hard? In Proceedings         image recognition. In Proceedings of IEEE Conference
 of the IEEE/CVF Conference on Computer Vision and                on Computer Vision and Pattern Recognition (CVPR),
 Pattern Recognition, pp. 12695–12705, 2020c.                     2020.

Wang, X., Girshick, R., Gupta, A., and He, K. Non-local         Zoran, D., Chrzanowski, M., Huang, P.-S., Gowal, S., Mott,
 neural networks. In Proceedings of IEEE Conference on            A., and Kohli, P. Towards robust image classification us-
 Computer Vision and Pattern Recognition (CVPR), 2018.            ing sequential attention models. In Proceedings of IEEE
                                                                  Conference on Computer Vision and Pattern Recognition
Weston, J., Chopra, S., and Bordes, A. Memory networks.           (CVPR), 2020.
 In Proceedings of International Conference on Learning
 Representations (ICLR), 2015.

Wolfe, J. M., Reinecke, A., and Brawn, P. Why don’t
 we see changes? the role of attentional bottlenecks and
 limited visual memory. Visual Cognition, 14(4–8):749–
 780, 2006.

Wu, B., Xu, C., Dai, X., Wan, A., Zhang, P., Yan, Z.,
 Tomizuka, M., Gonzalez, J., Keutzer, K., and Vajda,
 P. Visual Transformers: Token-based image represen-
 tation and processing for computer vision. arXiv preprint
 arXiv:2006.03677, 2020.

Wu, Z., Song, S., Khosla, A., Yu, F., Zhang, L., Tang, X.,
 and Xiao, J. 3D shapenets: A deep representation for
 volumetric shapes. In Proceedings of IEEE Conference
 on Computer Vision and Pattern Recognition (CVPR),
 2015.

Xiao, F., Lee, Y. J., Grauman, K., Malik, J., and Feicht-
  enhofer, C. Audiovisual slowfast networks for video
  recognition. arXiv preprint arXiv:2001.08740, 2020.

Xiong, Y., Zeng, Z., Chakraborty, R., Tan, M., Fung, G., Li,
  Y., and Singh, V. Nyströmformer: A Nyström-based al-
  gorithm for approximating self-attention. In Proceedings
  of AAAI Conference on Artificial Intelligence, 2021.

Yang, Y., Zhong, Z., Shen, T., and Lin, Z. Convolutional
  neural networks with alternately updated clique. In Pro-
  ceedings of IEEE Conference on Computer Vision and
  Pattern Recognition (CVPR), 2018.

## Page 15

Perceiver: General Perception with Iterative Attention


Appendices                                                        much larger than the task output) and is designed specifi-
                                                                  cally to facilitate the efficient construction of deep, latent
                                                                  Transformers. To use the Set Transformer terminology, a
A. Extended related work                                          Perceiver directly feeds its input to a PMA-like block (or 12
                                                                  of an ISAB-like block) whose output size is relatively large
Efficient attention architectures, cont’d. Several strate-        (e.g. 512) and task-independent rather than determined by
gies have been proposed to gain greater efficiency by modi-       the task; it would be 1 (for classification) if used as pro-
fying the internals of the Transformer’s self-attention mod-      posed in the Set Transformer. This is followed by a very
ule, including using local or patchwise self-attention (Par-      deep stack of (latent) self-attention blocks and a final aver-
mar et al., 2018; Ramachandran et al., 2019; Zhao et al.,         age and project. In other words, Perceivers exploit similar
2020; Sukhbaatar et al., 2019), using non-local, non-dense        primitives to the Set Transformer, but compose them differ-
attention patterns (Ho et al., 2019; Wang et al., 2020a; Belt-    ently, in service of building an architecture with improved
agy et al., 2020; Child et al., 2019; Correia et al., 2019;       scaling properties.
Ye et al., 2019; Roy et al., 2020), approximating or other-
wise simplifying the matrix multiplications used in QKV           Cross-attention and attentional latents. More broadly,
attention (Choromanski et al., 2021; Peng et al., 2021; Ki-       cross-attention has been used to augment Transformer ar-
taev et al., 2020; Xiong et al., 2021; Katharopoulos et al.,      chitectures with attention to the longer-horizon past (Rae
2020; Tay et al., 2021a), or by introducing bottlenecks into      et al., 2020; Dai et al., 2019) and to produce architectures
each module’s computation (Lee et al., 2019; Wang et al.,         that write to and/or read from fixed-size arrays or memories
2020b). The primary contribution of this body of work is a        (Santoro et al., 2018; Goyal et al., 2021), all while keep-
set of modules with similar flexibility to the Transformer’s      ing the cost of each operation linear in the input size. We
densely-connected self-attention block, but at sub-quadratic      use cross-attention to induce a latent space for deep pro-
computational cost (see Tay et al. 2020; 2021b for more           cessing. This can be viewed as a fully attentional, domain-
detailed reviews). The focus of our work is primarily on          agnostic analogue of models that stacks self-attention on
producing an architecture that is efficient as a whole and is     top of convolutional feature maps to perform cheap but
suitable for many domains, rather than improving the com-         global processing on top or in conjunction with otherwise
plexity of the Transformer’s self-attention module itself. In     spatially localized convolutional feature maps (e.g. Carion
this sense, our work is complementary to this large and very      et al. 2020; Locatello et al. 2020; Wang et al. 2021).
interesting body of work, and it is likely that some of these     Global, re-entrant processing. The Perceiver performs
approaches could be used to further increase the Perceiver’s      global computations from the first layer: although contem-
efficiency.                                                       porary architectures typically first process locally, the notion
Relationship to the Set Transformer. The Set Trans-               of building perception systems using global processing has
former work (Lee et al., 2019) introduces two modules             a long history (e.g. Köhler 1967; Shi & Malik 2000). When
(called ISAB for “induced set attention block” and PMA for        inputs grow very large, this may introduce a bandwidth bot-
“pooling by multiheaded attention”), that function similarly      tleneck. By using multiple cross-attentions, the Perceiver
to the cross-attention blocks we use here but are deployed in     can use a form of re-entrant processing to mitigate this ef-
a different manner. ISAB is used to map an input array (inter-    fect, by allowing first-pass processing of an input to feed
preted as a set) to a low-dimensional array and immediately       back and influence how the input is processed in subsequent
map it back to the input space. Stacking these blocks leads       passes. Re-entrant processing of this kind (sometimes re-
to an architecture that scales linearly in compute/memory         ferred to as top-down processing) has a long history in com-
with input size like the Perceiver’s cross-attention module,      puter vision (Borenstein et al., 2004; Kumar et al., 2005;
but without the advantage of the Perceiver’s latent array         Carreira et al., 2016; Hu & Ramanan, 2016; Yang et al.,
(which completely decouples the cost of the latent Trans-         2018; Lin et al., 2020). There is widespread evidence that
former from the input size): a fully-ISAB model scales as         it plays an important role in human vision (e.g. Felleman
O(LM N ), rather than O(M N + LN 2 ), like the Perceiver          & Essen 1991; Olshausen et al. 1993; Lollo et al. 2000),
(where M is the index dimension of the input, N the index         which is characterized by limited bandwidth input streams
dimension of the latent, and L the network depth).                (Wolfe et al., 2006). In the Perceiver, attention to the full
                                                                  set of inputs can be influenced by a latent array produced
PMA is used to map an input array to an output array with a       by previous iterations of the model, allowing the model fo-
sized determined by the task (e.g. 1 point for classification     cus on subsets of inputs that are most promising in a soft
or 4 points for a 4-way clustering task). It is used to map       way (Zoran et al., 2020).
to a target output size and not to induce a latent space. In
contrast, the Perceiver’s latent space has a size that is inde-
pendent of the task (it is a hyperparameter, and typically

## Page 16

Perceiver: General Perception with Iterative Attention
                                               LÈ¡áyÒįŘįºµòµÒ¡y®                                            LÈ¡áyÒįŘįºµòµÒ¡y®


                                     Ğø                                                # cross-attends      Acc.               FLOPs    Params
     Ğø                                                                    Ğø          4                    39.4               173.1B   12.7M
                                                                                       8                    45.3               346.1B   23.8M
                                                                                       12                   OOM                519.2B   34.9M
                                                                                Table 5. Performance of models built from a stack of cross-
                                                                                attention layers with no latent transformers. We do not share
                                                                                weights between cross-attention modules in this experiment. Mod-
      ø                                                                     ø   els with 12 cross-attends run out of memory on the largest device
                                      ø                                         configuration we use (64 TPUs). Results are top-1 validation
ø          Ğø                    ø        Ğø                           ø        Ğø
                                                                                accuracy (in %) on     ø
                                                                                                    ImageNet (higher is better).
     (a) Crop-relative coordinates (b) Image-relative coordinates
                                                                                        # cross-attends      Acc.            FLOPs      Params
    Figure 4. For ImageNet experiments, we generate position encod-                     1 (at start)         76.7            404.3B     41.1M
    ings using [-1, 1]-normalized (x, y)-coordinates drawn from (a)                     1 (interleaved)      76.7            404.3B     42.1M
    crops rather than from (b) the raw images, as we find the latter                    2 (at start)         76.7            447.6B     44.9M
    leads to overfitting.                                                               2 (interleaved)      76.5            447.6B     44.9M
                                                                                        4 (at start)         75.9            534.1B     44.9M
    B. Ablations                                                                        4 (interleaved)      76.5            534.1B     44.9M
                                                                                        8 (at start)         73.7            707.2B     44.9M
    To illustrate the effect of various network hyperparameters,                        8 (interleaved)      78.0            707.2B     44.9M
    we considered a small Perceiver model and swept a num-                      Table 6. Performance as a function of # of cross-attends and their
    ber of options around it. Unlike ConvNets, each module                      arrangement. In “interleaved,” cross-attention layers are spaced
    in a Perceiver-based architecture takes as input the full in-               throughout the network (for re-entrant processing), while in “at
    put byte array. This makes it possible to sweep processing                  start” all cross-attends are placed at the start of the network fol-
    hyperparameters (e.g. depth, capacity, etc.), without reduc-                lowed by all latent self-attend layers. All cross-attention layers
    ing the effective receptive field size of the network as a                  except the initial one are shared, and self-attends are shared as
    whole. The base model did not share either self-attention or                usual (using 8 blocks of 6 self-attention modules). Results are
    cross-attention parameters, used 8 heads per self-attention                 top-1 validation accuracy (in %) on ImageNet (higher is better).
    module, 4 self-attention modules per block, performed 2
                                                                                initializing the position encoding: this value is used for the
    cross-attends per image, and had a latent with an index di-
                                                                                model reported in Tab. 2.
    mension of 512 and a channel dimension 512. We used
    a small batch size of 64 across 32 TPUs to make sure all                    For all FLOPs numbers reported here, we report unfused
    models fit comfortably in memory no matter how extreme                      multiply-adds
    the parameters. We trained all models for 5 million steps
                                                                                All FLOPS reported here give theoretical FLOPS with mul-
    using a similar optimization procedure as in the main paper.
                                                                                tiplies and accumulates counted as separate operations. This
    The results from a hyperparameter sweep centered on this                    is the strategy used in (Kaplan et al., 2020) and elsewhere in
    base architecture are shown in Fig. 5. All results show                     the literature. Note that some other papers in the literature
    top-1 accuracy on ImageNet. Consistent with our other                       report FLOPS using fused multiply-accumulates: using this
    experiments, these results suggest that increasing the size                 strategy will approximately cut our reported figures in half.
    of the model tends to produce better results. The exception
    in this experiment was the number of latent dimensions, as                  C. Architectural details
    the largest model showed signs of overfitting.
                                                                                The Perceiver consists of two modules: a cross-attention
    Similarly, we evaluated the effect of the latent array’s ini-
                                                                                module and a Transformer. In the cross-attention module,
    tialization scale and the parameters of the Fourier frequency
                                                                                inputs are first processed with layer norm (Ba et al., 2016)
    position encoding on ImageNet performance. The results of
                                                                                before being passed through linear layers to produce each of
    this experiment are shown in Fig. 6. These experiments use
                                                                                the query, key, and value inputs to the QKV cross-attention
    the full-sized ImageNet architecture, but were trained with a
                                                                                operation. The queries, keys, and values have the same
    smaller batch size (256) and fewer TPUs (16) (for reasons of
                                                                                number of channels as the minimum of the input channels,
    compute availability). These experiments suggest that stan-
                                                                                which is typically the key/value input (i.e. 261 for ImageNet)
    dard and relatively small values for the initialization scale
                                                                                The output of attention is passed through an additional linear
    are best (values ≥ 1 may lead to instability), and generally
                                                                                layer to project it to the same number of channels in the
    suggest that a higher number of Fourier frequency bands
                                                                                query inputs (so it can be added residually).
    and a higher maximum resolution (up to Nyquist) improve
    performance. We found that a scale of 1.0 worked best for                   The query inputs for the first cross-attention layer (e.g. the

## Page 17

Perceiver: General Perception with Iterative Attention

                                   
                                                    0 E X I R X  M R H I \  H M Q                  
                                                                                                                       0 E X I R X  G L E R R I P  H M Q                  
                                                                                                                                                                                           W I P J  E X X I R H W  T I V  F P S G O            
                                                                                                                                                                                                                                                                   G V S W W  E X X I R H W

                                                                                                                                                                                                                                        


                                                                                                                                                                                                                                        




 8 S T    % G G Y V E G ]
                                                                                                                                                                                                                                        


                                                                                                                                                                                                                                        


                                                                                                                                                                                                                                        


                                                                                                                                                                                                                                        


                                                                                                                                                                                                                                        


                                                                                                                                                                                                                                        
                                                                                                                                                                                                                                                                         




Figure 5. The effect of model hyperparameters, using a scaled-down Perceiver architecture on ImageNet. All plots show top-1 accuracy
(higher is better). Increasing the size of the latent index dimension, the number of self-attends per block, and the number of cross-attends
generally produced better results. Increasing the size of the latent channel dimension helps up to a point, but often leads to overfitting.


left-most latent array in Fig. 1) are learned, per-element                                                                                                                                                                            Valid          Train      Params                       FLOPs
weights with the same shape as the latent array (e.g. for                                                                                                                     No weight sharing                                       72.9           87.7       326.2M                       707.2B
ImageNet, they are a 512 × 1024 array). These function like                                                                                                                   W/ weight sharing                                       78.0           79.5       44.9M                        707.2B
learned position encodings in the Transformer literature or
like a learned initial state in the recurrent neural network                                                                                                            Table 7. Weight sharing mitigates overfitting and leads to better
(RNN) literature. The latent array is randomly initialized                                                                                                              validation performance on ImageNet. We show results (top-1 accu-
using a truncated normal distribution with mean 0, standard                                                                                                             racy) for the best-performing ImageNet architecture (reported in
deviation 0.02, and truncation bounds [-2, 2]. Network                                                                                                                  Tables 1-2 of the main paper) on train and validation sets. This ar-
performance is fairly robust to the scale of this initialization                                                                                                        chitecture uses 8 cross-attends and 6 blocks per latent Transformer.
(see Fig. 6, left facet).                                                                                                                                               The model labeled “W/ weight sharing” shares weights between
                                                                                                                                                                        cross-attention modules 2-8 and between the corresponding blocks
In the self-attention block, inputs are processed with layer                                                                                                            of all latent Transformers. The first cross-attention module uses its
norm and passed through query, key, and value layers before                                                                                                             own, unshared weights.
being used to compute QKV self-attention. The output is
passed through another linear layer.                                                                                                                                    Transformer has a fully residual design, and its input is al-
Each cross-attention and self-attention block is followed by                                                                                                            ways added to its output for further processing. This applies
a dense (multi-layer Perceptron) block. In the dense block,                                                                                                             to cross-attention modules as well: the latent component of
inputs are processed with layer norm, passed through a lin-                                                                                                             the input is added to its output. We give details on the hy-
ear layer, activated with a GELU nonlinearity (Hendrycks                                                                                                                perparameters used on different datasets in the main paper.
& Gimpel, 2016), and passed through a final linear layer.
We used dropout throughout the network in earlier experi-                                                                                                               D. Position encodings and Fourier features
ments, but we found this led to degraded performance, so
no dropout is used.                                                                                                                                                     Crop-relative coordinates. As described in the main paper,
                                                                                                                                                                        we found that generating position coordinates using cropped
All linear layers (including query, key, and value layers                                                                                                               data rather than on the raw data was important to prevent
and dense block layers) preserve the dimensionality of their                                                                                                            excessive overfitting. We illustrate the cropping procedure
inputs and are tiled over input index dimensions (i.e. applied                                                                                                          on ImageNet in Fig. 4.
as a 1 × 1 convolution).
                                                                                                                                                                        Fourier feature parameterizations. We choose the
To produce output logits, we average the output of the final                                                                                                            Fourier feature parameterization described in section 3.2
latent self-attention module over the index dimension. This                                                                                                             of the paper to allow us to intuitively set the maximum
produces a single global summary vector, which we then                                                                                                                  band when the sample rate of the input signal is regular and
project to the number of target classes using a single linear                                                                                                           known. By setting the number of bands independently, we
layer. This is the process used by e.g. ResNets to convert a                                                                                                            allow it be easily controlled in line with a computational
convolutional feature map to logits (He et al., 2016).                                                                                                                  budget: we generally found that more bands helped for a
As with other Transformer architectures, the Perceiver’s                                                                                                                given architecture (assuming it fits in memory). For signals
                                                                                                                                                                        with irregular or very fine sampling, such as ModelNet40

## Page 18

Perceiver: General Perception with Iterative Attention

                                       
                                                        0 E X I R X  M R M X   W G E P I                 
                                                                                                                         * *    F E R H W                 
                                                                                                                                                                          * *  Q E \   V I W S P Y X M S R


                                                                                                                                                         




       8 S T    % G G Y V E G ]
                                                                                                                                                         



                                                                                                                                                         



                                                                                                                                                         



                                                                                                                                                         
                                                                                                                                                                                             

Figure 6. The effect of latent initialization scale and Fourier feature (FF) position encoding parameters on performance. All plots show
top-1 accuracy (higher is better). The model with initialization scale of 0.1 diverged during training. Generally, increasing the number of
bands and max resolution (up to Nyquist) increased performance. We observed the same effects whether using linearly or logarithmically
spaced position encoding bands.


point clouds, the maximum band can also be treated as a                                                                                spatiotemporal filters, it can adapt its attention to the input
hyperparameter. This is in contrast to the parameterization                                                                            content.
used in NeRF (Mildenhall et al., 2020), which produces very
                                                                                                                                       We visualize audio attention maps by displaying the
high frequencies if a moderate number of bands are used
                                                                                                                                       mel-spectrogram and attention maps as images. Mel-
(e.g. the 64th band would have a frequency of 264 = 1.8e19).
                                                                                                                                       spectrograms are plotted with time plotted on the x- and
Rather than tying the maximum frequency to the number
                                                                                                                                       frequency on the y-axis. Although they are harder to inter-
of bands, our parameterization samples the spectrum more
                                                                                                                                       pret visually than the image attention maps, they appear to
densely as more bands are added. Our parameterization is
                                                                                                                                       share a common structure of Fourier-frequency positional
identical to the parameterization described in the original
                                                                                                                                       banding and content-related modulation.
Transformer paper, except we express each band in terms of
its frequency rather than its wavelength (we find this more
natural in the context of signals like images) and we assume                                                                           F. Notes on changes from the original version
that input positions are in [−1, 1] rather than [0, s) for a
                                                                                                                                       Our Audioset mAP results in the first arXiv version were
sequence of length s.
                                                                                                                                       flawed (and unfortunately higher) so we repeated and ex-
                                                                                                                                       panded those experiments and now provide correct numbers.
E. Audiovisual attention maps                                                                                                          The issue was that when computing AP using the sklearn
                                                                                                                                       package, we passed the matrix of class scores transposed
We visualize video and audio attention maps (respectively)
                                                                                                                                       to what the function expects – hence the number of classes
for the first and second cross-attention module of a multi-
                                                                                                                                       and number of examples were switched.
modal Perceiver model trained on AudioSet using 2x4x4
video patches and 61,440 raw audio samples                                                                                             We have slightly improved the results reported on ImageNet
                                                                                                                                       since the first version by (i) removing dropout, (ii) removing
We visualize video attention maps similarly to static image
                                                                                                                                       a linear layer that was originally (unintentionally) included
attention maps (Fig. 3), but with the addition of a time di-
                                                                                                                                       following the initial latent array, and (iii) averaging before
mension: each column shows the attention to the full image
                                                                                                                                       rather than after projecting when computing the output log-
at a time step of the video. Because this AudioSet Perceiver
                                                                                                                                       its.
takes space-time patches of shape time 2 × height 4 × width
4, the same attention is applied to pairs of subsequent frames.
For visualization purposes, we show every other frame of
the input video and attention maps: each attention map is
applied to two video frames.
All attention maps of this network appear to be sensitive to
both static and dynamic features of the input video. Some at-
tention maps exhibit spatiotemporal structure reminiscent of
the filters seen in spatiotemporal image processing (Adelson
& Bergen, 1985; Simoncelli & Heeger, 1998). Because the
Perceiver uses learned attention rather than a fixed bank of

## Page 19

Perceiver: General Perception with Iterative Attention




Figure 7. Example attention maps from the first cross-attend of an ImageNet network trained with 2D Fourier feature position
encodings.

## Page 20

Perceiver: General Perception with Iterative Attention




Figure 8. Example attention maps from the eighth (final) cross-attend of an ImageNet network trained with 2D Fourier feature position
encodings.

## Page 21

Perceiver: General Perception with Iterative Attention




Figure 9. Example attention maps from the first cross-attend of an ImageNet network trained with 2D Fourier feature position
encodings.

## Page 22

Perceiver: General Perception with Iterative Attention




Figure 10. Example attention maps from the eighth (final) cross-attend of an ImageNet network trained with 2D Fourier feature
position encodings.

## Page 23

Perceiver: General Perception with Iterative Attention




Figure 11. Example attention maps from the first cross-attend of an ImageNet network trained with 2D Fourier feature position
encodings.

## Page 24

Perceiver: General Perception with Iterative Attention




Figure 12. Example attention maps from the eighth (final) cross-attend of an ImageNet network trained with 2D Fourier feature
position encodings.

## Page 25

Perceiver: General Perception with Iterative Attention




Figure 13. Example attention maps from the first (only) cross-attention of an ImageNet network trained with learned position encod-
ings.

## Page 26

Perceiver: General Perception with Iterative Attention




Figure 14. Example attention maps from the first (only) cross-attention of an ImageNet network trained with learned position encod-
ings.

## Page 27

Perceiver: General Perception with Iterative Attention




Figure 15. Example attention maps from the first (only) cross-attention of an ImageNet network trained with learned position encod-
ings.

## Page 28

Perceiver: General Perception with Iterative Attention




Figure 16. Example attention maps from the first cross-attend of an AudioSet network trained on video only.

## Page 29

Perceiver: General Perception with Iterative Attention




Figure 17. Example attention maps from the second (final) cross-attend of an AudioSet network trained on video only.

## Page 30

Perceiver: General Perception with Iterative Attention




Figure 18. Example attention maps from the first cross-attend of an AudioSet network trained on video only.

## Page 31

Perceiver: General Perception with Iterative Attention




Figure 19. Example attention maps from the second (final) cross-attend of an AudioSet network trained on video only.

## Page 32

Perceiver: General Perception with Iterative Attention




Figure 20. Example attention maps from the first cross-attend of an AudioSet network trained on mel-spectrogram only (car).

## Page 33

Perceiver: General Perception with Iterative Attention




Figure 21. Example attention maps from the second (final) cross-attend of an AudioSet network trained on mel-spectrogram only (car).

## Page 34

Perceiver: General Perception with Iterative Attention




Figure 22. Example attention maps from the first cross-attend of an AudioSet network trained on mel-spectrogram only (plane).

## Page 35

Perceiver: General Perception with Iterative Attention




Figure 23. Example attention maps from the second (final) cross-attend of an AudioSet network trained on mel-spectrogram only
(plane).

## Page 36

Perceiver: General Perception with Iterative Attention




Figure 24. Example attention maps from the first cross-attend over the video input subset of an AudioSet network trained on video and
mel-spectrogram.

## Page 37

Perceiver: General Perception with Iterative Attention




Figure 25. Example attention maps from the first cross-attend over the mel-spectrogram input subset of an AudioSet network trained on
video and mel-spectrogram (car).

## Page 38

Perceiver: General Perception with Iterative Attention




Figure 26. Example attention maps from the first cross-attend over the video input subset of an AudioSet network trained on video and
mel-spectrogram.

## Page 39

Perceiver: General Perception with Iterative Attention




Figure 27. Example attention maps from the first cross-attend over the mel-spectrogram input subset of an AudioSet network trained on
video and mel-spectrogram (plane).

## Page 40

Perceiver: General Perception with Iterative Attention




Figure 28. Example attention maps from the second (final) cross-attend over the video input subset of an AudioSet network trained on
video and mel-spectrogram.

## Page 41

Perceiver: General Perception with Iterative Attention




Figure 29. Example attention maps from the second (final) cross-attend over the mel-spectrogram input subset of an AudioSet network
trained on video and mel-spectrogram (car).

## Page 42

Perceiver: General Perception with Iterative Attention




Figure 30. Example attention maps from the second (final) cross-attend over the video input subset of an AudioSet network trained on
video and mel-spectrogram.

## Page 43

Perceiver: General Perception with Iterative Attention




Figure 31. Example attention maps from the second (final) cross-attend over the mel-spectrogram input subset of an AudioSet network
trained on video and mel-spectrogram (plane).
