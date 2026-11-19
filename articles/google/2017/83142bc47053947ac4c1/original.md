# Parallel Multiscale Autoregressive Density Estimation

Source: https://arxiv.org/pdf/1703.03664

## Page 1

Parallel Multiscale Autoregressive Density Estimation


                                                Scott Reed 1 Aäron van den Oord 1 Nal Kalchbrenner 1 Sergio Gómez Colmenarejo 1 Ziyu Wang 1
                                                                                 Dan Belov 1 Nando de Freitas 1


                                                                  Abstract                                    “A yellow bird with a black head, orange eyes and an orange bill.”
                                                                                                              4         8         16         32      256
                                              PixelCNN achieves state-of-the-art results in




arXiv:1703.03664v1 [cs.CV] 10 Mar 2017
                                              density estimation for natural images. Although
                                              training is fast, inference is costly, requiring one
                                                                                                              64                  128
                                              network evaluation per pixel; O(N) for N pix-
                                              els. This can be sped up by caching activations,
                                              but still involves generating each pixel sequen-
                                              tially. In this work, we propose a parallelized
                                              PixelCNN that allows more efficient inference
                                              by modeling certain pixel groups as condition-                  64                       128                   256
                                              ally independent. Our new PixelCNN model
                                              achieves competitive density estimation and or-
                                              ders of magnitude speedup - O(log N) sampling
                                              instead of O(N) - enabling the practical genera-
                                              tion of 512 × 512 images. We evaluate the model
                                              on class-conditional image generation, text-to-
                                                                                                              Figure 1. Samples from our model at resolutions from 4 × 4 to
                                              image synthesis, and action-conditional video                   256 × 256, conditioned on text and bird part locations in the CUB
                                              generation, showing that our model achieves the                 data set. See Fig. 4 and the supplement for more examples.
                                              best results among non-pixel-autoregressive den-
                                              sity models that allow efficient sampling.
                                                                                                              case for WaveNet (Oord et al., 2016; Ramachandran et al.,
                                                                                                              2017). However, even with this optimization, generation is
                                                                                                              still in serial order by pixel.
                                         1. Introduction
                                                                                                              Ideally we would generate multiple pixels in parallel,
                                         Many autoregressive image models factorize the joint dis-            which could greatly accelerate sampling. In the autore-
                                         tribution of images into per-pixel factors:                          gressive framework this only works if the pixels are mod-
                                                                        T
                                                                        Y                                     eled as independent. Thus we need a way to judiciously
                                                           p(x1:T ) =         p(xt |x1:t−1 )            (1)   break weak dependencies among pixels; for example im-
                                                                        t=1                                   mediately neighboring pixels should not be modeled as in-
                                                                                                              dependent since they tend to be highly correlated.
                                         For example PixelCNN (van den Oord et al., 2016b) uses
                                         a deep convolutional network with carefully designed fil-            Multiscale image generation provides one such way to
                                         ter masking to preserve causal structure, so that all factors        break weak dependencies. In particular, we can model cer-
                                         in equation 1 can be learned in parallel for a given image.          tain groups of pixels as conditionally independent given a
                                         However, a remaining difficulty is that due to the learned           lower resolution image and various types of context infor-
                                         causal structure, inference proceeds sequentially pixel-by-          mation, such as preceding frames in a video. The basic idea
                                         pixel in raster order.                                               is obvious, but nontrivial design problems stand between
                                                                                                              the idea and a workable implementation.
                                         In the naive case, this requires a full network evaluation
                                         per pixel. Caching hidden unit activations can be used to            First, what is the right way to transmit global information
                                         reduce the amount of computation per pixel, as in the 1D             from a low-resolution image to each generated pixel of the
                                                                                                              high-resolution image? Second, which pixels can we gen-
                                             1
                                               DeepMind.   Correspondence to:             Scott Reed <reed-
                                         scot@google.com>.                                                    erate in parallel? And given that choice, how can we avoid
                                                                                                              border artifacts when merging sets of pixels that were gen-
                                                                                                              erated in parallel, blind to one another?

## Page 2

Parallel Multiscale Autoregressive Density Estimation

In this work we show how a very substantial portion of the          conditional image generation schemes such as text and spa-
spatial dependencies in PixelCNN can be cut, with only              tial structure to image (Mansimov et al., 2015; Reed et al.,
modest degradation in performance. Our formulation al-              2016b;a; Wang & Gupta, 2016).
lows sampling in O(log N) time for N pixels, instead of
                                                                    The addition of multiscale structure has also been shown
O(N) as in the original PixelCNN, resulting in orders of
                                                                    to be useful in adversarial networks.        Denton et al.
magnitude speedup in practice. In the case of video, in
                                                                    (2015) used a Laplacian pyramid to generate images in a
which we have access to high-resolution previous frames,
                                                                    coarse-to-fine manner. Zhang et al. (2016) composed a
we can even sample in O(1) time, with much better perfor-
                                                                    low-resolution and high-resolution text-conditional GAN,
mance than comparably-fast baselines.
                                                                    yielding higher quality 256 × 256 bird and flower images.
At a high level, the proposed approach can be viewed as a
                                                                    Generator networks can be combined with a trained model,
way to merge per-pixel factors in equation 1. If we merge
                                                                    such as an image classifier or captioning network, to gen-
the factors for, e.g. xi and x j , then that dependency is “cut”,
                                                                    erate high-resolution images via optimization and sam-
so the model becomes slightly less expressive. However,
                                                                    pling procedures (Nguyen et al., 2016). Wu et al. (2017)
we get the benefit of now being able to sample xi and x j in
                                                                    state that it is difficult to quantify GAN performance, and
parallel. If we divide the N pixels into G groups of T pixels
                                                                    propose Monte Carlo methods to approximate the log-
