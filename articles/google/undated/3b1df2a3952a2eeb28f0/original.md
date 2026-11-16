# Unsupervised Learning of 3D Structure from Images

Source: https://arxiv.org/pdf/1607.00662

## Page 1

Unsupervised Learning of 3D Structure from Images


                                             Danilo Jimenez Rezende*                S. M. Ali Eslami*                 Shakir Mohamed*
                                             danilor@google.com                  aeslami@google.com                 shakir@google.com

                                                           Peter Battaglia*                                  Max Jaderberg*
                                                    peterbattaglia@google.com                            jaderberg@google.com




arXiv:1607.00662v2 [cs.CV] 19 Jun 2018
                                                                                    Nicolas Heess*
                                                                                 heess@google.com
                                                                                  * Google DeepMind



                                                                                        Abstract
                                                  A key goal of computer vision is to recover the underlying 3D structure that gives
                                                  rise to 2D observations of the world. If endowed with 3D understanding, agents
                                                  can abstract away from the complexity of the rendering process to form stable,
                                                  disentangled representations of scene elements. In this paper we learn strong
                                                  deep generative models of 3D structures, and recover these structures from 2D
                                                  images via probabilistic inference. We demonstrate high-quality samples and
                                                  report log-likelihoods on several datasets, including ShapeNet [2], and establish
                                                  the first benchmarks in the literature. We also show how these models and their
                                                  inference networks can be trained jointly, end-to-end, and directly from 2D images
                                                  without any use of ground-truth 3D labels. This demonstrates for the first time
                                                  the feasibility of learning to infer 3D representations of the world in a purely
                                                  unsupervised manner.


                                         1   Introduction
                                         We live in a three-dimensional world, yet our observations of it are typically in the form of two-
                                         dimensional projections that we capture with our eyes or with cameras. A key goal of computer
                                         vision is that of recovering the underlying 3D structure that gives rise to these 2D observations.
                                         The 2D projection of a scene is a complex function of the attributes and positions of the camera, lights
                                         and objects that make up the scene. If endowed with 3D understanding, agents can abstract away
                                         from this complexity to form stable, disentangled representations, e.g., recognizing that a chair is a
                                         chair whether seen from above or from the side, under different lighting conditions, or under partial
                                         occlusion. Moreover, such representations would allow agents to determine downstream properties
                                         of these elements more easily and with less training, e.g., enabling intuitive physical reasoning about
                                         the stability of the chair, planning a path to approach it, or figuring out how best to pick it up or sit on
                                         it. Models of 3D representations also have applications in scene completion, denoising, compression
                                         and generative virtual reality.
                                         There have been many attempts at performing this kind of reasoning, dating back to the earliest years
                                         of the field. Despite this, progress has been slow for several reasons: First, the task is inherently ill-
                                         posed. Objects always appear under self-occlusion, and there are an infinite number of 3D structures
                                         that could give rise to a particular 2D observation. The natural way to address this problem is by
                                         learning statistical models that recognize which 3D structures are likely and which are not. Second,
                                         even when endowed with such a statistical model, inference is intractable. This includes the sub-tasks
                                         of mapping image pixels to 3D representations, detecting and establishing correspondences between

                                         29th Conference on Neural Information Processing Systems (NIPS 2016), Barcelona, Spain.

## Page 2

different images of the same structures, and that of handling the multi-modality of the representations
in this 3D space. Third, it is unclear how 3D structures are best represented, e.g., via dense volumes
of voxels, via a collection of vertices, edges and faces that define a polyhedral mesh, or some other
kind of representation. Finally, ground-truth 3D data is difficult and expensive to collect and therefore
datasets have so far been relatively limited in size and scope.
In this paper we introduce a family of generative models of
3D structures and recover these structures from 2D images via
probabilistic inference. Learning models of 3D structures di-                             or
rectly from pixels has been a long-standing research problem
and a number of approaches with different levels of underlying      2D input      3D interpretation
assumptions and feature engineering have been proposed. Tra-
ditional approaches to vision as inverse graphics [25, 22, 24] Figure 1: Motivation: The 3D
and analysis-by-synthesis [28, 35, 20, 36] rely on heavily engi- representation of a 2D image is
neered visual features with which inference of object properties ambiguous and multi-modal. We
such as shape and pose is substantially simplified. More recent achieve such reasoning by learning
work [20, 6, 4, 38] addresses some of these limitations by learn- a generative model of 3D structures,
ing parts of the encoding-decoding pipeline depicted in figure and recover this structure from 2D
2 in separate stages. Concurrent to our work [13] also develops images via probabilistic inference.
a generative model of volumetric data based on adversarial
methods. Learning the 3D transformation properties of images by imposing a group-theoretical
structure in the latent-space is a promising new direction [5]. Our approach differs, in that we add
more structure to the model’s rendering component, while keeping an abstract latent code. We discuss
other related work in A.1. Unlike existing approaches, our approach is one of the first to learn 3D
representations of complex objects in an unsupervised, end-to-end manner, directly from 2D images.
Our contributions are as follows. (a) We design a strong generative model of 3D structures, defined
over the space of volumes and meshes, combining ideas from state-of-the-art generative models of
images [10]. (b) We show that our models produce high-quality samples, can effectively capture
uncertainty and are amenable to probabilistic inference, allowing for applications in 3D generation
and simulation. We report log-likelihoods on a dataset of shape primitives, a 3D version of MNIST,
and on ShapeNet [2], which to the best of our knowledge, constitutes the first quantitative benchmark
for 3D density modeling. (c) We show how complex inference tasks, e.g., that of inferring plausible
3D structures given a 2D image, can be achieved using conditional training of the models. We
demonstrate that such models recover 3D representations in one forward pass of a neural network
and they accurately capture the multi-modality of the posterior. (d) We explore both volumetric
and mesh-based representations of 3D structure. The latter is achieved by flexible inclusion of
off-the-shelf renders such as OpenGL [30]. This allows us to build in further knowledge of the
rendering process, e.g., how light bounces of surfaces and interacts with its material’s attributes. (e)
We show how the aforementioned models and inference networks can be trained end-to-end directly
from 2D images without any use of ground-truth 3D labels. This demonstrates for the first time the
feasibility of learning to infer 3D representations of the world in a purely unsupervised manner.

