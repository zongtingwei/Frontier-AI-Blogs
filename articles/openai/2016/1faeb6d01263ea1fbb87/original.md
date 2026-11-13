# Weight normalization: A simple reparameterization to accelerate training of deep neural networks

Source: https://openai.com/index/weight-normalization

# Weight normalization: A simple reparameterization to accelerate training of deep neural networks

![Weight Normalization A Simple Reparameterization To Accelerate Training Of Deep Neural Networks](https://images.ctfassets.net/kftzwdyauwt9/44a6d247-bfec-43f6-e13d229a9468/f6bb97a5863649686a20688e5e72a882/weight-normalization-a-simple-reparameterization-to-accelerate-training-of-deep-neural-networks.png?w=3840&q=90&fm=webp)

## Abstract

We present weight normalization: a reparameterization of the weight vectors in a neural network that decouples the length of those weight vectors from their direction. By reparameterizing the weights in this way we improve the conditioning of the optimization problem and we speed up convergence of stochastic gradient descent. Our reparameterization is inspired by batch normalization but does not introduce any dependencies between the examples in a minibatch. This means that our method can also be applied successfully to recurrent models such as LSTMs and to noise-sensitive applications such as deep reinforcement learning or generative models, for which batch normalization is less well suited. Although our method is much simpler, it still provides much of the speed-up of full batch normalization. In addition, the computational overhead of our method is lower, permitting more optimization steps to be taken in the same amount of time. We demonstrate the usefulness of our method on applications in supervised image recognition, generative modelling, and deep reinforcement learning.

## Authors

## Related articles

[View all](https://openai.com/news/)