each, the joint distribution can be written as a product of the
                                                                    likelihood of GANs on MNIST images.
corresponding G factors:
                                                                    Both auto-regressive and non auto-regressive deep net-
                             G
                             Y
                                      (g) (1:g−1)                   works have recently been applied successfully to image
                    1:G
                 p(x1:T )=         p(x1:T |x1:T )            (2)    super-resolution. Shi et al. (2016) developed a sub-pixel
                             g=1
                                                                    convolutional network well-suited to this problem. Dahl
Above we assumed that each of the G groups contains ex-             et al. (2017) use a PixelCNN as a prior for image super-
actly T pixels, but in practice the number can vary. In             resolution with a convolutional neural network. Johnson
this work, we form pixel groups from successively higher-           et al. (2016) developed a perceptual loss function useful
resolution views of an image, arranged into a sub-sampling          for both style transfer and super-resolution. GAN variants
pyramid, such that G ∈ O(log N).                                    have also been successful in this domain (Ledig et al., 2016;
                                                                    Sønderby et al., 2017).
In section 3 we describe this group structure implemented
as a deep convolutional network. In section 4 we show               Several other deep, tractable density models have recently
that the model excels in density estimation and can produce         been developed. Real NVP (Dinh et al., 2016) learns
quality high-resolution samples at high speed.                      a mapping from images to a simple noise distribution,
                                                                    which is by construction trivially invertible. It is built
                                                                    from smaller invertible blocks called coupling layers whose
2. Related work                                                     Jacobian is lower-triangular, and also has a multiscale
Deep neural autoregressive models have been applied to              structure. Inverse Autoregressive Flows (Kingma & Sal-
image generation for many years, showing promise as a               imans, 2016) use autoregressive structures in the latent
tractable yet expressive density model (Larochelle & Mur-           space to learn more flexible posteriors for variational auto-
ray, 2011; Uria et al., 2013). Autoregressive LSTMs                 encoders. Autoregressive models have also been combined
have been shown to produce state-of-the-art performance             with VAEs as decoder models (Gulrajani et al., 2016).
in density estimation on large-scale datasets such as Ima-          The original PixelRNN paper (van den Oord et al., 2016a)
geNet (Theis & Bethge, 2015; van den Oord et al., 2016a).           actually included a multiscale autoregressive version, in
Causally-structured convolutional networks such as Pixel-           which PixelRNNs or PixelCNNs were trained at multiple
CNN (van den Oord et al., 2016b) and WaveNet (Oord                  resolutions. The network producing a given resolution im-
et al., 2016) improved the speed and scalability of train-          age was conditioned on the image at the next lower reso-
ing. These led to improved autoregressive models for video          lution. This work is similarly motivated by the usefulness
generation (Kalchbrenner et al., 2016b) and machine trans-          of multiscale image structure (and the very long history of
lation (Kalchbrenner et al., 2016a).                                coarse-to-fine modeling).

Non-autoregressive convolutional generator networks have            Our novel contributions in this work are (1) asymptotically
been successful and widely adopted for image generation             and empirically faster inference by modeling conditional
as well. Instead of maximizing likelihood, Generative Ad-           independence structure, (2) scaling to much higher reso-
versarial Networks (GANs) train a generator network to              lution, (3) evaluating the model on a diverse set of chal-
fool a discriminator network adversary (Goodfellow et al.,          lenging benchmarks including class-, text- and structure-
2014). These networks have been used in a wide variety of           conditional image generation and video generation.

## Page 3

Parallel Multiscale Autoregressive Density Estimation


      1              1                 1      2       1      2               1    2      1      2           1       2     1       2
                                                                             3           3                  3       4     3       4
      1              1                 1      2       1      2               1    2      1      2           1       2     1       2
                                                                             3           3                  3       4     3       4
Figure 2. Example pixel grouping and ordering for a 4 × 4 image. The upper-left corners form group 1, the upper-right group 2, and so
on. For clarity we only use arrows to indicate immediately-neighboring dependencies, but note that all pixels in preceding groups can
be used to predict all pixels in a given group. For example all pixels in group 2 can be used to predict pixels in group 4. In our image
experiments pixels in group 1 originate from a lower-resolution image. For video, they are generated given the previous frames.




A
                   ResNet             Split                          Merge




B
               ResNet, Split       Shallow PixelCNN          Merge               Split                      Merge


Figure 3. A simple form of causal upscaling network, mapping from a K × K image to K × 2K. The same procedure can be applied in
the vertical direction to produce a 2K × 2K image. In reference to figure 2, the leftmost images could be considered “group 1” pixels;
i.e. the upper-left corners. The network shown here produces “group 2” pixels; i.e. the upper-right corners, completing the top-corners
half of the image. (A) In the simplest version, a deepSplit
                                                       convolutional network (in our case ResNet) directly produces the right image from
the left image, and merges column-wise. (B) A more sophisticated version extracts features from a convolutional net, splits the feature
map into spatially contiguous blocks, and feeds these in parallel through a shallow PixelCNN. The result is then merged as in (A).

3. Model                                                                Concretely, to create groups we tile the image with 2 × 2
                                                                        blocks. The corners of these 2×2 blocks form the four pixel
The main design principle that we follow in building the                groups at a given scale; i.e. upper-left, upper-right, lower-
model is a coarse-to-fine ordering of pixels. Successively              left, lower-right. Note that some pairs of pixels both within
higher-resolution frames are generated conditioned on the               each block and also across blocks can still be dependent.
previous resolution (See for example Figure 1). Pixels are              These additional dependencies are important for capturing
grouped so as to exploit spatial locality at each resolution,           local textures and avoiding border artifacts.
which we describe in detail below.
                                                                        Figure 3 shows an instantiation of one of these factors as a