2   Conditional Generative Models

In this section we develop our framework for learning models of 3D structure from volumetric data
or directly from images. We consider conditional latent variable models, structured as in figure 2
(left). Given an observed volume or image x and a context c, we wish to infer a corresponding
3D representation h (which can be a volume or a mesh). This is achieved by modelling the latent
manifold of object shapes and poses via the low-dimensional codes z. The context is any quantity
that is always observed at both train- and test-time, and it conditions all computations of inference
and generation (see figure 2, middle). In our experiments, context is either 1) nothing, 2) an object
class label, or 3) one or more views of the scene from different cameras.
Our models employ a generative process which consists of first generating a 3D representation h
(figure 2, middle) and then projecting to the domain of the observed data (figure 2, right). For instance,
the model will first generate a volume or mesh representation of a scene or object and then render it
down using a convolutional network or an OpenGL renderer to form a 2D image.
Generative models with latent variables describe probability densities R   p(x) over datapoints x im-
plicitly through a marginalization of the set of latent variables z, p(x) = pθ (x|z)p(z)dz. Flexible


                                                    2

## Page 3

observed    or         observed
                                                  class                 view(s)

                                                           context
 observed        abstract                                    c
  context         code

      c             z
                                training                                                                                       training
                               volume x                                                                                       volume x

 volume/mesh        h
representation


  observed          x            training                                                                                      training
                                             inference      abstract    3D structure     volume/mesh      learned/specified
volume/image                    image x                                                                                       image x
                                              network        code z       model        representation c
                                                                                                      h        renderer




Figure 2: Proposed framework: Left: Given an observed volume or image x and contextual
information c, we wish to infer a corresponding 3D representation h (which can be a volume or a
mesh). This is achieved by modeling the latent manifold of object shapes via the low-dimensional
codes z. In experiments we will consider unconditional models (i.e., no context), as well as models
where the context c is class or one or more 2D views of the scene. Right: We train a context-
conditional inference network (red) and object model (green). When ground-truth volumes are
available, they can be trained directly. When only ground-truth images are available, a renderer is
required to measure the distance between an inferred 3D representation and the ground-truth image.

models can be built by using multiple layers of latent variables, where each layer specifies a con-
ditional distribution parameterized by a deep neural network. Examples of such models include
[15, 18, 29]. The marginal likelihood p(x) is intractable and we must resort to approximations.
We opt for variational approximations [16], in which we bound the marginal likelihood p(x) by
F = Eq(z|x) [log pθ (x|z)] − KL[qφ (z|x)kp(z)], where the true posterior distribution is approximated
by a parametric family of posteriors qφ (z|x) with parameters φ. Learning involves joint optimization
of the variational parameters φ and model parameters θ. In this framework, we can think of the
generative model as a decoder of the latent variables, and the inference network as an encoder of the
observed data into the latent representation. Gradients of F are estimated using path-wise derivative
estimators (‘reparameterization trick’) [15, 18].

2.1       Architectures

We build on recent work on sequential generative models [10, 14, 9] by extending them to operate on
different 3D representations. This family of models generates the observed data over the course
of T computational steps. More precisely, these models operate by sequentially transforming
independently generated Gaussian latent variables into refinements of a hidden representation h,
which we refer to as the ‘canvas’. The final configuration of the canvas, hT , is then transformed into
the target data x (e.g. an image) through a final smooth transformation. In our framework, we refer
to the hidden representation hT as the ‘3D representation’ since it will have a special form that is
amenable to 3D transformations. This generative process is described by the following equations:

                  Latents zt ∼ N (·|0, 1)                 (1)          3D representation ht = fwrite (st , ht−1 ; θw ) (4)
            Encoding et = fread (c, st−1 ; θr )           (2)               2D projection x̂ = Proj(hT , sT ; θp )                  (5)
          Hidden state st = fstate (st−1 , zt , et ; θs ) (3)                  Observation x ∼ p(x|x̂).                             (6)
