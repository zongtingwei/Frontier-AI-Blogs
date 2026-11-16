# From LR to ELR: A Better Heuristic for Pretraining Dynamics

Source: https://hunyuan.tencent.com/elr

![Clipboard_Screenshot_1785920196.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080516563630_28c59be2fc21524ca77ae6700c813cc6.png

*!12 Figure 1.  Modded-nanoGPT Track 3 optimization benchmark results.!* **!12 Our MuonH + minus-square-root schedule!** *!12 reaches the 3.28 validation loss target at step 3175, setting a new SOTA for MuonH.!*

# Introduction

When training Large Language Models (LLMs), the learning rate (LR) is often treated as the main knob controlling optimization speed. For a standard update on weight $\mathbf{w}_{t}$ at iteration $t$,
$$
\begin{equation}
\mathbf{w}_{t+1} = \underbrace{(1 - \eta_t \lambda)}_{\text{weight decay}} \mathbf{w}_{t} - \eta_t\; \texttt{Opt} (\underbrace{\nabla f(\textbf{w}_t)}_{\text{gradient}}),\tag{1}
\end{equation}
$$
the learning rate $\eta_t$ scales the optimizer's update $\texttt{Opt} (\nabla f(\textbf{w}_t))$, which often changes both the parameter's magnitude and direction [^ref1]. 

However, the widespread use of normalization layers introduces the scale-invariance[^ref_scale_invariance][^ref_scale_invariance_2] to many weights in LLMs:
$$
\mathbf{w} \text{ is scale-invariant if }\quad  f(c\,\mathbf{w}) = f(\mathbf{w}) \quad \forall c>0.
$$
In scale-invariant weights, the direction of the weights matters more than their magnitude, yet the normal LR does not directly control these directional dynamics. Indeed, LR tuning is often challenging in LLM pretraining: the optimal LR can vary with architecture, model size, and data scale, often demanding practitioners to fit hyperparameter scaling laws for every new configuration.

This motivates the notion of *angular update size (AUS)* [^ref6], which measures the directional change as the distance between unit-normalized weight matrices at consecutive steps:
$$
\text{AUS} 
:= \left\Vert \frac{\mathbf{w}_{t+1}}{\Vert\mathbf{w}_{t+1}\Vert} - \frac{\mathbf{w}_t}{\Vert\mathbf{w}_t\Vert} \right\Vert
.
$$
Prior studies [^ref1] [^ref2] [^ref_spherical] [^ref_intrinsic_lr] on AUS originate from analyses of weight decay, which shrinks the weight norm and thereby promotes directional changes. 

In this post, we focus on directly controlling the AUS during LLM training. Specifically, we rewrite the update rule in Eq. (1) as follows and explicitly control the AUS via the *effective learning rate (ELR)* $\eta_t^\star$ below:
$$
\mathbf{w}_{t+1} = (1-\eta \lambda )\mathbf{w}_{t} - \eta^\star_t\frac{\Vert \mathbf{w}_{t} \Vert\texttt{Opt}_t}{\Vert \texttt{Opt}_t \Vert}, \text{ where } \eta^\star_t := \frac{\eta\Vert \texttt{Opt}_t \Vert}{\Vert \mathbf{w}_{t} \Vert}
$$
Compared to LR, we show that ELR is a better heuristic as a tunable hyperparameter. We summarize our findings as follows:

- Direct control of AUS naturally **leads to the recent Hyperball optimization** method [^ref_hyperball], in which LR implicitly serves as ELR. Matching the AUS trajectories of standard optimizers and their Hyperball variants produces nearly identical loss curves. 
- **ELR enables more accurate loss prediction** under the multi-power law (MPL) model [^ref_multi], and **optimal ELR transfers more reliably** across model widths and depths. 
- Inspired by the intrinsic patterns of AUS, we propose the minus-square-root schedule, which **improves the previous Track3-MuonH SOTA by 75 steps**, reaching the target loss of 3.28 in 3,175 steps. It also outperforms linear and WSD baselines in 6B-MoE training and across a scaling ladder.

# AUS, ELR, and Hyperball Optimization

**Defining AUS.**  Let $\mathbf{\widehat{w}}_{t} := \frac{\mathbf{w}_t}{\Vert\mathbf{w}_t\Vert}$, we define AUS through the directional update:
$$
\mathrm{AUS} :=
\Vert \mathbf{\widehat{w}}_{t+1} - \mathbf{\widehat{w}}_{t} \Vert 
\approx \frac{\eta_t\Vert \texttt{Opt}_t^{\perp} \Vert }{\Vert \mathbf{w}_{t+1} \Vert},  
\text{ with } \texttt{Opt}_t^{\perp} = (I - \mathbf{\widehat{w}}_t\mathbf{\widehat{w}}_{t}^\top) \texttt{Opt}_t.
$$

+++ **Proof Sketch**
Consider the update rule, we have:
$$\begin{aligned}\mathbf{w}_{t+1} &= (1-\eta_t \lambda )\mathbf{w}_{t} - \eta_t \texttt{Opt}_t \\ &= \left((1-\eta_t\lambda) \Vert\mathbf{w}_{t} \Vert  - \eta_t \langle \mathbf{\widehat{w}}_t, \texttt{Opt}_t\rangle\right) \mathbf{\widehat{w}}_{t} - \eta_t \texttt{Opt}_t^\perp \end{aligned}$$
Define $C = (1-\eta_t\lambda) \Vert\mathbf{w}_{t} \Vert  - \eta_t \langle \mathbf{\widehat{w}}_t, \texttt{Opt}_t\rangle$, we have:
$$\begin{aligned} \Vert \mathbf{w}_{t+1}\Vert=  \Vert C \mathbf{\widehat{w}}_{t} - \eta_t \texttt{Opt}_t^\perp \Vert = \sqrt{C^2 + \eta_t^2 \Vert \texttt{Opt}_t^\perp \Vert^2 } \end{aligned}$$
Thus,
$$\begin{aligned}\Vert \mathbf{w}_{t+1}\Vert^2 - C^2 &= \eta_t^2 \Vert \texttt{Opt}_t^\perp \Vert^2 \\ (\Vert \mathbf{w}_{t+1}\Vert - C) (\Vert \mathbf{w}_{t+1}\Vert + C) &=\eta_t^2 \Vert \texttt{Opt}_t^\perp \Vert^2 \\ \Vert \mathbf{w}_{t+1}\Vert - C&= \frac{\eta_t^2 \Vert \texttt{Opt}_t^\perp \Vert^2 }{\Vert \mathbf{w}_{t+1}\Vert + C} \end{aligned}$$
Taking this back to the update rule, by normalizing the weights, we have:
$$\begin{aligned} \mathbf{\widehat{w}}_{t+1} &= \frac{C}{\Vert \mathbf{{w}}_{t+1}\Vert} \mathbf{\widehat{w}}_{t} - \frac{\eta_t}{\Vert \mathbf{{w}}_{t+1}\Vert} \texttt{Opt}_t^\perp\\\mathbf{\widehat{w}}_{t+1} - \mathbf{\widehat{w}}_{t} &= \frac{C - \Vert \mathbf{w}_{t+1}\Vert}{\Vert \mathbf{w}_{t+1}\Vert} \mathbf{\widehat{w}}_{t} - \frac{\eta_t}{\Vert \mathbf{w}_{t+1}\Vert} \texttt{Opt}_t^\perp \\ \mathbf{\widehat{w}}_{t+1} - \mathbf{\widehat{w}}_{t} &= -\frac{\eta_t^2\Vert \texttt{Opt}_t^\perp \Vert^2 }{\Vert \mathbf{w}_{t+1}\Vert (\Vert \mathbf{w}_{t+1}\Vert + C)} \mathbf{\widehat{w}}_{t} - \frac{\eta_t}{\Vert \mathbf{w}_{t+1}\Vert} \texttt{Opt}_t^\perp\end{aligned}$$
For sufficiently small $\eta_t$,
$$\Vert \mathbf{w}_{t+1}\Vert + C \geq 2C \geq \Vert \mathbf{w}_t\Vert.$$
Hence,
$$\Vert \mathbf{w}_{t+1} \Vert(\Vert \mathbf{w}_{t+1}\Vert + C) \geq \frac{\Vert \mathbf{w}_{t}\Vert}{2} \Vert \mathbf{w}_t \Vert = \frac{\Vert \mathbf{w}_{t}\Vert^2}{2}.$$
Thus,
$$\left\Vert \frac{\eta_t^2\Vert \texttt{Opt}_t^\perp \Vert^2 }{\Vert \mathbf{w}_{t+1}\Vert (\Vert \mathbf{w}_{t+1}\Vert + C)} \mathbf{\widehat{w}}_{t} \right\Vert \leq \frac{2\eta_t^2\Vert \texttt{Opt}_t^\perp \Vert^2}{\Vert \mathbf{w}_{t}\Vert^2}$$
Finally,
$$\mathbf{\widehat{w}}_{t+1} - \mathbf{\widehat{w}}_{t} =  - \frac{\eta_t}{\Vert \mathbf{w}_{t+1}\Vert} \texttt{Opt}_t^\perp  + \mathcal{O}(\eta_t^2).$$
+++

![Clipboard_Screenshot_1785398566.png#320px #146px  #float-right](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026073016030443_0a853c68dc97c175ab80e690c1baef6a.png

Let $\theta$  denote the angle between $\mathbf{w}_{t+1}$  and $\mathbf{w}_t$, the AUS is approximately $\sin \theta$: 

$$
\sin \theta = \frac{\Vert (I - \mathbf{\widehat{w}}_{t}\mathbf{\widehat{w}}_{t}^\top)(\mathbf{w}_{t+1} - \mathbf{w}_t)\Vert}{\Vert \mathbf{w}_{t+1}\Vert} = \frac{\eta_t\Vert \texttt{Opt}_t^{\perp} \Vert }{\Vert \mathbf{w}_{t+1} \Vert}.
$$

That said, AUS captures the angular change in model weights, providing a faithful proxy for step size in scale-invariant models. 

Then, what happens if we control AUS directly?

**Tuning ELR.** We decompose $\eta'_t := \frac{\eta_t\Vert \texttt{Opt}_t^{\perp} \Vert }{\Vert \mathbf{w}_{t+1} \Vert}$ from a standard update:
$$
\begin{aligned}
\mathbf{w}_{t+1} &= (1-\eta \lambda )\mathbf{w}_{t} - \eta'_t \frac{\Vert \mathbf{w}_{t+1} \Vert\texttt{Opt}_t}{\Vert \texttt{Opt}_t^{\perp}\Vert} \quad\text{s.t.}\quad \Vert \mathbf{\widehat{w}}_{t+1} - \mathbf{\widehat{w}}_{t} \Vert\approx\eta_t' \\
\end{aligned}
$$
Under this rule, we tune $\eta_t'$ directly to control AUS. However, $\Vert \mathbf{w}_{t+1} \Vert$  is unavailable, and explicitly obtaining the orthogonal component $\texttt{Opt}_t^{\perp}$  introduces additional computational cost.

To address these, we approximate the $\eta'_t$ with the notion of ELR, $\eta^\star_t := \frac{\eta_t\Vert \texttt{Opt}_t \Vert }{\Vert \mathbf{w}_{t} \Vert}$, and the corresponding update rule changes to:
$$
\begin{equation}
\mathbf{w}_{t+1} = (1-\eta \lambda )\mathbf{w}_{t} - \eta^\star_t\Vert \mathbf{w}_{t}\Vert \texttt{N}(\texttt{Opt}_t), \text{ where } \texttt{N}(\mathbf{x}) = \frac{\mathbf{x}}{\Vert \mathbf{x} \Vert}. \tag{2}
\end{equation}
$$
This approximation relies on two assumptions: 
1. $\Vert\mathbf{w}_{t+1} \Vert \approx \Vert\mathbf{w}_{t}\Vert$. Weight decay reduces the weight norm, while the optimizer update often expands it. As training progresses, these two effects gradually balance, and the weight norm becomes stationary. 
2. $\langle \texttt{Opt}_t, \mathbf{w}_t\rangle \approx 0$. For a scale-invariant objective, the gradient is exactly orthogonal to the weights, i.e., $\langle \nabla f(\mathbf{w}_t), \mathbf{w}_t\rangle = 0$. Therefore, the gradient-based update is approximately orthogonal to the parameters, particularly in high-dimensional spaces.

> Recently, manifold optimization has attracted growing interest in optimizer design [^ref_modular] [^ref_jianlin] [^ref_sso] [^ref_mano] , where each update is projected onto the tangent space of the target manifold. For example, consider a hypersphere embedded in Euclidean space; the tangent space at the current iterate consists of all vectors orthogonal to the current weight vector. Hence, our second assumption naturally holds. 

**Connecting Hyperball optimization.** Let us revisit our first assumption. The relation $\Vert \mathbf{w}_{t+1}\Vert \approx \Vert \mathbf{w}_t \Vert$ does not hold universally, especially at the beginning of the training. A direct fix is to enforce a fixed weight norm by design, i.e., $\Vert \mathbf{w}_{t}\Vert = \Vert \mathbf{w}_0 \Vert$. Consequently, weight decay becomes redundant:
$$
\begin{aligned}
\mathbf{w}_{t+1} = \Vert \mathbf{w}_{0} \Vert \cdot \texttt{N}\left(\mathbf{w}_{t} - \eta^\star_t\Vert \mathbf{w}_{0}\Vert \texttt{N}(\texttt{Opt}_t)\right).
\end{aligned}
$$

Notably, replacing $\Vert\mathbf{w}_0\Vert$ with a configurable hyperparameter $R$ leads to the recently proposed *Hyperball optimizers* [^ref_hyperball]

$$
\begin{aligned}
\mathbf{w}_{t+1} = R \cdot \texttt{N}\left(\mathbf{w}_t - \eta_t^\star R \cdot \texttt{N}(\texttt{Opt}_t) \right),
\end{aligned}
$$
which leads to 20-30% speedup over standard optimizers with weight decay as in Eq. (1). A similar idea dates back to *Van Laarhoven (2017)* [^ref2], who proposed fixing the weight norm to remove weight decay. 

Our derivation aligns with the motivation of Hyperball optimizers: its LR implicitly serves as the ELR, enabling direct control of AUS. To further validate its AUS control ability, we design a special experiment: 
- **Baseline.** We train a scale-invariant GPT-2 model (124M) with Adam/Muon and record the AUS at every update step.
- **AUS as LR.** We replace Adam/Muon with their Hyperball variants, and use the AUS trajectories recorded from the baseline run as the new LR schedule.

As shown in Fig. 2, replaying the AUS trajectories as LR schedules causes the Hyperball optimizers to reproduce nearly identical AUS curves as their base optimizers, indicating that LR in Hyperball implicitly serves as ELR and precisely controls AUS. Moreover, once the AUS trajectories are aligned, the Hyperball optimizers produce similar loss curves to their base optimizers, suggesting that AUS is one of the principal quantities governing training dynamics.

![Clipboard_Screenshot_1785917868.png#center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/e3076a8f/2026080516182574_c4618616b5a1dd20230e651b39b8205b.png

*!12 Figure 2.  Replaying the AUS trajectories of base optimizers as LR schedules causes Hyperball optimizers to produce nearly identical loss and AUS curves. The top row shows the AUS curves, the middle row shows the loss trajectories, while the bottom row shows their loss differences.!*

::: info **Models Without Scale Invariance.**
For a standard GPT-2 model (non-scale invariant), the loss curves still largely overlap, though the loss curve diverged more in the early stages. We attribute this difference to Hyperball fixing the weight norm at a relatively small initialization value, which can be mitigated by carefully tuning the initialization scale.
:::

**Enhancing AUS control with tangent momentum.** Let us revisit our second assumption: $\langle \texttt{Opt}_t, \mathbf{w}_t\rangle \approx 0$. Although $\langle \nabla f(\mathbf{w}_t), \mathbf{w}_t\rangle = 0$ holds in scale-invariant models, the momentum $\mathbf{m}_{t}$ may not remain orthogonal to the current weights, as it accumulates gradients from previous iterates. We thus project the momentum onto the tangent space at the current weights:
$$\begin{aligned}
&\mathbf{m}_{t} = (1 - \beta) \mathbf{m}_{t-1} + \beta \nabla f(\mathbf{w}_t) \\
\texttt{Tangent Momentum: }&\mathbf{m}_{t} ^{\perp} = (I - \widehat{\mathbf{w}}_t\widehat{\mathbf{w}}_t^\top) \mathbf{m}_{t} \\
 \end{aligned}
$$

We compare vanilla MuonH and MuonH using tangent momentum, namely MuonH-T. In Fig. 3, MuonH-T produces the AUS trajectory that aligns more closely with its LR schedule and achieves a slightly lower validation loss. 

![Clipboard_Screenshot_1785920515.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080517020359_57796dfbc185aeb1018af6ba0c28b9bf.png

*!12 Figure 3.  Tangent momentum refines the AUS control of Hyperball optimizers. Both LR schedules and AUS trajectories are shown for MuonH and MuonH-T.!*

*In summary*, we define the notion of the AUS and propose to control it via ELR. Interestingly, this perspective leads to the popular Hyperball optimizers. In the remainder of this post, we will use Hyperball optimizers as a testbed to study the properties of ELR. 

<div style="margin: 24px 0; overflow: hidden; border-radius: 10px; background: #e8f0fa;">
  <div style="padding: 12px 20px; background: #e8f0fa; color: black; font-weight: 0;">
    **Takeaway:** AUS can be explicitly controlled via ELR, and Hyperball optimizers implictly adopts ELR as its normal LR. 
  </div>
</div>

#  What's Good About ELR?

In this section, let us take a closer look at two special properties of ELR. 

**Property I. ELR enables more accurate predictions of the loss trajectories.** A common experience in pretraining is that if two training runs share similar cumulative LRs $\sum_{i=1}^t\eta_i$, they tend to achieve similar final losses. Motivated by this, *Luo et al. (2025)* [^ref_multi] proposed the *multi-power law (MPL)* model, which predicts the validation loss from the LR schedule. Similar approaches were also noted by *Tissue et al. (2024)* [^ref_anneal] and *Li et al. (2025)* [^ref_fsl].  

Let us briefly recap the MPL model. It consists of two terms: one captures the cumulative LR, while the other accounts for the effect of LR decay. The original LR decay term involves complex nonlinear expressions. For simplicity, we adopt a simpler variant that removes this nonlinear component while retaining strong predictive performance. See the equation below:
$$
\begin{aligned}
\mathcal{L}(t) 
&= L_0 + \underbrace{A  \left(\sum_{i=1}^t\eta_i + S_w\right)^{-\alpha}}_{\text{Cum. LR contribution}} - \underbrace{B\sum_{i=1}^t(\eta_{i-1} - \eta_i) }_{\text{LR decay contribution}} \\
&= L_0 + A  \left(\sum_{i=1}^t\eta_i + S_w\right)^{-\alpha} - B \eta_t
\end{aligned}
$$
This model has 4 fitted parameters: $L_0, A, \alpha$, and $B$. Notably, $S_w$  denotes the cumulative LR during warmup, and $i=1$  corresponds to the first step after warmup. 

To compare the predictive power of LR and ELR, we replace the LR $\eta$  in the MPL model with the ELR $\eta^\star$. We fit both models using 65 Muon runs from a sweep under linear or warm-stable-decay (WSD) schedules. In Fig. 4, we evaluate the MPL models in two settings:

- **In-sample fit.** The top row compares the observed validation-loss trajectories with predictions on the runs used for fitting models. The ELR-based models follow the observed trajectories more closely than the LR-based counterparts.
- **Held-out generalization.** The bottom row evaluates the MPL models on unseen runs. We hold out each of six runs in turn, re-fit the model on the remaining runs, and predict the losses of the held-out run. The ELR-based predictions align more closely with the observed losses.

![mpl_linear_wsd.png#790px #438px #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026072715031010_6eb18db04f97290dc5483c61bf364d97.png

*!12 Figure 4.  Comparison between ELR-based and LR-based MPL models. The top row presents in-sample fit, and the bottom row demonstrates held-out generalization. ELR-based model predicts the loss more accurately across both settings.!*

 > We note that our experiments consider predictions under the same schedules. In contrast, *Luo et al. (2025)* [^ref_multi] fit their models across multiple schedule shapes and showed generalization to previously unseen ones.

Across both settings, ELR consistently yields more accurate loss predictions than LR, suggesting that it better captures the training dynamics.

**Property II. ELR transfers more reliably across model scales.** LR transfer is a central challenge in large-scale pretraining. The goal is to tune LRs on smaller models and apply them directly to larger-scale training runs. In *Wen et al. (2026)* [^ref_hyperball], Hyperball optimizers show strong LR transferability across model scales. They attribute this transferability to its direct control over AUS. This raises a natural question: is the hyperspherical constraint necessary, or does ELR alone provide this transferability?

To verify this, we consider the update rule in Eq. (2):
$$
\mathbf{w}_{t+1} = (1-\eta \lambda )\mathbf{w}_{t} - \eta^\star_t\Vert \mathbf{w}_{t}\Vert \texttt{N}(\texttt{Opt}_t).
$$
This rule allows us to tune ELR without constraining the weight norm.

We first perform a width-scaling sweep on the scale-invariant GPT-2 model, varying the model width while keeping the other training setup fixed. In Fig. 5, the optimal normal LR shifts noticeably with width, whereas the optimal ELR remains within a much narrower range. We next perform a depth-scaling sweep by varying only the number of layers. Again, the optimal ELR remains stable across depths. Yang et al. (2026) [^ref_jingzhao] also shows that hyperparameter scakubg law for ELR can be more accurate than those for LR.

![width_depth_scaling_val_loss_vs_lr.png#center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026072715011567_1a6f01d58f4e63e121f65df5c222903e.png

*!12 Figure 5. Comparison of LR and ELR transferability across model scales. ELR is tuned directly using the update rule in Eq. (2), while LR is tuned using the standard update rule. Muon is used as the base optimizer in both settings.!*

We note that the optimal ELR scheme does **not** transfer reliably across different training horizons. More broadly, scheduling ELR exhibits substantially different behavior from scheduling the normal LR. Next, we will delve deeper into ELR scheduling.

<div style="margin: 24px 0; overflow: hidden; border-radius: 10px; background: #e8f0fa;">
  <div style="padding: 12px 20px; background: #e8f0fa; color: black; font-weight: 0;">
    **Takeaway:** ELR serves as a more predictive and transferable heuristic than normal LR. 
  </div>
</div>

# Intriguing Patterns of AUS

We have seen appealing benefits of controlling ELR. However, we still need to understand how ELR should be scheduled throughout training. We have two questions: 
::: center  
**What** *is the optimal ELR schedule?* **How** *does it transfer across training horizons?*
:::
As the space of possible ELR schedules is vast, we analyze AUS trajectories from standard, non-Hyperball Muon training with commonly used LR schedules to uncover effective ELR scheduling patterns. By sweeping the warmup length and peak LR under WSD, cosine, and linear schedules, we plot both the LR schedules and the corresponding AUS trajectories for each weight matrix in Fig. 6. 


![Clipboard_Screenshot_1785920236.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080516572188_50dad8b08346113b62955091db10948e.png


![Clipboard_Screenshot_1785920255.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080516573828_f8484b991b26e8e679c1635f6b747178.png


![Clipboard_Screenshot_1785920276.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080516575931_5ce477ef593dbf3e4794041165b6bade.png


![Clipboard_Screenshot_1785920296.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080516582085_bc70d5c14e1f7233f51c0582a446e565.png


![Clipboard_Screenshot_1785920313.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080516583732_3aba5b99b49e19902321d9ab072da5fe.png


![Clipboard_Screenshot_1785920328.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080516585011_27228ec505804ed34148f8f297be0aef.png

*!12 Figure 6. A sweep over warmup length and peak LR using WSD, cosine, and linear schedules. The figure shows both LR schedules and the corresponding AUS trajectories for each weight matrix in the last layer. !*

- **Pattern I. Angular collapse phenomenon.** One intriguing observation is that, despite the substantial variation in the LR schedules, the corresponding AUS trajectories align closely, particularly in early training stages. We refer to this phenomenon as *angular collapse*. This suggests that the space of good ELR schedules may be considerably narrower than that of LR schedules. 

- **Pattern II. The two-phase dynamics.** More importantly, the AUS trajectories exhibit a clear two-phase pattern:
	- *Early in training*. The AUS rises rapidly and then drops sharply. Compared with the LR schedule, this phase features a shorter warmup and a substantially higher peak.
	- *Late in training*. The AUS trajectory largely follows the shape of the LR schedule.

These two patterns imply that common LR-scheduling heuristics may not transfer directly to ELR. 

Additionally, we select the best-performing run for each type of LR schedule in Fig. 7. With a well-tuned peak LR and warmup length, the linear schedule achieves the lowest validation loss, substantially outperforming WSD. Therefore, its AUS trajectory provides a good starting point for designing better ELR schedules.

![Clipboard_Screenshot_1785920349.png #570px #445px #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080516591195_1824c9a71c0979aa22333e00132c719c.png

*!12 Figure 7. Best runs under each type of LR schedule. The training run under a linear schedule achieve the lowest training loss.!*

**Weight-norm dynamics explain AUS patterns.** Recall $\text{AUS}\approx \frac{\eta_t\Vert \texttt{Opt}_t^{\perp} \Vert }{\Vert \mathbf{w}_{t+1} \Vert}$. When $\Vert \texttt{Opt}_t^{\perp} \Vert$ is approximately constant, the AUS is determined primarily by $\eta_t$ and $\Vert \mathbf{w}_{t+1} \Vert$. While $\eta_t$ follows LR schedules, recent studies [^ref_spherical] [^ref_intrinsic_lr] suggest that the weight norm usually changes rapidly before settling into a stationary regime. 

Let us consider gradient descent as a simple example: $\mathbf{w}_{t+1} = (1-\eta \lambda )\mathbf{w}_{t} - \eta  \nabla f(\textbf{w}_t).$ For a scale-invariant objective, the weight norm increases whenever
$$
\Vert \nabla_{\mathbf{w}_t^{\perp}} f(\widehat{\mathbf{w}}_t) \Vert\ge\sqrt{\frac{2\lambda}{\eta}}\Vert \mathbf{w}_{t} \Vert^2.
$$
At initialization, $\Vert \mathbf{w}_0 \Vert^2$ is typically small relative to the gradient norm, so this condition is readily satisfied and the weight norm grows rapidly, as shown in Fig. 7. At a sufficiently large step $T$, the weight norm becomes stationary and approximately satisfies:
$$
\Vert \mathbf{w}_{T} \Vert^2 \approx \sqrt\frac{\eta}{2\lambda } \Vert \nabla_{\mathbf{w}_T^{\perp}} f(\widehat{\mathbf{w}}_T) \Vert.
$$
+++
**Proof Sketch**
Recall the scale invariance that $f(c \mathbf{w}) = f(\mathbf{w})$, we have:
$$
\nabla f(\mathbf{w}) = \frac{I - \widehat{\mathbf{w}}\widehat{\mathbf{w}}^\top}{\Vert \mathbf{w}\Vert} \nabla f(\widehat{\mathbf{w}}) = \frac{1}{\Vert \mathbf{w}\Vert} \nabla_{\mathbf{w}^{\perp}} f(\widehat{\mathbf{w}})
$$
The norm of weights updates as follows:
$$
\begin{aligned}
\Vert \mathbf{w}_{t+1} \Vert^2 &= \Vert (1-\eta \lambda )\mathbf{w}_{t} - \eta  \nabla f(\textbf{w}_t) \Vert^2 \\
&= (1-\eta \lambda )^2\Vert \mathbf{w}_{t} \Vert^2 + \frac{\eta^2}{\Vert \mathbf{w}_t\Vert^2}  \Vert \nabla_{\mathbf{w}_t^{\perp}} f(\widehat{\mathbf{w}}_t) \Vert^2
\end{aligned}
$$
We can then rewrite as: 
$$
\begin{aligned}
\Vert \mathbf{w}_{t+1} \Vert^2 - \Vert \mathbf{w}_{t} \Vert^2 &=(-2\eta\lambda + \eta^2\lambda^2)\Vert \mathbf{w}_{t} \Vert^2 + \frac{\eta^2}{\Vert \mathbf{w}_t\Vert^2}  \Vert \nabla_{\mathbf{w}_t^{\perp}} f(\widehat{\mathbf{w}}_t) \Vert^2
\\
&\ge -2\eta\lambda \Vert \mathbf{w}_{t} \Vert^2 + \frac{\eta^2}{\Vert \mathbf{w}_t\Vert^2}  \Vert \nabla_{\mathbf{w}_t^{\perp}} f(\widehat{\mathbf{w}}_t) \Vert^2
\end{aligned}
$$
Hence, a sufficient condition under which the weight norm increases is:
$$
\begin{aligned}
\frac{\eta^2}{\Vert \mathbf{w}_t\Vert^2}  \Vert \nabla_{\mathbf{w}_t^{\perp}} f(\widehat{\mathbf{w}}_t) \Vert^2 \ge 2\eta\lambda \Vert \mathbf{w}_{t} \Vert^2  \iff \Vert \nabla_{\mathbf{w}_t^{\perp}} f(\widehat{\mathbf{w}}_t) \Vert \geq \sqrt{\frac{2\lambda}{\eta}}\Vert \mathbf{w}_{t} \Vert^2 
\end{aligned}
$$
We can also solve for the stationary weight norm at a sufficiently large training step $T$:
$$
\begin{aligned}
\Vert \mathbf{w}_{T} \Vert^2 &=  (1-\eta \lambda )^2\Vert \mathbf{w}_{T} \Vert^2 + \frac{\eta^2}{\Vert \mathbf{w}_T\Vert^2} \Vert \nabla_{\mathbf{w}_T^{\perp}} f(\widehat{\mathbf{w}}_T) \Vert^2 \\
&= \frac{\eta}{\sqrt{2\eta \lambda - \eta^2\lambda^2}} \Vert \nabla_{\mathbf{w}_T^{\perp}} f(\widehat{\mathbf{w}}_T) \Vert \\
& \approx \sqrt\frac{\eta}{2\lambda } \Vert \nabla_{\mathbf{w}_T^{\perp}} f(\widehat{\mathbf{w}}_T) \Vert 
\end{aligned}
$$
+++

- The stationary weight norm explains the *angular collapse* phenomenon. Substituting $\Vert \mathbf{w}_T \Vert^2$ into the definition of ELR gives $$\text{AUS} \approx \frac{\eta\Vert\nabla_{\mathbf{w}_T^{\perp}} f(\widehat{\mathbf{w}}_T)\Vert }{\Vert \mathbf{w}_{T} \Vert^2} =  \sqrt{2\eta\lambda}. $$ For a fixed $\lambda$, the stationary AUS scales only as $\text{AUS} \propto \sqrt{\eta}$. This square-root scaling makes AUS vary much less than the normal LR, causing the trajectories to collapse.
- The evolution of the weight norm also explains the two-phase dynamics. Early in training, the rapid growth of $\Vert \mathbf{w}_t \Vert$ causes AUS to decline earlier than the normal LR, effectively shortening the warmup. Later, as the weight norm stabilizes, AUS becomes increasingly determined by the LR and follows its scheduler shape more closely.

**The warmup length and peak value of AUS trajectories scale weakly with the training horizons.** We sweep warmup and peak LR under linear schedules across different training horizons, and present the outperforming runs in Fig. 8. Longer training horizons favor longer warmup phases and substantially lower peak LRs. By contrast, the corresponding AUS trajectories show only a modest increase in warmup length, while the peak value of AUS changes slightly. Hence, we conjecture that the optimal warmup and peak value of ELR schedule can be searched in a much narrower range than those of the normal LR schedule.


![Clipboard_Screenshot_1785920394.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080516595629_47b60035ab31ad89e3aa18caa4439c72.png


![Clipboard_Screenshot_1785920394.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080517001138_47b60035ab31ad89e3aa18caa4439c72.png


![Clipboard_Screenshot_1785920420.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080517002465_04500f1e44c0a4c4dc041736dbffb4e8.png


![Clipboard_Screenshot_1785920420.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080517003888_04500f1e44c0a4c4dc041736dbffb4e8.png


![Clipboard_Screenshot_1785920446.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080517004989_3f9304a90436407daeee21323bb3b7eb.png


![Clipboard_Screenshot_1785920459.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080517010292_b3ecf9fad1f556c66974cd3b381c90f1.png

*!12 Figure 8. A sweep over warmup length and peak LR across different training horizons under linear schedules. The figure shows both LR schedules and the corresponding AUS trajectories for each weight matrix in the last layer. !*

<div style="margin: 24px 0; overflow: hidden; border-radius: 10px; background: #e8f0fa;">
  <div style="padding: 12px 20px; background: #e8f0fa; color: black; font-weight: 0;">
    **Takeaway:** AUS exhibits rapid changes early in training and becomes smoother later, following a consistent pattern across model blocks.
  </div>
</div>

# Schedule Your ELR Better!

In this section, we design better ELR schedules using Hyperball optimizers. Recall that in Hyperball optimizers, LR implicitly serves as the ELR.

**Minus-square-root schedule.** The AUS dynamics motivate an ELR schedule with a shorter warmup, a higher early peak, and a decay that is rapid at first and more gradual later. We therefore consider a power-decay schedule with exponent $p=0.5$, which we call the *minus-square-root schedule*. After a linear warmup of $T_w$ steps, the schedule follows 
$$ \eta^\star_t =
\eta^\star_{\rm peak} \left( 1-\left(\frac{t-T_w}{T-T_w}\right)^p \right) = \eta^\star_{\rm peak} \left(
1-\sqrt{\frac{t-T_w}{T-T_w}} \, \right),
\quad T_w\le t\le T. $$

We evaluate this schedule on the modded-nanoGPT Track 3 benchmark. As shown in Fig. 9, MuonH with a well-tuned minus-square-root schedule (MuonH-msqrt)[^ref_muonminus] reaches the target validation loss of 3.28 in 3,175 steps—75 steps earlier than the previous MuonH-linear SOTA. 

![Clipboard_Screenshot_1785920475.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080517011799_122a2fb51e4fd15748986645552f2b55.png

*!12 Figure 9. Results on the modded-nanoGPT Track 3 optimization benchmark. MuonH-msqrt[^ref_muonminus] reaches the target validation loss of 3.28 in 3,175 steps, improving the previous MuonH-linear result by 75 steps. MuonH-power from PR #345[^ref_muonpower][^ref_freelunch] reaches the target in 3,150 steps.!*

More importantly, this schedule captures the two patterns identified in the previous section:
- **Short warmup and high peak.** The schedule uses a 100-step warmup and a peak value of 0.0300. Compared with the linear baseline, it is a $1.67$x increase.
- **Rapid decay and a smoother tail.** After warmup, the ELR initially drops sharply and then becomes gradually closer to a linear schedule towards the end of the training. This shape resembles the AUS trajectories of the best-performing run under the linear schedule in Fig. 7.

> PR #345[^ref_muonpower][^ref_freelunch] independently introduces a similar schedule that reaches the target validation loss of 3.28 in 3,150 steps. It uses the same peak value of 0.0300, followed by power decay with exponent $0.4$. This result confirms our earlier insights into ELR scheduling.

We next evaluate MuonH-msqrt on a 6B-MoE model trained on ~32.7B tokens and on a scaling ladder covering multiple compute budgets. On the 6B-MoE run in Fig. 10, MuonH-msqrt achieves the lowest validation loss among MuonH-linear, Muon-WSD, and Muon-linear. Across the scaling ladder, it also achieves the lowest final loss at each matched compute budget. However, its fitted scaling slope is slightly shallower, so extrapolating the fitted trends suggests that the advantage of MuonH-msqrt may vanish at larger compute.

![Clipboard_Screenshot_1786085280.png#center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/e3076a8f/2026080714510838_e0b82c0920759548101b7720085c0c13.png

*!12 Figure 10. Training and validation loss curves for a 6B-MoE model trained on approximately 32.7B tokens (left and middle), together with a scaling ladder over multiple compute budgets (right). MuonH-msqrt achieves the lowest validation loss on the 6B run and the lowest final loss at each measured compute budget.!*

**Piecewise-linear schedule.** Although the minus-square-root schedule captures the observed two-phase dynamics, both its early drop and late-stage decay are characterized by a single exponent $\rho$, which is not flexible during tuning. We therefore consider a more flexible *piecewise-linear schedule*. As shown in Fig. 11, this schedule has two phases:
- **Early phase: high peak and rapid decay.** Compared with the minus-square-root schedule, the piecewise-linear schedule reaches a higher peak and then drops more sharply to an intermediate point.
- **Late phase: exact linear decay.** Starting from the intermediate point, the ELR decays linearly to zero, directly matching the late-stage pattern observed above.

Evidently, the piecewise-linear schedule achieves lower training and validation losses than the minus-square-root and linear schedules.

![Clipboard_Screenshot_1785918377.png #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080516262025_1f6fa6eb5784f4dd44afd7b0ddd29690.png

*!12 Figure 11. Comparison of linear, minus-square-root, and piecewise-linear schedules with MuonH. The piecewise-linear schedule achieves the best performance.!*

:::info **Tuning Intermediate Point in Piecewise-linear Schedule**
The piecewise-linear schedule introduces two more hyperparameters: the position and value of the intermediate point. Fig. 12 shows a grid search over the position and value of the intermediate point, where the optimal position appears relatively early in training and at a low value. However, the transferability of this schedule remains an open question.
:::

![Clipboard_Screenshot_1785918334.png #center](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/b729e183/2026080516253621_a578df55dd91f5d5db3daa8a09bf3dac.png

*!12 Figure 12. Grid search over the position and value of the intermediate point. Within the evaluated grid, the lowest validation loss is obtained with an intermediate point relatively early in training and at a low value.!*

*In summary*, we propose two ELR schedules that amplify the AUS's two-phase pattern. As Hyperball optimizers offer direct control over AUS, they naturally benefit from these schedules and achieve improved performance. 

<div style="margin: 24px 0; overflow: hidden; border-radius: 10px; background: #e8f0fa;">
  <div style="padding: 12px 20px; background: #e8f0fa; color: black; font-weight: 0;">
    **Takeaway:** Try minus-square-root and piecewise-linear schedules!
  </div>
</div>

# Future Work

We believe ELR provides a better heuristic for controlling optimization in LLM pretraining. Compared with LR, ELR captures the AUS, which matters more in LLMs with many scale-invariant weights. Several insights gained from ELR have been applied to the production of our frontier models.

Our investigation is only a first step toward this goal. A key open question is why early training tolerates and often benefits from a large peak ELR, whereas later training consistently favors a slower, approximately linear decay. Beyond understanding, we also aim to establish scaling laws for ELR hyperparameters, including the peak value, warmup duration, etc, enabling their reliable transfer across training horizons and model scales. Looking ahead, we envision a transition from normal LR scheduling to ELR scheduling, enabling more direct control over training dynamics, better hyperparameter transfer, and more predictable LLM pretraining.

> **Contributors**: Zhanpeng Zhou$^*$, Wenjie Zhou$^*$, Yufei Gu$^*$, Juqiu Wang, Guanwei Zhang$^\dagger$, Ruobing Xie, Xianbiao Qi, Yushi Bai$^\dagger$, Kaifeng Lyu, Shunyu Yao 
> ($*$: equal contribution;$\dagger$: corresponding author.)

# Citation

```
@misc{zhou-zhou-gu-2026-elr,
  title = {# From LR to ELR: A Better Heuristic for Pretraining Dynamics},
  author = {Zhou, Zhanpeng and Zhou, Wenjie and Gu, Yufei and Wang, Juqiu and Zhang, Guanwei and Xie, Ruobing and Qi, Xianbiao and Bai, Yushi and Lyu, Kaifeng and Yao, Shunyu},
  year = {2026},
  url = {https://hy.tencent.ai/research/elr}
}
```

# Acknowledgement

We thank the ProdEng team for their technical support. We also thank Jiacheng You, Kairong Luo, Yifeng Liu, Zeke Xie, and Lambert Wong for valuable discussions on optimization theory and the theoretical details of ELR.


[^ref1]: <a href="https://arxiv.org/abs/1711.05101">Decoupled Weight Decay Regularization</a>

[^ref2]: <a href="https://arxiv.org/abs/1706.05350">L2 regularization versus batch and weight normalization</a>

[^ref3]: <a href="https://arxiv.org/abs/1810.12281">Three Mechanisms of Weight Decay Regularization</a>

[^ref4]: <a href="https://arxiv.org/abs/2006.08419">Spherical Motion Dynamics: Learning Dynamics of Neural Network with Normalization, Weight Decay, and SGD</a>

[^ref5]: <a href="https://arxiv.org/abs/2010.02916">Reconciling Modern Deep Learning with Traditional Optimization Analyses: The Intrinsic Learning Rate</a>

[^ref6]: <a href="https://arxiv.org/abs/2305.17212">Rotational Equilibrium: How Weight Decay Balances Learning Across Neural Networks</a>

[^ref7]: <a href="https://github.com/KellerJordan/modded-nanogpt">modded-nanogpt: Speedrunning the NanoGPT baseline</a>

[^ref_hyperball]: <a href="https://arxiv.org/abs/2606.16899">Fantastic Pretraining Optimizers and Where to Find Them II: Hyperball Optimization</a>

[^ref_modular]: <a href="https://thinkingmachines.ai/blog/modular-manifolds/">Modular Manifolds</a>

[^ref_jianlin]: <a href="https://spaces.ac.cn/archives/11221">流形上的最速下降：3. Muon + Stiefel</a>

[^ref_sso]: <a href="https://arxiv.org/abs/2601.08393">Controlled LLM Training on Spectral Sphere</a>

[^ref_mano]: <a href="https://arxiv.org/abs/2601.23000">Mano: Restriking Manifold Optimization for LLM Training</a>

[^ref_spherical]: <a href="https://arxiv.org/abs/2006.08419">Spherical Motion Dynamics: Learning Dynamics of Neural Network with Normalization, Weight Decay, and SGD</a>

[^ref_intrinsic_lr]: <a href="https://proceedings.neurips.cc/paper/2020/hash/a7453a5f026fb6831d68bdc9cb0edcae-Abstract.html">Reconciling Modern Deep Learning with Traditional Optimization Analyses: The Intrinsic Learning Rate</a>

[^ref_multi]: <a href="https://arxiv.org/abs/2503.12811">A Multi-Power Law for Loss Curve Prediction Across Learning Rate Schedules</a>

[^ref_anneal]: <a href="https://arxiv.org/abs/2408.11029">Scaling law with Learning Rate Annealing</a>

[^ref_muonpower]: <a href="https://github.com/KellerJordan/modded-nanogpt/pull/345">Track 3: MuonH power-0.4 schedule reaches 3.28 at 3150 steps</a>

[^ref_muonminus]: <a href="https://github.com/KellerJordan/modded-nanogpt/pull/343">Track 3: MuonH minus-square-root schedule reaches 3.28 at 3175 steps</a>

[^ref_freelunch]: <a href="https://arxiv.org/abs/2607.22444">Hyperball May Not Be a Free Lunch</a>

[^ref_traj_inv]: <a href="https://arxiv.org/abs/2509.25049">Efficient Hyperparameter Tuning via Trajectory Invariance Principle</a>

[^ref_scale_invariance]: <a href="https://arxiv.org/abs/1812.03981">Theoretical Analysis of Auto Rate-Tuning by Batch Normalization</a>

[^ref_scale_invariance_2]: <a href="https://arxiv.org/abs/1910.07454">An Exponential Learning Rate Schedule for Deep Learning</a>

[^ref_jingzhao]: <a href="https://arxiv.org/abs/2606.29158">On the Nonlinearity of Learning Rate Scaling for LLM Training</a>

[^ref_fsl]: <a href="https://proceedings.neurips.cc/paper_files/paper/2025/hash/92abec9d3f278c648dfe99c8b8f35954-Abstract-Conference.html"> Functional Scaling Laws in Kernel Regression: Loss
Dynamics and Learning Rate Schedules</a>
