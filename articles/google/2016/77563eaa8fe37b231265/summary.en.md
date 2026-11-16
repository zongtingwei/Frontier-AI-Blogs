---
article_id: 77563eaa8fe37b231265
source_content_hash: 32c3c6175355e24a8a018f8524afe2aacb9e1a4847b08fdeb1bd289e7458d3cc
source_summary_hash: 4a027b7f54990e03081a05dca77004ad15e37ad6f2501b01985b4dd8d2b833e3
generated_at: '2026-11-16T11:12:18+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Using a system of neural networks trained on different operating scenarios
  and parameters within our
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:19+00:00'
  input_hash: 3efd4600d9bce2a9191e759c743e7a678727e24923691c78c2b7aed6f0648adc
---

# DeepMind Reports Machine Learning Reductions in Google Data Center Cooling Energy

The blog describes training ensembles of deep neural networks on historical temperature, power, pump-speed, setpoint, and other sensor data from thousands of data-center sensors to predict average future PUE. Two additional ensembles predicted temperature and pressure over the next hour to simulate recommended actions and check operating constraints. Google reported that a live data-center test consistently reduced cooling energy by 40%, corresponding to a 15% reduction in overall PUE overhead after electrical losses and other inefficiencies, and produced the site's lowest PUE at that time.

## Practical use

It shows how predictive models, control recommendations, and safety-constraint checks can be combined in an industrial energy-efficiency workflow.

## Evidence and limitations

The figures are Google's contemporaneous self-reported results from its own site, not independent cross-data-center validation. Different architectures and environments may limit transfer, while broader deployment and other industrial applications were only plans.

[Source](https://deepmind.google/blog/deepmind-ai-reduces-google-data-centre-cooling-bill-by-40)