Each step generates an independent set of K-dimensional variables zt (equation 1). We use a fully con-
nected long short-term memory network (LSTM, [11]) as the transition function fstate (st−1 , zt , c; θs ).
The context encoder fread (c, st−1 ; θr ) is task dependent; we provide further details in section 3.
When using a volumetric latent 3D representation, the representation update function
fwrite (st , ht−1 ; θw ) in equation 4 is parameterized by a volumetric spatial transformer (VST, [12]).
More precisely, we set fwrite (st , ht−1 ; θw ) = VST(g1 (st ), g2 (st )) where g1 and g2 are MLPs that
take the state st and map it to appropriate sizes. More details about the VST are provided in the
appendix A.3. When using a mesh 3D representation fwrite is a fully-connected MLP.
The function Proj(hT , sT ) is a projection operator from the model’s latent 3D representation hT to
the training data’s domain (which in our experiments is either a volume or an image) and plays the
role of a ‘renderer’. The conditional density p(x|x̂) is either a diagonal Gaussian (for real-valued


                                                                 3

## Page 4

3D
                                               VST
                                                       conv


    volume     volume             volume      camera            image        mesh     camera     image
hT (DxHxW)    x̂ (DxHxW)       hT (FxDxHxW)    sT             x̂ (1xHxW)   hT (3xM)     sT      x̂ (3xHxW)



Figure 3: Projection operators: These drop-in modules relate a latent 3D representation with the
training data. The choice of representation and the type of available training data determine which
operator should be used. Left: Volume-to-volume projection (no parameters). Middle: Volume-
to-image neural projection (learnable parameters). Right: Mesh-to-image OpenGL projection (no
learnable parameters).


data) or a product of Bernoulli distributions (for binary data). We denote the set of all parameters
of this generative model as θ = {θr , θw , θs , θp }. Details of the inference model and the variational
bound is provided in the appendix A.2.
Here we discuss the projection operators in detail. These drop-in modules relate a latent 3D represen-
tation with the training data. The choice of representation (volume or mesh) and the type of available
training data (3D or 2D) determine which operator is used.
3D → 3D projection (identity): In cases where training data is already in the form of volumes (e.g.,
in medical imagery, volumetrically rendered objects, or videos), we can directly define the likelihood
density p(x|x̂), and the projection operator is simply the identity x̂ = hT function (see figure 3 left).
3D → 2D neural projection (learned): In most practical applications we only have access to images
captured by a camera. Moreover, the camera pose may be unknown or partially known. For these
cases, we construct and learn a map from an F -dimensional volume hT to the observed 2D images
by combining the VST with 3D and 2D convolutions. When multiple views from different positions
are simultaneously observed, the projection operator is simply cloned as many times as there are
target views. The parameters of the projection operator are trained jointly with the rest of the model.
This operator is depicted in figure 3 (middle). For details see appendix A.4.
3D → 2D OpenGL projection (fixed): When working with a mesh representation, the projection
operator in equation 4 is a complex map from the mesh description h provided by the generative
model to the rendered images x̂. In our experiments we use an off-the-shelf OpenGL renderer and
treat it as a black-box with no parameters. This operator is depicted in figure 3 (right).
A challenge in working with black-box renderers is that of back-propagating errors from the image
to the mesh. This requires either a differentiable renderer [24], or resort to gradient estimation
techniques such as finite-differences [7] or Monte Carlo estimators [26, 1]. We opt for a scheme
based on REINFORCE [34], details of which are provided in appendix A.5.

3     Experiments
We demonstrate the ability of our model to learn and exploit 3D scene representations in five
challenging tasks. These tasks establish it as a powerful, robust and scalable model that is able to
provide high quality generations of 3D scenes, can robustly be used as a tool for 3D scene completion,
can be adapted to provide class-specific or view-specific generations that allow variations in scenes to
be explored, can synthesize multiple 2D scenes to form a coherent understanding of a scene, and can
operate with complex visual systems such as graphics renderers. We explore four data sets:
Necker cubes The Necker cube is a classical psychological test of the human ability for 3D and
 spatial reasoning. This is the simplest dataset we use and consists of 40 × 40 × 40 volumes with a
 10 × 10 × 10 wire-frame cube drawn at a random orientation at the center of the volume [33].
Primitives The volumetric primitives are of size 30 × 30 × 30. Each volume contains a simple
 solid geometric primitive (e.g., cube, sphere, pyramid, cylinder, capsule or ellipsoid) that undergoes
 random translations ([0, 20] pixels) and rotations ([−π, π] radians).
MNIST3D We extended the MNIST dataset [23] to create a 30 × 30 × 30 volumetric dataset by
 extruding the MNIST images. The resulting dataset has the same number of images as MNIST. The


                                                       4

## Page 5

Figure 4: A generative model of volumes: For each dataset we display 9 samples from the model.
The samples are sharp and capture the multi-modality of the data. Left: Primitives (trained with
translations and rotations). Middle: MNIST3D (translations and rotations). Right: ShapeNet (trained
with rotations only). Videos of these samples can be seen at https://goo.gl/9hCkxs.


         Necker


       Primitives


       MNIST3D


Figure 5: Probabilistic volume completion (Necker Cube, Primitives, MNIST3D): Left: Full
ground-truth volume. Middle: First few steps of the MCMC chain completing the missing left half of
the data volume. Right: 100th iteration of the MCMC chain. Best viewed on a screen. Videos of
these samples can be seen at https://goo.gl/9hCkxs.


 data is then augmented with random translations ([0, 20] pixels) and rotations ([−π, π] radians) that
 are procedurally applied during training.
ShapeNet The ShapeNet dataset [2] is a large dataset of 3D meshes of objects. We experiment with
 a 40-class subset of the dataset, commonly referred to as ShapeNet40. We render each mesh as a
 binary 30 × 30 × 30 volume.
For all experiments we used LSTMs with 300 hidden neurons and 10 latent variables per generation
step. The context encoder fc (c, st−1 ) was varied for each task. For image inputs we used convolutions
and standard spatial transformers, and for volumes we used volumetric convolutions and VSTs. For
the class-conditional experiments, the context c is a one-hot encoding of the class. As meshes are
much lower-dimensional than volumes, we set the number of steps to be T = 1 when working with
this representation. We used the Adam optimizer [19] for all experiments.

3.1   Generating volumes

When ground-truth volumes are available we can directly train the model using the identity projection
operator (see section 2.1). We explore the performance of our model by training on several datasets.
We show in figure 4 that it can capture rich statistics of shapes, translations and rotations across the
datasets. For simpler datasets such as Primitives and MNIST3D (figure 4 left, middle), the model
learns to produce very sharp samples. Even for the more complex ShapeNet dataset (figure 4 right)
its samples show a large diversity of shapes whilst maintaining fine details.
3.2   Probabilistic volume completion and denoising