The training objective is to maximize log P(x; θ). Since the            neural network. Similar to the case of PixelCNN, at train-
joint distribution factorizes over pixel groups and scales,             ing time losses and gradients for all of the pixels within
the training can be trivially parallelized.                             a group can be computed in parallel. At test time, infer-
                                                                        ence proceeds sequentially over pixel groups, in parallel
3.1. Network architecture                                               within each group. Also as in PixelCNN, we model the
Figure 2 shows how we divide an image into disjoint                     color channel dependencies - i.e. green sees red, blue sees
groups of pixels, with autoregressive structure among the               red and green - using channel masking.
groups. The key property to notice is that no two adjacent              In the case of type-A upscaling networks (See Figure 3A),
pixels of the high-resolution image are in the same group.              sampling each pixel group thus requires 3 network evalua-
Also, pixels can depend on other pixels below and to the                tions 1 . In the case of type-B upscaling, the spatial feature
right, which would have been inaccessible in the standard
                                                                           1
PixelCNN. Each group of pixels corresponds to a factor in                    However, one could also use a discretized mixture of logistics
                                                                        as output instead of a softmax as in Salimans et al. (2017), in
the joint distribution of equation 2.
                                                                        which case only one network evaluation is needed.

## Page 4

Parallel Multiscale Autoregressive Density Estimation

map for predicting a group of pixels is divided into contigu-         across 200 bird species, with 10 captions per image.
ous M × M patches for input to a shallow PixelCNN (See                As conditioning information we used a 32 × 32 spatial
figure 3B). This entails M 2 very small network evaluations,          encoding of the 15 annotated bird part locations.
for each color channel. We used M = 4, and the shallow
PixelCNN weights are shared across patches.                         • MPII (Andriluka et al., 2014) has around 25K images
                                                                      of 410 human activities, with 3 captions per image.
The division into non-overlapping patches may appear to
                                                                      We kept only the images depicting a single person,
risk border artifacts when merging. However, this does not
                                                                      and cropped the image centered around the person,
occur for several reasons. First, each predicted pixel is di-
                                                                      leaving us about 14K images. We used a 32 × 32 en-
rectly adjacent to several context pixels fed into the upscal-
                                                                      coding of the 17 annotated human part locations.
ing network. Second, the generated patches are not directly
adjacent in the 2K ×2K output image; there is always a row
                                                                    • MS-COCO (Lin et al., 2014) has 80K training images
or column of pixels on the border of any pair.
                                                                      with 5 captions per image. As conditioning we used
Note that the only learnable portions of the upscaling mod-           the 80-class segmentation scaled to 32 × 32.
ule are (1) the ResNet encoder of context pixels, and (2) the
shallow PixelCNN weights in the case of type-B upscaling.           • Robot Pushing (Finn et al., 2016) contains sequences
The “merge” and “split” operations shown in figure 3 only             of 20 frames of size 64 × 64 showing a robotic arm
marshal data and are not associated with parameters.                  pushing objects in a basket. There are 50, 000 training
                                                                      sequences and a validation set with the same objects
Given the first group of pixels, the rest of the groups at            but different arm trajectories. One test set involves a
a given scale can be generated autoregressively. The first            subset of the objects seen during training and another
group of pixels can be modeled using the same approach                involving novel objects, both captured on an arm and
as detailed above, recursively, down to a base resolution             camera viewpoint not seen during training.
at which we use a standard PixelCNN. At each scale, the
number of evaluations is O(1), and the resolution doubles
after each upscaling, so the overall complexity is O(log N)      All models for ImageNet, CUB, MPII and MS-COCO were
to produce images with N pixels.                                 trained using RMSprop with hyperparameter  = 1e − 8,
                                                                 with batch size 128 for 200K steps. The learning rate was
3.2. Conditional image modeling                                  set initially to 1e − 4 and decayed to 1e − 5.
                                                                 For all of the samples we show, the queries are drawn from
Given some context information c, such as a text descrip-
                                                                 the validation split of the corresponding data set. That
tion, a segmentation, or previous video frames, we maxi-
                                                                 is, the captions, key points, segmentation masks, and low-
mize the conditional likelihood log P(x|c; θ). Each factor
                                                                 resolution images for super-resolution have not been seen
in equation 2 simply adds c as an additional conditioning
                                                                 by the model during training.
variable. The upscaling neural network corresponding to
each factor takes c as an additional input.                      When we evaluate negative log-likelihood, we only quan-
                                                                 tize pixel values to [0, ..., 255] at the target resolution, not
For encoding text we used a character-CNN-GRU as in
                                                                 separately at each scale. The lower resolution images are
(Reed et al., 2016a). For spatially structured data such as
                                                                 then created by sub-sampling this quantized image.
segmentation masks we used a standard convolutional net-
work. For encoding previous frames in a video we used a
ConvLSTM as in (Kalchbrenner et al., 2016b).                     4.2. Text and location-conditional generation
                                                                 In this section we show results for CUB, MPII and MS-
4. Experiments                                                   COCO. For each dataset we trained type-B upscaling net-
                                                                 works with 12 ResNet layers and 4 PixelCNN layers, with
4.1. Datasets                                                    128 hidden units per layer. The base resolution at which
We evaluate our model on ImageNet, Caltech-UCSD Birds            we train a standard PixelCNN was set to 4 × 4.
(CUB), the MPII Human Pose dataset (MPII), the Mi-               To encode the captions we padded to 201 characters, then
crosoft Common Objects in Context dataset (MS-COCO),             fed into a character-level CNN with three convolutional
and the Google Robot Pushing dataset.                            layers, followed by a GRU and average pooling over time.
                                                                 Upscaling networks to 8 × 8, 16 × 16 and 32 × 32 shared
  • For ImageNet (Deng et al., 2009), we trained a class-        a single text encoder. For higher-resolution upscaling net-
    conditional model using the 1000 leaf node classes.          works we trained separate text encoders. In principle all
                                                                 upscalers could share an encoder, but we trained separably
  • CUB (Wah et al., 2011) contains 11, 788 images               to save memory and time.

