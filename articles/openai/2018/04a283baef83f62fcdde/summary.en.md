---
article_id: 04a283baef83f62fcdde
source_content_hash: 5784367e15fcfcc820c43fd99f10f9d1e16f51e7b3c7b912a0da43d4dec2b560
source_summary_hash: 913c867d6d2ba2f3993ac06282f26c8bad7daeff3064335658d13fb64511765c
generated_at: '2026-12-19T06:35:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: top performance was 4,692 after training while the theoretical max
  is 10,000
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:36:59+00:00'
  input_hash: 9c41100dc0ebf7a17c4b7cd0d1a501d3025d03a5bcac0ccd1f060a479ae3c393
---

# OpenAI Retro Contest Results: PPO and Rainbow-Based Improvements Lead

The blog presents the results of the first Retro Contest, a reinforcement learning competition testing generalization from past experience: over two months, 923 teams registered, 229 submitted solutions, and the automated evaluation system ran 4,448 evaluations. Final evaluation used 11 hand-designed Sonic levels with 3 runs each; winner Dharmaraja scored 4,692 out of a theoretical maximum of 10,000, and the top three entries were all based on adjusted or extended versions of existing algorithms such as PPO and Rainbow. At the time, the blog claimed the results showed the Sonic benchmark was hard to game with contest-specific tricks, and announced plans for a second round of the contest months later.

## Practical use

Provides details on the evaluation design of this transfer learning benchmark and the winning approaches: the champion used RGB images, an augmented action space, and rewards based on perceptual hashing of newly visited states; runner-up mistake improved on the Rainbow baseline with n-step Q-learning, extra CNN layers, and shorter target update intervals; third place aborg used additional training levels and hyperparameters tuned for fast learning. These serve as reference material for research on rapid adaptation in reinforcement learning.

## Evidence and limitations

The results and conclusions come from the official contest report at the time and only reflect performance on rapid adaptation tasks in Sonic levels. The leaderboard's test set consisted of five low-quality self-built levels with overfitting risk, which is why an independent test set was used for final evaluation; some mentioned approaches (e.g., DeepMimic, YOLO) did not work, and the planned second round was only a statement of intent at the time.

[Source](https://openai.com/index/retro-contest-results)