We test the ability of the model to impute missing data in 3D volumes. This is a capability that is
often needed to remedy sensor defects that result in missing or corrupt regions, (see for instance
[37, 6]). For volume completion, we use an unconditional volumetric model and alternate between
inference and generation, feeding the result of one into the other. This procedure simulates a Markov
chain and samples from the correct distribution, as we show in appendix A.10. We test the model by


                                                   5

## Page 6

550                                                       600                                          1050
                                                                                                                                                     Unconditional
                       Baseline model                                                                                                                1 context view
                                                                           550                                          1000                         2 context views
                 500                                                                                                                                 3 context views




      Bound (nats)                                              Bound (nats)                                 Bound (nats)
                                                                           500                                              950
                 450
                                                                           450                                              900

                 400
                                                                           400                                              850


                 350                                                       350                                              800
                                  12                       24                    2           6          12                        2          6            12
                                        Generation Steps                             Generation Steps                                 Generation Steps



Figure 6: Quantitative results: Increasing the number of steps or the number of contextual views
both lead to improved log-likelihoods. The baseline model (red-line) is a deterministic convnet
receiving 3 views as input. Left: Primitives. Middle: MNIST3D. Right: ShapeNet.


occluding half of a volume and completing the missing half. Figure 5 demonstrates that our model
successfully completes large missing regions with high precision. More examples are shown in the
appendix A.7.

3.3   Conditional volume generation

The models can also be trained with context representing the class of the object, allowing for class
conditional generation. We train a class-conditional model on ShapeNet and show multiple samples
for 10 of the 40 classes in figure 7. The model produces high-quality samples of all classes. We
note their sharpness, and that they accurately capture object rotations, and also provide a variety of
plausible generations. Samples for all 40 ShapeNet classes are shown in appendix A.8.
We also form conditional models using a single view of 2D contexts. Our results, shown in figure 8
indicate that the model generates plausible shapes that match the constraints provided by the context
and captures the multi-modality of the posterior. For instance, consider figure 8 (right). The model
is conditioned on a single view of an object that has a triangular shape. The model’s three shown
samples have greatly varying shape (e.g., one is a cone and the other a pyramid), whilst maintaining
the same triangular projection. More examples of these inferences are shown in the appendix A.9.

3.4   Performance benchmarking

We quantify the performance of the model by computing likelihood scores, varying the number of
conditioning views and the number of inference steps in the model. Figure 6 indicates that the number
of generation steps is a very important factor for performance (note that increasing the number of
steps does not affect the total number of parameters in the model). Additional context views generally
improves the model’s performance but the effect is relatively small. With these experiments we
establish the first benchmark of likelihood-bounds on Primitives (unconditional: 500 nats; 3-views:
472 nats), MNIST3D (unconditional: 410 nats; 3-views: 393 nats) and ShapeNet (unconditional: 827
nats; 3-views: 814 nats). As a strong baseline, we have also trained a deterministic 6-layer volumetric
convolutional network with Bernoulli likelihoods to generate volumes conditioned on 3 views. The
performance of this model is indicated by the red line in figure 6. Our generative model substantially
outperforms the baseline for all 3 datasets, even when conditioned on a single view.

3.5   Multi-view training

In most practical applications, ground-truth volumes are not available for training. Instead, data is
captured as a collection of images (e.g., from a multi-camera rig or a moving robot). To accommodate
this fact, we extend the generative model with a projection operator that maps the internal volumetric
representation hT to a 2D image x̂. This map imitates a ‘camera’ in that it first applies an affine
transformation to the volumetric representation, and then flattens the result using a convolutional
network. The parameters of this projection operator are trained jointly with the rest of the model.
Further details are explained in the appendix A.4.
In this experiment we train the model to learn to reproduce an image of the object given one or
more views of it from fixed camera locations. It is the model’s responsibility to infer the volumetric
representation as well as the camera’s position relative to the volume. It is clear to see how the
model can ‘cheat’ by generating volumes that lead to good reconstructions but do not capture the
underlying 3D structure. We overcome this by reconstructing multiple views from the same volumetric


                                                                                         6

## Page 7

table                                    airplane


       vase                                       bowl


       car                                       person


      laptop                                      cone


 Figure 7: Class-conditional samples: Given a one-hot encoding of class as context, the model
 produces high-quality samples. Notice, for instance, sharpness and variability of generations for
‘chair’, accurate capture of rotations for ‘car’, and even identifiable legs for the ‘person’ class. Videos
 of these samples can be seen at https://goo.gl/9hCkxs.


representation and using the context information to fix a reference frame for the internal volume. This
enforces a consistent hidden representation that generalises to new views.
We train a model that conditions on 3 fixed context views to reproduce 10 simultaneous random
views of an object. After training, we can sample a 3D representation given the context, and render it
from arbitrary camera angles. We show the model’s ability to perform this kind of inference in figure
9. The resulting network is capable of producing an abstract 3D representation from 2D observations
that is amenable to, for instance, arbitrary camera rotations.

3.6   Single-view training

Finally, we consider a mesh-based 3D representation and demonstrate the feasibility of training our
models with a fully-fledged, black-box renderer in the loop. Such renderers (e.g. OpenGL) accurately
capture the relationship between a 3D representation and its 2D rendering out of the box. This image
is a complex function of the objects’ colors, materials and textures, positions of lights, and that of
other objects. By building this knowledge into the model we give hints for learning and constrain its
hidden representation.
We consider again the Primitives dataset, however now we only have access to 2D images of the
objects at training time. The primitives are textured with a color on each side (which increases
the complexity of the data, but also makes it easier to detect the object’s orientation relative to the
camera), and are rendered under three lights. We train an unconditional model that given a 2D image,
infers the parameters of a 3D mesh and its orientation relative to the camera, such that when textured
and rendered reconstructs the image accurately. The inferred mesh is formed by a collection of 162
vertices that can move on fixed lines that spread from the object’s center, and is parameterized by the
vertices’ positions on these lines.
The results of these experiments are shown in figure 10. We observe that in addition to reconstructing
the images accurately (which implies correct inference of mesh and camera), the model correctly
infers the extents of the object not in view, as demonstrated by views of the inferred mesh from
unobserved camera angles.