## Page 5

Parallel Multiscale Autoregressive Density Estimation

                                          Captions           Keypoints                             Samples

                                       This is a large
                                       brown bird with a
                                       bright green head,
                                       yellow bill and
                                       orange feet.


                                       With long brown
                                       upper converts
                                       and giant white
                                       wings, the grey
                                       breasted bird flies
                                       through the air.

                                      A grey bird with a
                                      small head and
                                      short beak with
                                      lighter grey wing
                                      bars and a bright
                                      yellow belly.
A white large bird with orange legs and gray secondaries and primaries, and a short yellow bill.
Figure 4. Text-to-image bird synthesis. The leftmost column shows the entire sampling process starting by generating 4 × 4 images,
followed by six upscaling steps, to produce a 256 × 256 image. The right column shows the final sampled images for several other
queries. For each query the associated part keypoints and caption are shown to the left of the samples.
                                          Captions           Keypoints                              Samples

                                      A fisherman sitting
                                      along the edge of a
                                      creek preparing his
                                      equipment to cast.




                                      Two teams of
                                      players are
                                      competing in a
                                      game at a gym.



                                      A man in blue pants
                                      and a blue t-shirt,
                                      wearing brown
                                      sneakers, is
                                      working on a roof.

A woman in black work out clothes is kneeling on an exercise mat.
Figure 5. Text-to-image human synthesis.The leftmost column again shows the sampling process, and the right column shows the final
frame for several more examples. We find that the samples are diverse and usually match the color and position constraints.

For CUB and MPII, we have body part keypoints for birds                     the target resolution for an upscaler network is higher than
and humans, respectively. We encode these into a 32 × 32 ×                  32 × 32, these conditioning features are randomly cropped
P binary feature map, where P is the number of parts; 17                    along with the target image to a 32 × 32 patch. Because the
for MPII and 15 for CUB. A 1 indicates the part is visible,                 network is fully convolutional, the network can still gen-
and 0 indicates the part is not visible. For MS-COCO, we                    erate the full resolution at test time, but we can massively
resize the class segmentation mask to 32 × 32 × 80.                         save on memory and computation during training.
For all datasets, we then encode these spatial features us-                 Figure 4 shows examples of text- and keypoint-to-bird
ing a 12-layer ResNet. These features are then depth-                       image synthesis. Figure 5 shows examples of text- and
concatenated with the text encoding and resized with bi-                    keypoint-to-human image synthesis. Figure 6 shows ex-
linear interpolation to the spatial size of the image. If                   amples of text- and segmentation-to-image synthesis.

## Page 6

Parallel Multiscale Autoregressive Density Estimation




                                    A young man riding on the back of a brown horse.           Old time railroad caboose sitting on track with two people
                                                                                               inside.




A large passenger jet taxis on an
airport tarmac.                     A professional baseball player is ready to hit the ball.   A man sitting at a desk covered with papers.

Figure 6. Text and segmentation-to-image synthesis. The left column shows the full sampling trajectory from 4 × 4 to 256 × 256. The
                                                                                                                                                            large commercial airplane taking off f
caption queries are shown beneath the samples. Beneath each image we show the image masked with the largest object in each scene;
i.e. only the foreground pixels in the sample are shown. More samples with all categories masked are included in the supplement.


       CUB                           Train      Val       Test                  The motivation for training the O(T ) model is that previous
       PixelCNN                       2.91      2.93      2.92                  frames in a video provide very detailed cues for predicting
       Multiscale PixelCNN            2.98      2.99      2.98                  the next frame, so that our pixel groups could be condition-
       MPII                          Train      Val       Test                  ally independent even without access to a low-resolution
       PixelCNN                       2.90      2.92      2.92                  image. Without the need to upscale from a low-resolution
       Multiscale PixelCNN            2.91      3.03      3.03                  image, we can produce “group 1” pixels - i.e. the upper-left
                                                                                corner group - directly by conditioning on previous frames.
       MS-COCO                       Train      Val       Test                  Then a constant number of network evaluations are needed
       PixelCNN                       3.07      3.08        -                   to sample the next three pixel groups at the final scale.                   a person in a boat on the shore of a
                                                                                                                                                            stands outside it
       Multiscale PixelCNN            3.14      3.16        -
                                                                                The second version is our multi-step upscaler used in previ-
Table 1. Text and structure-to image negative conditional log-
likelihood in nats per sub-pixel.                                               ous experiments, conditioned on both previous frames and
                                                                                robot arm state and actions. The complexity of sampling
                                                                                from this model is O(T log N), because at every time step
Quantitatively, the Multiscale PixelCNN results are not far
                                                                                the upscaling procedure must be run, taking O(log N) time.
from those obtained using the original PixelCNN (Reed
et al., 2016c), as shown in Table 1. In addition, we in-                        The models were trained for 200K steps with batch size 64,
creased the sample resolution by 8×. Qualitatively, the                         using the RMSprop optimizer with centering and  = 1e−8.
sample quality appears to be on par, but with much greater                      The learning rate was initialized to 1e − 4 and decayed by
realism due to the higher resolution.                                           factor 0.3 after 83K steps and after 113K steps. For the
                                                                                O(T ) model we used a mixture of discretized logistic out-
4.3. Action-conditional video generation                                        puts (Salimans et al., 2017) and for the O(T log N) model
                                                                                we used a softmax ouptut.
