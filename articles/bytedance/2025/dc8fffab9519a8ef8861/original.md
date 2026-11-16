# GR-RL: A Breakthrough in Dexterous Manipulation, Achieving the First Real-Robot Shoe Lacing with Reinforcement Learning

Source: https://seed.bytedance.com/en/blog/gr-rl-a-breakthrough-in-dexterous-manipulation-achieving-the-first-real-robot-shoe-lacing-with-reinforcement-learning

# GR-RL: A Breakthrough in Dexterous Manipulation, Achieving the First Real-Robot Shoe Lacing with Reinforcement Learning

Date

2025-12-02

Category

**real-world reinforcement learning**.

**Based on this approach, the ByteDance Seed team has released its latest breakthrough, GR-RL. This framework aims to push the boundaries of VLA models in long-horizon high-precise dexterous manipulation.**

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/47w9omio5aorw.jpeg)


*GR-RL's Multi-Stage Reinforcement Learning Approach for Show Lacing* 

Tech Report：

https://arxiv.org/abs/2512.01801

Homepage：

https://seed.bytedance.com/gr\_rl


## From General-Purpose Foundation Models to High-Precision Manipulation

**Bringing VLA Models into Practical Use**

- **Deformable Object Interaction:** The shape of a shoelace changes dynamically in response to applied forces, making its behavior difficult to predict.
- **Extreme Precision:** The task demands millimeter-level control to reliably thread the lace through designated eyelets.
- **Long-Horizon Robustness:** The system must remain reliable over several minutes of continuous operation, despite potential disturbances.

- **"Suboptimal Segments" in Human Demonstrations:** When performing highly dexterous and precise manipulation tasks, human demonstrators instinctively slow down, hesitate, or experience repeated failures and recoveries. If imitation learning is applied directly, the model memorizes these inefficient or even incorrect actions, resulting in a policy that is neither decisive nor precise.

- **Mismatch Between Training and Inference:** To ensure smooth inference and control, the industry commonly applies post-processing techniques—such as temporal ensembling or receding horizon control—to predicted action sequences. While these optimizations improve motion smoothness, they also create a mismatch between the actions learned during training (Predicted Actions) and those actually executed during inference (Final Actions). In manipulation tasks requiring millimeter-level precision, this discrepancy severs the critical causal link between actions and environmental feedback, ultimately leading to task failure.

## Offline and Online Multi-Stage Reinforcement Learning

Enabling Robots to Learn Continuously from trial and Error

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/47w9omio5cvn1.jpeg)


A architecture of GR-R

**filter from experience and evolve through practice**. This framework consists of three core components: offline reinforcement learning (RL), data augmentation, and online RL.

#### **Offline RL: Using Critic Models to Refine Data**

- **Constructing "Counterfactual" Negative Samples:** Trajectories collected from teleoperation are mostly successful, leading to a shortage of negative samples. To address this issue, the team marks the key frames where retries are initiated within each trajectory to construct more failed trajectories. For example, given a successful original trajectory, the team identifies the key frame  that marks the start of a retry. Besides the original successful trajectory, the system also extracts the segment before the retry  and labels it as a failure. This approach substantially expands the negative sample space without incurring additional date collection.
- **Training the Value Discriminator:** On a dataset containing both successful and failed trajectories, the team trains the critic value evaluation model using Temporal Difference (TD) Learning. The figure below shows the critic model's predictions on a collected trajectory: When an operator's mistake causes the shoelace to slip out of the eyelet, the critic model's predicted value (Q-value) plummets. Conversely, when the operator's second attempt is successful, the predicted value immediately bounces back and rises steadily. Based on this signal, low-value segments with sharply declining Q-values are filtered out, and only high-quality data is retained for supervised learning, resulting in a refined base policy.

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/47w9omio5d489.jpeg)


How the Critic Model Assesses the Quality of Segments in a Collected Trajectory

#### **Data Augmentation: Using Physical "Symmetry" to Reinforce Generalized Understanding**

#### The team designed a comprehensive data augmentation strategy by exploiting the mirror symmetry inherent in dual-arm collaborative tasks. This involves performing left-right mirror flips on images, proprioceptive states, action trajectories, and language instructions. This approach not only doubles the volume of data but also significantly enhances the model's generalized understanding of spatial relationships.

#### **Online RL: Using Steering RL for Fine-Grained Training**

- **Latent Space Exploration**: The task's requirements for millimeter-level precision control make it nearly impossible to find successful trajectories using the conventional exploration method that adds random noise to the original action space (e.g., to wrist poses or joint positions). Therefore, the team shifted to structured exploration in a latent space by tuning the input noise of the flow model policy, enabling the policy to predict different trajectories. Specifically, the team introduced a lightweight noise predictor with only 51.5M parameters, added after the VLM backbone. This predictor adjusts the flow model's input noise to steer the generated trajectories toward the high-score regions defined by the critic model.

- **Dual-Buffer Strategy:**  To strike a balance between sample efficiency and distribution shift, the team maintains two replay buffers: an off-policy buffer storing interaction data generated from historical checkpoints to warm up the critic model, and an on-policy buffer storing only trajectories generated from the most recent two checkpoints. During training, the system samples uniformly from both buffers at a 1:1 ratio. This strategy ensures efficient sample utilization while mitigating distribution shifts caused by rapid model updates, guaranteeing robust and efficient online fine-tuning.

## Real-World Experimental Validation of GR-RL

From a Doubled Success Rate to Emergent "Error-Correction" Intelligence

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/47w9omio5deqa.jpeg)


ByteMini-v2 Robot

- Data Filtering: After removing suboptimal data, offline data filtering raised the success rate to 61.6%.
- Data Augmentation: Augmenting the dataset with mirrored data further increased the success rate to 72.7%.
- Online Reinforcement Learning: Starting with the augmented offline learning model, GR-RL underwent approximately 150 episodes of real-world closed-loop exploration and refinement, ultimately boosting the final success rate to 83.3%.

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/47w9omio5dm4s.jpg)


Left： Step-Wise Improvement in Success Rate via Multi-Stage Training

Right: Success Rate Curve for Online Reinforcement Learning


GR-RL can automatically retry in the event of a failure.

GR-RL can actively adjust the scene when faced with awkward placement.

Summary and Outlook