4     Discussion

In this paper we introduced a powerful family of 3D generative models inspired by recent advances
in image modeling. When trained on ground-truth volumes, they can produce high-quality samples
that capture the multi-modality of the data. We further showed how common inference tasks, such
as that of inferring a posterior over 3D structures given a 2D image, can be performed efficiently
via conditional training. We also demonstrated end-to-end training of such models directly from 2D
images through the use of differentiable renderers. This demonstrates for the first time the feasibility
of learning to infer 3D representations in a purely unsupervised manner.


                                                     7

## Page 8

We experimented with two kinds of 3D representations: volumes and meshes. Volumes are flexible
and can capture a diverse range of structures, however they introduce modeling and computational
challenges due to their high dimensionality. Conversely, meshes can be much lower dimensional
and therefore easier to work with, and they are the data-type of choice for common rendering
engines, however standard paramaterizations can be restrictive in the range of shapes they can capture.
It will be of interest to consider other representation types, such as NURBS, or training with a
volume-to-mesh conversion algorithm (e.g., marching cubes) in the loop.




          c       x̂      h        r1      r2           c        x̂        h        r1    r2
Figure 8: Recovering 3D structure from 2D images: The model is trained on volumes, conditioned
on c as context. Each row corresponds to an independent sample h from the model given c.
We display x̂, which is h viewed from the same angle as c. Columns r1 and r2 display the
inferred 3D representation h from different viewpoints. The model generates plausible, but varying,
interpretations, capturing the inherent ambiguity of the problem. Left: MNIST3D. Right: ShapeNet.
Videos of these samples can be seen at https://goo.gl/9hCkxs.




        c1      c2      c3        r1      r2      r3        r4        r5       r6    r7    r8
Figure 9: 3D structure from multiple 2D images: Conditioned on 3 depth images of an object,
the model is trained to generate depth images of that object from 10 different views. Left: Context
views. Right: Columns r1 through r8 display the inferred abstract 3D representation h rendered
from different viewpoints by the learned projection operator. Videos of these samples can be seen at
https://goo.gl/9hCkxs.




                                                  8

## Page 9

x       x̂       r1      r2      r3           x       x̂       r1      r2      r3
Figure 10: Unsupervised learning of 3D structure: The model observes x and is trained to recon-
struct it using a mesh representation and an OpenGL renderer, resulting in x̂. We rotate the camera
around the inferred mesh to visualize the model’s understanding of 3D shape. We observe that
in addition to reconstructing accurately, the model correctly infers the extents of the object not in
view, demonstrating true 3D understanding of the scene. Videos of these reconstructions have been
included in the supplementary material. Best viewed in color. Videos of these samples can be seen at
https://goo.gl/9hCkxs.




                                                 9

## Page 10

References

 [1] Yuri Burda, Roger Grosse, and Ruslan Salakhutdinov. Importance weighted autoencoders. arXiv
     preprint:1509.00519, 2015.
 [2] Angel X Chang, Thomas Funkhouser, Leonidas Guibas, Pat Hanrahan, Qixing Huang, Zimo Li, Silvio
     Savarese, Manolis Savva, Shuran Song, Hao Su, et al. Shapenet: An information-rich 3d model repository.
     arXiv preprint:1512.03012, 2015.
 [3] Siddhartha Chaudhuri, Evangelos Kalogerakis, Leonidas Guibas, and Vladlen Koltun. Probabilistic
     reasoning for assembly-based 3d modeling. In ACM Transactions on Graphics (TOG), volume 30, page 35.
     ACM, 2011.
 [4] Christopher B Choy, Danfei Xu, JunYoung Gwak, Kevin Chen, and Silvio Savarese. 3d-r2n2: An unified
     approach for single and multi-view 3d object reconstruction. arXiv preprint:1604.00449, 2016.
 [5] Taco S Cohen and Max Welling. Transformation properties of learned visual representations. arXiv
     preprint arXiv:1412.7659, 2014.
 [6] Alexey Dosovitskiy, Jost Tobias Springenberg, and Thomas Brox. Learning to generate chairs with
     convolutional neural networks. In Proceedings of the IEEE Conference on Computer Vision and Pattern
     Recognition, pages 1538–1546, 2015.
 [7] SM Eslami, Nicolas Heess, Theophane Weber, Yuval Tassa, Koray Kavukcuoglu, and Geoffrey E Hinton.
     Attend, infer, repeat: Fast scene understanding with generative models. preprint:1603.08575, 2016.
 [8] Thomas Funkhouser, Michael Kazhdan, Philip Shilane, Patrick Min, William Kiefer, Ayellet Tal, Szymon
     Rusinkiewicz, and David Dobkin. Modeling by example. In ACM Transactions on Graphics (TOG),
     volume 23, pages 652–663. ACM, 2004.
 [9] Karol Gregor, Frederic Besse, Danilo Jimenez Rezende, Ivo Danihelka, and Daan Wierstra. Towards
     conceptual compression. arXiv preprint:1604.08772, 2016.
[10] Karol Gregor, Ivo Danihelka, Alex Graves, Danilo Jimenez Rezende, and Daan Wierstra. Draw: A
     recurrent neural network for image generation. In ICML, 2015.