In this section we present results on Robot Pushing videos.
All models were trained to perform future frame prediction                      Table 2 compares two variants of our model with the origi-
conditioned on 2 starting frames and also on the robot arm                      nal VPN. Compared to the O(T ) baseline - a convolutional
actions and state, which are each 5-dimensional vectors.                        LSTM model without spatial dependencies - our O(T )
                                                                                model performs dramatically better. On the validation set,
We trained two versions of the model, both versions using                       in which the model needs to generalize to novel combina-
type-A upscaling networks (See Fig. 3). The first is de-                        tions of objects and arm trajectories, the O(T log N) model
signed to sample in O(T ) time, for T video frames. That                        does much better than our O(T ) model, although not as well
is, the number of network evaluations per frame is constant                     as the original O(T N) model.
with respect to the number of pixels.

## Page 7

Parallel Multiscale Autoregressive Density Estimation

      8x8 → 128x128                            16x16 → 128x128                       32x32 → 128x128
8


16


32


64


128
      8x8 → 512x512                               16x16 → 512x512                               32x32 → 512x512



16


32
      Figure 7. Upscaling low-resolution images to 128 × 128 and 512 × 512. In each group of images, the left column is made of real images,
64    and the right columns of samples from the model.



128


                                 Sandbar                                                         Coral reef
32


64

                               Harvester                                                       Tape player
128



32
                              Monastery                                                           Cardoon
                                 Figure 8. Class-conditional 128 × 128 samples from a model trained on ImageNet.
64
      On the testing sets, we observed that the O(T ) model per-           The supplement contains example videos generated on the
      formed as well as on the validation set, but the O(T log N)          validation set arm trajectories from our O(T log N) model.
128
      model showed a drop in performance. However, this drop               We also trained 64 → 128 and 128 → 256 upscalers con-
      does not occur due to the presence of novel objects (in fact         ditioned on low-resolution and a previous high-resolution
      this setting actually yields better results), but due to the         frame, so that we can produce 256 × 256 videos.
      novel arm and camera configuration used during testing 2 .
      It appears that the O(T log N) model may have overfit to             4.4. Class-conditional generation
      the background details and camera position of the 10 train-
      ing arms, but not necessarily to the actual arm and object           To compare against other image density models, we trained
      motions. It should be possible to overcome this effect with          our Multiscale PixelCNN on ImageNet. We used type-B
      better regularization and perhaps data augmentation such             upscaling networks (Seee figure 3) with 12 ResNet (He
      as mirroring and jittering frames, or simply training on data        et al., 2016) layers and 4 PixelCNN layers, with 256 hidden
      with more diverse camera positions.                                  units per layer. For all PixelCNNs in the model, we used
                                                                           the same architecture as in (van den Oord et al., 2016b).
         2
             From communication with the Robot Pushing dataset author.     We generated images with a base resolution of 8 × 8 and

## Page 8

Parallel Multiscale Autoregressive Density Estimation

  Model                  Tr     Val      Ts-seen     Ts-novel         Model                           scale     time     speedup
  O(T) baseline           -     2.06      2.08         2.07           O(N) PixelCNN                    32       120.0      1.0×
  O(TN) VPN               -     0.62      0.64         0.64           O(log N) PixelCNN                32       1.17       102×
  O(T) VPN              1.03    1.04      1.04         1.04           O(log N) PixelCNN, in-graph      32       1.14       105×
  O(T log N) VPN        0.74    0.74      1.06         0.97           O(T N) VPN                       64      1929.8      1.0×
                                                                      O(T ) VPN                        64       0.38      5078×
Table 2. Robot videos neg. log-likelihood in nats per sub-pixel.
“Tr” is the training set, “Ts-seen” is the test set with novel arm    O(T ) VPN, in-graph              64       0.37      5215×
and camera configuration and previously seen objects, and “Ts-        O(T log N) VPN                   64       3.82       505×
novel” is the same as “Ts-seen” but with novel objects.               O(T log N) VPN, in-graph         64       3.07       628×
                                                                     Table 4. Sampling speed of several models in seconds per frame
trained four upscaling networks to produce up to 128 × 128           on an Nvidia Quadro M4000 GPU. The top three rows were mea-
samples.At scales 64 × 64 and above, during training we              sured on 32×32 ImageNet, with batch size of 30. The bottom five
randomly cropped the image to 32 × 32. This accelerates              rows were measured on generating 64 × 64 videos of 18 frames
training but does not pose a problem at test time because            each, averaged over 5 videos.
all of the networks are fully convolutional.
                                                                     ing from 8 × 8, but less realistic results due to the more
Table 3 shows the results. On both 32 × 32 and 64 × 64               challenging nature of the problem. Upscaling starting from
ImageNet it achieves significantly better likelihood scores          32 × 32 results in much more realistic images. Here the
than have been reported for any non-pixel-autoregressive             diversity is apparent in the samples (as in the data, condi-
density models, such as ConvDRAW and Real NVP, that                  tioned on low-resolution) in the local details such as the
also allow efficient sampling.                                       dog’s fur patterns or the frog’s eye contours.
Of course, performance of these approaches varies consid-
erably depending on the implementation details, especially           4.5. Sampling time comparison
in the design and capacity of deep neural networks used.             As expected, we observe a very large speedup of our model
But it is notable that the very simple and direct approach           compared to sampling from a standard PixelCNN at the
developed here can surpass the state-of-the-art among fast-          same resolution (see Table 4). Even at 32 × 32 we ob-
sampling density models.                                             serve two orders of magnitude speedup, and the speedup
                                                                     is greater for higher resolution.
  Model                  32              64            128
                                                                     Since our model only requires O(log N) network evalua-
  PixelRNN           3.86 (3.83)     3.64(3.57)          -
                                                                     tions to sample, we can fit the entire computation graph
  PixelCNN           3.83 (3.77)     3.57(3.48)          -
                                                                     for sampling into memory, for reasonable batch sizes. In-
  Real NVP           4.28(4.26)      3.98(3.75)          -           graph computation in TensorFlow can further improve the
  Conv. DRAW         4.40(4.35)      4.10(4.04)          -           speed of both image and video generation, due to reduced
  Ours               3.95(3.92)      3.70(3.67)     3.55(3.42)       overhead by avoiding repeated calls to sess.run.
