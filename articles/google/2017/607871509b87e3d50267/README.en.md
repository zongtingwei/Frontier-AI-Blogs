# Sharp Minima Can Generalize For Deep Nets

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/997b6a7863cf10bb834b25d23984e2f614d4039d004240fd24f8683646b1e7da.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-05-15

This ICML 2017 technical report (arXiv:1703.04933, by Laurent Dinh, Razvan Pascanu, Samy Bengio, and Yoshua Bengio) challenges the popular assumption that flat minima yield better generalization. Exploiting non-identifiability from the non-negative homogeneity of ReLU networks (the alpha-scale transform (theta1,theta2) -> (alpha*theta1, alpha^-1*theta2) leaves model behavior unchanged), the authors constructively prove that for one-hidden-layer rectified networks any minimum can have arbitrarily large volume-based epsilon-flatness (Theorem 2); via equivalent reparameterizations the Hessian spectral norm or any number of eigenvalues can be scaled arbitrarily up or down (Theorems 3-5); every minimum is observationally equivalent to both an arbitrarily sharp and an arbitrarily flat one; and Keskar et al.'s epsilon-sharpness is similarly manipulable. Further, if reparameterizations such as weight normalization are allowed, the loss surface geometry can be changed arbitrarily without affecting generalization, and the choice of input representation also affects gradient-based generalization measures (Appendix C additionally shows this class of loss functions is not Lipschitz continuous). The conclusion is that, absent a specific parameterization and input representation, flatness cannot serve as an explanation of generalization.

## Practical use

Useful for understanding why flat/sharp-minima-style generalization metrics are unreliable in deep networks, helping researchers avoid geometric artifacts when designing or interpreting Hessian- and sharpness-based experiments. The report provides constructive proofs showing how each definition (volume epsilon-flatness, Hessian spectral norm and trace, epsilon-sharpness) can be manipulated, serving as a theoretical reference for evaluating the validity of generalization measures.

## Evidence and limitations

The conclusions are mainly structural theoretical arguments and constructive counterexamples for non-negatively homogeneous models (ReLU, leaky ReLU, maxout, deep linear networks), with no new large-scale experimental validation. The authors also could not refute random-subspace epsilon-sharpness or Chaudhari et al.'s wide-valley notion (the report explicitly states they could not prove analogous issues for the random-subspace version); the arguments target supervised scalar-output problems, and some results are first proven for one-hidden-layer bias-free networks before generalization, so they do not directly deny empirical correlations between flatness and generalization under specific parameterizations.

[Source](https://arxiv.org/pdf/1703.04933)