[11] Sepp Hochreiter and Jürgen Schmidhuber. Long short-term memory. Neural computation, 9(8):1735–1780,
     1997.
[12] Max Jaderberg, Karen Simonyan, Andrew Zisserman, et al. Spatial transformer networks. In NIPS, pages
     2008–2016, 2015.
[13] Wu Jiajun, Zhang Chengkai, Xue Tianfan, Freeman William T., and Josh Tenenbaum. Learning a proba-
     bilistic latent space of object shapes via 3d generative-adversarial modeling. arXiv preprint: 1610.07584,
     2016.
[14] Danilo Jimenez Rezende, Shakir Mohamed, Ivo Danihelka, Karol Gregor, and Daan Wierstra. One-shot
     generalization in deep generative models. arXiv preprint:1603.05106, 2016.
[15] Danilo Jimenez Rezende, Shakir Mohamed, and Daan Wierstra. Stochastic backpropagation and approxi-
     mate inference in deep generative models. In ICML, 2014.
[16] Michael I Jordan, Zoubin Ghahramani, Tommi S Jaakkola, and Lawrence K Saul. An introduction to
     variational methods for graphical models. Machine learning, 37(2):183–233, 1999.
[17] Evangelos Kalogerakis, Siddhartha Chaudhuri, Daphne Koller, and Vladlen Koltun. A probabilistic model
     for component-based shape synthesis. ACM Transactions on Graphics (TOG), 31(4):55, 2012.
[18] D. P. Kingma and M. Welling. Auto-encoding variational bayes. In ICLR, 2014.
[19] Diederik Kingma and Jimmy Ba. Adam: A method for stochastic optimization. arXiv preprint
     arXiv:1412.6980, 2014.
[20] T Kulkarni, Ilker Yildirim, Pushmeet Kohli, W Freiwald, and Joshua B Tenenbaum. Deep generative
     vision as approximate bayesian computation. In NIPS 2014 ABC Workshop, 2014.
[21] Tejas D Kulkarni, Pushmeet Kohli, Joshua B Tenenbaum, and Vikash Mansinghka. Picture: A probabilistic
     programming language for scene perception. In Proceedings of the IEEE Conference on Computer Vision
     and Pattern Recognition, pages 4390–4399, 2015.
[22] Tejas D Kulkarni, Vikash K Mansinghka, Pushmeet Kohli, and Joshua B Tenenbaum. Inverse graphics
     with probabilistic cad models. arXiv preprint arXiv:1407.1339, 2014.
[23] Yann LeCun. The mnist database of handwritten digits. http://yann. lecun. com/exdb/mnist/, 1998.
[24] Matthew M Loper and Michael J Black. Opendr: An approximate differentiable renderer. In Computer
     Vision–ECCV 2014, pages 154–169. Springer, 2014.
[25] Vikash Mansinghka, Tejas D Kulkarni, Yura N Perov, and Josh Tenenbaum. Approximate bayesian image
     interpretation using generative probabilistic graphics programs. In NIPS, pages 1520–1528, 2013.
[26] Andriy Mnih and Danilo Jimenez Rezende. Variational inference for monte carlo objectives. arXiv
     preprint:1602.06725, 2016.
[27] Vinod Nair and Geoffrey E Hinton. 3d object recognition with deep belief nets. In NIPS, pages 1339–1347,
     2009.
[28] Luca Del Pero, Joshua Bowdish, Daniel Fried, Bonnie Kermgard, Emily Hartley, and Kobus Barnard.
     Bayesian geometric modeling of indoor scenes. In Computer Vision and Pattern Recognition (CVPR),
     2012 IEEE Conference on, pages 2719–2726. IEEE, 2012.


                                                     10

## Page 11

[29] Ruslan Salakhutdinov and Iain Murray. On the quantitative analysis of deep belief networks. In Proceedings
     of the 25th international conference on Machine learning, pages 872–879, 2008.
[30] Dave Shreiner. OpenGL reference manual: The official reference document to OpenGL, version 1.2.
     Addison-Wesley Longman Publishing Co., Inc., 1999.
[31] Richard Socher, Brody Huval, Bharath Bath, Christopher D Manning, and Andrew Y Ng. Convolutional-
     recursive deep learning for 3d object classification. In NIPS, pages 665–673, 2012.
[32] Hang Su, Subhransu Maji, Evangelos Kalogerakis, and Erik Learned-Miller. Multi-view convolutional
     neural networks for 3d shape recognition. In Proceedings of the IEEE International Conference on
     Computer Vision, pages 945–953, 2015.
[33] Rashmi Sundareswara and Paul R Schrater. Perceptual multistability predicted by search model for
     bayesian decisions. Journal of Vision, 8(5):12–12, 2008.
[34] Ronald J Williams. Simple statistical gradient-following algorithms for connectionist reinforcement
     learning. Machine learning, 8(3-4):229–256, 1992.
[35] David Wingate, Noah Goodman, Andreas Stuhlmueller, and Jeffrey M Siskind. Nonstandard interpretations
     of probabilistic programs for efficient inference. In NIPS, pages 1152–1160, 2011.
[36] Jiajun Wu, Ilker Yildirim, Joseph J Lim, Bill Freeman, and Josh Tenenbaum. Galileo: perceiving physical
     object properties by integrating a physics engine with deep learning. In NIPS, pages 127–135, 2015.
[37] Zhirong Wu, Shuran Song, Aditya Khosla, Fisher Yu, Linguang Zhang, Xiaoou Tang, and Jianxiong Xiao.
     3d shapenets: A deep representation for volumetric shapes. In Proceedings of the IEEE Conference on
     Computer Vision and Pattern Recognition, pages 1912–1920, 2015.