Table 3. ImageNet negative log-likelihood in bits per sub-pixel at   Since our model has a PixelCNN at the lowest resolution,
32 × 32, 64 × 64 and 128 × 128 resolution.
                                                                     it can also be accelerated by caching PixelCNN hidden
                                                                     unit activations, recently implemented b by Ramachandran
In Figure 8 we show examples of diverse 128 × 128 class
                                                                     et al. (2017). This could allow one to use higher-resolution
conditional image generation.
                                                                     base PixelCNNs without sacrificing speed.
Interestingly, the model often produced quite realistic bird
images from scratch when trained on CUB, and these sam-              5. Conclusions
ples looked more realistic than any animal image generated
by our ImageNet models. One plausible explanation for                In this paper, we developed a parallelized, multiscale ver-
this difference is a lack of model capacity; a single network        sion of PixelCNN. It achieves competitive density estima-
modeling the 1000 very diverse ImageNet categories can               tion results on CUB, MPII, MS-COCO, ImageNet, and
devote only very limited capacity to each one, compared              Robot Pushing videos, surpassing all other density models
to a network that only needs to model birds. This sug-               that admit fast sampling. Qualitatively, it can achieve com-
gests that finding ways to increase capacity without slowing         pelling results in text-to-image synthesis and video gener-
down training or sampling could be a promising direction.            ation, as well as diverse super-resolution from very small
                                                                     images all the way to 512 × 512.
Figure 7 shows upscaling starting from ground-truth im-
ages of size 8×8, 16×16 and 32×32. We observe the largest            Many more samples from all of our models can be found in
diversity of samples in terms of global structure when start-        the appendix and supplementary material.

## Page 9

Parallel Multiscale Autoregressive Density Estimation

References                                                     Larochelle, Hugo and Murray, Iain. The neural autoregres-
                                                                 sive distribution estimator. In AISTATS, 2011.
Andriluka, Mykhaylo, Pishchulin, Leonid, Gehler, Peter,
  and Schiele, Bernt. 2d human pose estimation: New            Ledig, Christian, Theis, Lucas, Huszar, Ferenc, Caballero,
  benchmark and state of the art analysis. In CVPR, pp.          Jose, Cunningham, Andrew, Acosta, Alejandro, Aitken,
  3686–3693, 2014.                                               Andrew, Tejani, Alykhan, Totz, Johannes, Wang, Zehan,
                                                                 and Shi, Wenzhe. Photo-realistic single image super-
Dahl, Ryan, Norouzi, Mohammad, and Shlens, Jonathon.             resolution using a generative adversarial network. 2016.
  Pixel recursive super resolution.  arXiv preprint
  arXiv:1702.00783, 2017.                                      Lin, Tsung-Yi, Maire, Michael, Belongie, Serge, Hays,
                                                                 James, Perona, Pietro, Ramanan, Deva, Dollár, Piotr,
Deng, Jia, Dong, Wei, Socher, Richard, Li, Li-Jia, Li, Kai,      and Zitnick, C Lawrence. Microsoft COCO: Common
  and Fei-Fei, Li. ImageNet: A large-scale hierarchical          objects in context. In ECCV, pp. 740–755, 2014.
  image database. In CVPR, 2009.
                                                               Mansimov, Elman, Parisotto, Emilio, Ba, Jimmy Lei, and
Denton, Emily L, Chintala, Soumith, Szlam, Arthur, and          Salakhutdinov, Ruslan. Generating images from cap-
  Fergus, Rob. Deep generative image models using a             tions with attention. In ICLR, 2015.
  Laplacian pyramid of adversarial networks. In NIPS, pp.
  1486–1494, 2015.                                             Nguyen, Anh, Yosinski, Jason, Bengio, Yoshua, Dosovit-
                                                                 skiy, Alexey, and Clune, Jeff. Plug & play generative
Dinh, Laurent, Sohl-Dickstein, Jascha, and Bengio, Samy.         networks: Conditional iterative generation of images in
  Density estimation using Real NVP. In NIPS, 2016.              latent space. arXiv preprint arXiv:1612.00005, 2016.

Finn, Chelsea, Goodfellow, Ian, and Levine, Sergey. Unsu-      Oord, Aaron van den, Dieleman, Sander, Zen, Heiga, Si-
  pervised learning for physical interaction through video       monyan, Karen, Vinyals, Oriol, Graves, Alex, Kalch-
  prediction. In NIPS, 2016.                                     brenner, Nal, Senior, Andrew, and Kavukcuoglu, Ko-
                                                                 ray. Wavenet: A generative model for raw audio. arXiv
Goodfellow, Ian J., Pouget-Abadie, Jean, Mirza, Mehdi,           preprint arXiv:1609.03499, 2016.
  Xu, Bing, Warde-Farley, David, Ozair, Sherjil,
                                                               Ramachandran, Prajit, Paine, Tom Le, Khorrami, Pooya,
  Courville, Aaron C., and Bengio, Yoshua. Generative
                                                                 Babaeizadeh, Mohammad, Chang, Shiyu, Zhang, Yang,
  adversarial nets. In NIPS, 2014.
                                                                 Hasegawa-Johnson, Mark, Campbell, Roy, and Huang,
Gulrajani, Ishaan, Kumar, Kundan, Ahmed, Faruk, Taiga,           Thomas. Fast generation for convolutional autoregres-
  Adrien Ali, Visin, Francesco, Vazquez, David, and              sive models. 2017.
  Courville, Aaron. PixelVAE: A latent variable model for      Reed, Scott, Akata, Zeynep, Mohan, Santosh, Tenka,
  natural images. arXiv preprint arXiv:1611.05013, 2016.         Samuel, Schiele, Bernt, and Lee, Honglak. Learning
