---
article_id: 3b1df2a3952a2eeb28f0
source_content_hash: 32968cb65382bcbc0a6d975b5675ab547aff648c75c70a8696cb6ace7363b177
source_summary_hash: 58da9ccb778a6c8711f2704a35d9139295b034eef01b1929625ae6ce5c61a91a
generated_at: '2026-11-16T15:52:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This demonstrates for the first time the feasibility of learning to
  infer 3D representations of the world in a purely unsupervised manner.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: 027c3e181e4c9a9b54d60383d9100735e0082877bfc17bd5bce2360ef7e2ef8e
---

# Unsupervised Learning of 3D Structure from Images: Technical Report on Volumetric and Mesh Generative Models

This NIPS 2016 technical report from Google DeepMind introduces a family of deep generative models of 3D structure that use voxels or meshes as latent 3D representations and recover 3D structure from 2D images via variational inference. The model generates latent state canvases step by step with an LSTM and uses three projection operators (identity voxel projection, a learnable 3D-to-2D neural projection, and fixed OpenGL mesh rendering); the mesh path uses REINFORCE-based multi-sample gradient estimation to handle the non-differentiable black-box renderer. Experiments cover the Necker cube (40x40x40 volumes with a central 10x10x10 wireframe cube), Primitives, MNIST3D, and ShapeNet40 (the latter three rendered as 30x30x30 binary volumes), showing high-quality volumetric sampling, MCMC-based volume completion (after occluding half), class-conditional generation, and the first likelihood benchmark for 3D density modeling: Primitives 500 nats unconditional and 472 nats with 3 views; MNIST3D 410/393 nats; ShapeNet 827/814 nats, all beating a 6-layer deterministic convolutional baseline given 3 views. Multi-view experiments reconstruct 10 random views from a fixed reference frame to prevent the model from 'cheating'; in single-view experiments the mesh model is trained end-to-end from 2D images alone, and inferred meshes render correctly from unseen angles, demonstrating for the first time the feasibility of learning 3D representations in a purely unsupervised manner.

## Practical use

Serves as an early benchmark reference for unsupervised 3D structure inference and 3D generative modeling: the reported likelihoods, dataset constructions (Necker cube, Primitives, MNIST3D, ShapeNet40), and projection operator designs can be used to reproduce or compare 3D density modeling methods; the MCMC volume completion, class/view-conditional generation, and multi-view consistency training setups offer concrete guidance for designing similar systems.

## Evidence and limitations

All experiments use synthetic or rendered data (mostly 30x30x30 voxel resolution, 40x40x40 for the Necker cube) with no validation on real photos, and likelihoods are variational lower bounds rather than exact values. The unsupervised result depends on a fixed reference frame with a learnable projection operator or multi-view consistency; the REINFORCE gradient variance and training stability of the mesh path were only tested on the simpler Primitives mesh task, and the 2016 report reflects the state of the art at that time.

[Source](https://arxiv.org/pdf/1607.00662)