[38] T. Zhou, S. Tulsiani, W. Sun, J. Malik, and A. A. Efros. View synthesis by appearance flow. arXiv preprint,
     May 2016.




                                                      11

## Page 12

A     Appendix

A.1    Supplementary related work

Volumetric representations have been explored extensively for the tasks of object classification [32, 27, 31, 37],
object reconstruction from images [4], volumetric denoising [37, 4] and density estimation [37]. The model
we present in this paper extends ideas from the current state-of-the art in deep generative modelling of images
[10, 9, 14] to volumetric data. Since these models operate on smooth internal representations, they can be
combined with continuous projection operators more easily than prior work.
On the other hand, mesh representations allow for a more compact, yet still rich, representation space. When
combined with OpenGL, we can exploit these representations to more accurately capture the physics of the
rendering process. Related work include deformable-parts models [3, 8, 17] and approaches from inverse
graphics [36, 21, 7, 24].



A.2    Inference model

We use a structured posterior approximation that has an auto-regressive form, i.e. q(zt |z<t , x, c). This
distribution is parameterized by a deep network:


                     Read Operation      rt   = fr (x, st−1 ; φr )                                             (7)
                           Sample        zt   ∼ N (zt |µ(rt ,st−1 , c;φµ ),σ(rt ,st−1 , c; φσ ))               (8)


The ‘read’ function fr is parametrized in the same way as fw (st , ht−1 ; θh ). During inference, the states st are
computed using the same state transition function as in the generative model. We denote the parameters of the
inference model by φ = {φr , φµ , φσ }.
The variational loss function associated with this model is given by:

                                                                     PT
                F = −Eq(z1,...,T |x,c) [log pθ (x|z1,...,T , c)] +    t=1 KL[qφ (zt |z<t x)kp(zt )],           (9)


where z<t indicates the collection of all latent variables from iteration 1 to t − 1. We can now optimize this
objective function for the variational parameters φ and the model parameters θ by stochastic gradient descent.



A.3    Volumetric Spatial Transformers

Spatial transformers [12] provide a flexible mechanism for smooth attention and can be easily applied to both 2
and 3 dimensional data. Spatial Transformers process an input image x, using parameters h, and generate an
output ST(x, h):


                                       ST(x, h) = [κh (h) ⊗ κw (h)] ∗ x,


where κh and κw are 1-dimensional kernels, ⊗ indicates the tensor outer-product of the three kernels and ∗
indicates a convolution. Similarly, Volumetric Spatial Transformers (VST) process an input data volume x, using
parameters h, and generate an output VST(x, h):


                                 VST(x, h) = [κd (h) ⊗ κh (h) ⊗ κw (h)] ∗ x,


where κd , κh and κw are 1-dimensional kernels, ⊗ indicates the tensor outer-product of the three kernels
and ∗ indicates a convolution. The kernels κd , κh and κw used in this paper correspond to a simple affine
transformation of a 3-dimensional grid of points that uniformly covers the input image.


                                                         12

## Page 13

A.4    Learnable 3D → 2D projection operators
These projection operators or ‘learnable cameras’ are built by first applying a affine transformation to the
volumetric canvas cT using the Spatial Transformer followed a combination on 3D and 2D convolutions as
depicted in figure A.4.



                                                        3D                              2D
                       VST
                                                       conv                            conv




                                                        3D                              2D
                       VST
                                                       conv                            conv




                                                        3D                              2D
                       VST
                                                       conv                            conv


      volume         camera           volume                          image                            image
 hT (8xDxHxW)          sT           (8xDxHxW)                      (16x1xHxW)                        x (1xHxW)


Figure 11: Learnable projection operators: Multiple instances of the projection operator (with
shared parameters).


A.5    Stochastic Gradient Estimators for Expectations of Black-Box Functions
We employ a multi-sample extension of REINFORCE, inspired by [26, 1]. For each image we sample K
realizations of the inferred mesh for a fixed set of latent variables using a small Gaussian noise and compute its
corresponding render. The variance of the learning signal for each sample k is reduced by computing a ‘baseline’
using the K − 1 remaining samples. See [26] for further details. The estimator is easy to implement and we
found this approach to work well in practice even for relatively high-dimensional meshes.




                                                       13

## Page 14

A.6   Unconditional generation
In figures 12 and 13 we show further examples of our model’s capabilities at unconditional volume generation.




Figure 12: A strong generative model of volumes (Primitives): Left: Examples of training data.
Right: Samples from the model.




Figure 13: A strong generative model of volumes (MNIST3D): Left: Examples of training data.
Right: Samples from the model.




                                                    14

## Page 15

A.7   Volume completion
In figures 14, 15 and 16 we show the model’s capabilities at volume completion.




Figure 14: Completion using a model of 3D trained on volumes (Necker cube): Left: Full target
volume. Middle: First 8 steps of the MCMC chain completing the missing left half of the data volume.
Right: 100th iteration of the MCMC chain.




Figure 15: Completion using a model of 3D trained on volumes (Primitives): Left: Full target
volume. Middle: First 8 steps of the MCMC chain completing the missing left half of the data volume.
Right: 100th iteration of the MCMC chain.




Figure 16: Completion using a model of 3D trained on volumes (MNIST3D): Left: Full target
volume. Middle: First 8 steps of the MCMC chain completing the missing left half of the data volume.
Right: 100th iteration of the MCMC chain.




                                                    15

## Page 16