He, Kaiming, Zhang, Xiangyu, Ren, Shaoqing, and Sun,             what and where to draw. In NIPS, 2016a.
  Jian. Identity mappings in deep residual networks. In        Reed, Scott, Akata, Zeynep, Yan, Xinchen, Logeswaran,
  ECCV, pp. 630–645, 2016.                                       Lajanugen, Schiele, Bernt, and Lee, Honglak. Gen-
                                                                 erative adversarial text-to-image synthesis. In ICML,
Johnson, Justin, Alahi, Alexandre, and Fei-Fei, Li. Per-
                                                                 2016b.
  ceptual losses for real-time style transfer and super-
  resolution. In ECCV, 2016.                                   Reed, Scott, van den Oord, Aäron, Kalchbrenner, Nal,
                                                                 Bapst, Victor, Botvinick, Matt, and de Freitas, Nando.
Kalchbrenner, Nal, Espeholt, Lasse, Simonyan, Karen,             Generating interpretable images with controllable struc-
  Oord, Aaron van den, Graves, Alex, and Kavukcuoglu,            ture. Technical report, 2016c.
  Koray. Neural machine translation in linear time. arXiv
  preprint arXiv:1610.10099, 2016a.                            Salimans, Tim, Karpathy, Andrej, Chen, Xi, and Kingma,
                                                                 Diederik P. PixelCNN++: Improving the PixelCNN
Kalchbrenner, Nal, Oord, Aaron van den, Simonyan,                with discretized logistic mixture likelihood and other
  Karen, Danihelka, Ivo, Vinyals, Oriol, Graves, Alex, and       modifications. arXiv preprint arXiv:1701.05517, 2017.
  Kavukcuoglu, Koray. Video pixel networks. Preprint
  arXiv:1610.00527, 2016b.                                     Shi, Wenzhe, Caballero, Jose, Huszár, Ferenc, Totz, Jo-
                                                                 hannes, Aitken, Andrew P, Bishop, Rob, Rueckert,
Kingma, Diederik P and Salimans, Tim. Improving vari-            Daniel, and Wang, Zehan. Real-time single image and
  ational inference with inverse autoregressive flow. In         video super-resolution using an efficient sub-pixel con-
  NIPS, 2016.                                                    volutional neural network. In CVPR, 2016.

## Page 10

Parallel Multiscale Autoregressive Density Estimation

Sønderby, Casper Kaae, Caballero, Jose, Theis, Lucas, Shi,    6. Appendix
  Wenzhe, and Huszár, Ferenc. Amortised MAP inference
  for image super-resolution. 2017.                           Below we show additional samples.

Theis, L. and Bethge, M. Generative image modeling using
  spatial LSTMs. In NIPS, 2015.
Uria, Benigno, Murray, Iain, and Larochelle, Hugo.
  RNADE: The real-valued neural autoregressive density-
  estimator. In NIPS, 2013.
van den Oord, Aäron, Kalchbrenner, Nal, and
  Kavukcuoglu, Koray. Pixel recurrent neural networks.
  In ICML, pp. 1747–1756, 2016a.

van den Oord, Aäron, Kalchbrenner, Nal, Vinyals, Oriol,
  Espeholt, Lasse, Graves, Alex, and Kavukcuoglu, Koray.
  Conditional image generation with PixelCNN decoders.
  In NIPS, 2016b.
Wah, Catherine, Branson, Steve, Welinder, Peter, Perona,
 Pietro, and Belongie, Serge. The Caltech-UCSD birds-
 200-2011 dataset. 2011.
Wang, Xiaolong and Gupta, Abhinav. Generative image
 modeling using style and structure adversarial networks.
 In ECCV, pp. 318–335, 2016.

Wu, Yuhuai, Burda, Yuri, Salakhutdinov, Ruslan, and
 Grosse, Roger. On the quantitative analysis of decoder-
 based generative models. 2017.
Zhang, Han, Xu, Tao, Li, Hongsheng, Zhang, Shaoting,
  Huang, Xiaolei, Wang, Xiaogang, and Metaxas, Dim-
  itris. StackGAN: Text to photo-realistic image synthe-
  sis with stacked generative adversarial networks. arXiv
  preprint arXiv:1612.03242, 2016.

## Page 11

Parallel Multiscale Autoregressive Density Estimation




A bird with a short neck, yellow eyebrows and brown and white striped breast,         This bird is predominantly white with a narrow, black beak and black inner
neck and primaries.                                                                   retrices and light tan patches all over.




  A yellow bird with a black head, orange eyes and an orange bill.                    This bird has a white belly and breast with a black back and red crown and nape.




 This little bird has a thin long curved down beak white under-body and brow          An aquatic bird with a long, two toned neck with red eyes.
 head wings back and tail.




 A white large bird with orange legs and gray secondaries and primaries, and a        This is a large brown bird with a bright green head, yellow bill and orange feet.
 short yellow bill.




                                                                                      This magnificent specimen has a white belly, pink breast and neck, with black
The bird has a small bill that is black and a white breast.
                                                                                      superciliary and white wingbars.




White bellied bird has black and orange breast, black head and straight black tail.    A bird with a red bill that has a pointed black tip, white wing bars, a small head,
                                                                                       white throat and belly.




 The bird is round with a green crown and white belly.                                 This bird has a white back , breast and belly with a black crown and long
                                                                                       yellow bill.