A.8    Class-conditional volume generation
In figure 17 we show samples from a class-conditional volumetric generative model for all 40 ShapeNet classes.


        chair                                      airplane

        table                                        plant

        vase                                          tent

         car                                         bowl

       laptop                                       person


       bathtub                                       cone

        bed                                          desk

        stool                                       dresser

        sofa                                       monitor

        toilet                                    night stand

      keyboard                                      bench

       mantel                                     flower pot

        radio                                      tv stand

      bookshelf                                      xbox

        door                                          cup

      glass box                                      lamp

       piano                                      range hood

      wardrobe                                       stairs

       guitar                                         tent

        sink                                         bottle


        Figure 17: Class-Conditional Volumetric Generation (ShapeNet): All 40 classes.



                                                     16

## Page 17

A.9   View-conditional volume generation
In figures 18, 19 and 20 we show samples from a view-conditional volumetric generative model for Primitives,
MNIST3D and ShapeNet respectively.




       c        x̂       h          r1       r2            c        x̂        h         r1       r2

Figure 18: Recovering 3D structure from 2D images (Primitives): The model is trained on
volumes, conditioned on c as context. Each row corresponds to an independent sample h from the
model given c. We display x̂, which is h viewed from the same angle as c. Columns r1 and r2
display the inferred 3D representation h from different viewpoints. The model generates plausible,
but varying, interpretations, capturing the inherent ambiguity of the problem.




       c        x̂       h          r1       r2            c        x̂        h         r1       r2

Figure 19: Recovering 3D structure from 2D images (MNIST3D): The model is trained on
volumes, conditioned on c as context. Each row corresponds to an independent sample h from the
model given c. We display x̂, which is h viewed from the same angle as c. Columns r1 and r2
display the inferred 3D representation h from different viewpoints. The model generates plausible,
but varying, interpretations, capturing the inherent ambiguity of the problem.




       c        x̂       h          r1       r2            c        x̂        h         r1       r2

Figure 20: Recovering 3D structure from 2D images (ShapeNet): The model is trained on volumes,
conditioned on c as context. Each row corresponds to an independent sample h from the model
given c. We display x̂, which is h viewed from the same angle as c. Columns r1 and r2 display the
inferred 3D representation h from different viewpoints. The model generates plausible, but varying,
interpretations, capturing the inherent ambiguity of the problem.



                                                    17

## Page 18

A.10     Volume completion with MCMC
When only part of the data-vector x is observed, we can approximately sample the missing part of the volume
conditioned on the observed part by building a Markov Chain. We review below the derivations from [15]
for completeness. Let xo and xu be the observed and unobserved parts of x respectively. The observed xo
is fixed throughout, therefore all the computations in this section will be conditioned on xo . The imputation
procedure can be written formally as a Markov chain on the space of missing entries xu with transition kernel
Kq (x0u |xu , xo ) given by
                                                    ZZ
                               Kq (x0u |xu , xo ) =    p(x0u , x0o |z)q(z|x)dx0o dz,                      (10)

where x = (xu , xo ).
Provided that the recognition model q(z|x) constitutes a good approximation of the true posterior p(z|x), (10)
can be seen as an approximation of the kernel
                                                  ZZ
                               K(x0u |xu , xo ) =    p(x0u , x0o |z)p(z|x)dx0o dz.                        (11)

The kernel (11) has two important properties: (i) it has as its eigen-distribution the marginal p(xu |xo ); (ii)
K(x0u |xu , xo ) > 0 ∀xo , xu , x0u . The property (i) can be derived by applying the kernel (11) to the marginal
p(xu |xo ) and noting that it is a fixed point. Property (ii) is an immediate consequence of the smoothness of the
model.
We apply the fundamental theorem for Markov chains and conclude that given the above properties, a Markov
chain generated by (11) is guaranteed to generate samples from the correct marginal p(xu |xo ).
In practice, the stationary distribution of the completed data will not be exactly the marginal p(xu |xo ), since we
use the approximated kernel (10). Even in this setting we can provide a bound on the L1 norm of the difference
between the resulting stationary marginal and the target marginal p(xu |xo )
Proposition A.1 (L1 bound on marginal error ). If the recognition model q(z|x) is such that for all z
                                         Z
                                              q(z|x)p(x)
                             ∃ε > 0 s.t.                   − p(x|z) dx ≤ ε                                     (12)
                                                  p(z)
then the marginal p(xu |xo ) is a weak fixed point of the kernel (10) in the following sense:
                    Z Z
                               Kq (x0u |xu , xo ) − K(x0u |xu , xo ) p(xu |xo )dxu dx0u < ε.
                                                                    
                                                                                                               (13)


Proof.
                           Z Z
                              Kq (x0u |xu , xo )−K(x0u |xu , xo ) p(xu |xo )dxu dx0u
                                                                

                          Z ZZ
                         = |   p(x0u , x0o |z)p(xu , xo )[q(z|xu , xo )

                         −p(z|xu , xo )]dxu dz|dx0u
                           Z Z
                                                               p(x) p(z)
                         =       p(x0 |z)p(x)[q(z|x) − p(z|x)]           dxdz dx0
                                                               p(z) p(x)
                           Z Z
                                                     p(x)
                         =       p(x0 |z)p(z)[q(z|x)      − p(x|z)]dxdz dx0
                                                     p(z)
                           Z Z                Z
                                                        p(x)
                         ≤     p(x0 |z)p(z)      q(z|x)      − p(x|z) dxdzdx0
                                                        p(z)
                         ≤ε,
where we apply the condition (12) to obtain the last statement.

That is, if the recognition model is sufficiently close to the true posterior to guarantee that (12) holds for some
acceptable error ε than (13) guarantees that the fixed-point of the Markov chain induced by the kernel (10) is no
further than ε from the true marginal with respect to the L1 norm.




                                                        18