Small light brown bird with black rectricles and a long white beak.                   The bird has curved feet that are black and a small bill.




                                                                                      With long brown upper converts and giant white wings, the grey breasted bird
 The small brown bird has an ivory belly with dark brown stripes on its crown.        flies through the air.



                                     Figure 9. Additional CUB samples randomly chosen from the validation set.

## Page 12

Parallel Multiscale Autoregressive Density Estimation




A man in a white t-shirt and jeans stands in a flower plot.                    A blurry photo of a woman swimming underwater in a pool




A man in a black shirt and blue jeans is washing a black car.                  A man wearing camo is fixing a large gun on the table.




An elderly man in a black striped shirt holding a yellow handle.               The man in the grey shirt is riding atop a unicycle.




A woman is kneeling down next to a patch of grass and touching one piece of
grass.                                                                         A woman in black work out clothes is kneeling on an exercise mat.




Several people are gathered to watch an event that has green water.            A man in a white shirt with a black vest is driving a boat.




A man in a white and green shirt is standing next to a tiller.                Woman in all black clothing using long handled paint roller on walls of residence.




                                                                               A middle-aged man is wearing a bicycling outfit and a red helmet and has the
A smiling man wearing a blue jacket poses in his skis on the snow.             number 96 on his handlebars.




A man in a tight fitting red outfit is doing a gymnastics move.                a man in a blue shirt and pants is doing a pull up on metal bar attached to two
                                                                               wooden poles.




This man i holding a large package and wheeling it down a hallway.             A man in a red shirt and blue overalls who is chopping wood with a large ax.



                                    Figure 10. Additional MPII samples randomly chosen from the validation set.

## Page 13

Parallel Multiscale Autoregressive Density Estimation




person                                                      horse                                               car




 Three people on the beach with one holding a                                                                   A big shopping center with a large clock over the
                                                          Two horses are in the grass by the woods.             entrance.
 surfboard.




bus                                                       bus                                                   clock




A set of four buses parked next to each other on a                                                              A building with a clock mounted on it.
                                                          A bus is being towed by a blue tow truck
parking lot.




train                                                                                                           giraffe




                                                          person
 A train is standing at a railway station and a car is    A woman holding a baby while sitting in front of a    A giraffe walking through a grassy area near some
 parked in front of it.                                   cake                                                  rocks




person                                                                                                           toilet




                                                          airplane
 A baseball player bunting a baseball at a game.          An airplane getting ready for flight at an airport.   A bathroom with a white toilet and a shower with a
                                                                                                                curtain




airplane                                                  truck                                                  horse




A large white airplane parked in a stationary position.   A bunch of trucks parked next to each other.          Three horses and a foal in an enclosed field.




sheep                                                     person                                                airplane




 Some white sheep are in a brown pen.                     A young skier is looking away while people in the     large commercial airplane taking off from the landing
                                                          background look on.                                   stripe.




clock                                                     person                                                phone




 A black roman numeral clock on a building.               A man sitting at a desk covered with papers.           A smart phone sitting next to a receipt on a table

                            Figure 11. Additional MS-COCO samples randomly chosen from the validation set.

## Page 14

Parallel Multiscale Autoregressive Density Estimation



Gen       Real       Gen         Real      Gen     Real
                                                            Gen       Real      Gen       Real      Gen     Real
                                           64x64   64x64                                            64x64   64x64
256x256   256x256    128x128     128x128                    256x256   256x256   128x128   128x128




                    Figure 12. Robot pushing videos at 64 × 64, 128 × 128 and 256 × 256.

## Page 15

Parallel Multiscale Autoregressive Density Estimation




African elephant                                  Coral reef




    Sandbar                                  Sorrel horse




Lhasa apso (Dog)                             Lawn mower




  Brown bear                                  Robin (bird)




    Volcano                                    Cardoon




   Monastery                                   Harvester




  Studio couch                                Tape player




 Pomegranate                                       Ant
   Figure 13. Label-conditional 128 × 128 ImageNet samples.

## Page 16

Parallel Multiscale Autoregressive Density Estimation




32 x 32 → 512 x 512




16 x 16 → 512 x 512




8 x 8 → 512 x 512




                                         Figure 14. Additional upscaling samples.

                                                                           https://gfsviewer.corp.google.com/c
            https://gfsviewer.corp.google.com/c                            ns/io-d/home/reedscot/framework3/     https://gfsviewer.corp.google.com/c
            ns/io-d/home/reedscot/framework3/                              reedscot_simple_v8.2_sg_i512_nl4      ns/io-d/home/reedscot/framework3/
            reedscot_simple_v8.2_sg_i512_nl4                               _nlc4_nh256_g4_cs32_ss512/start       reedscot_simple_v8.2_sg_i512_nl4
            _nlc4_nh256_g4_cs32_ss512/start                                32_3/sample/temp_1.050000/sampl       _nlc4_nh256_g4_cs32_ss512/start
            32_3/sample/temp_1.050000/sampl                                es_8_32.png                           32_3/sample/temp_1.050000/sampl
            es_4_512.png                                                                                         es_13_32.png




            https://gfsviewer.corp.google.com/c                            https://gfsviewer.corp.google.com/c   https://gfsviewer.corp.google.com/c
            ns/io-d/home/reedscot/framework3/                              ns/io-d/home/reedscot/framework3/     ns/io-d/home/reedscot/framework3/
            reedscot_simple_v8.2_sg_i512_nl4                               reedscot_simple_v8.2_sg_i512_nl4      reedscot_simple_v8.2_sg_i512_nl4
            _nlc4_nh256_g4_cs32_ss512/start                                _nlc4_nh256_g4_cs32_ss512/start       _nlc4_nh256_g4_cs32_ss512/start
            32_3/sample/temp_1.050000/sampl                                32_3/sample/temp_1.050000/sampl       32_3/sample/temp_1.050000/sampl
            es_7_512.png                                                   es_9_512.png                          es_39_512.png
