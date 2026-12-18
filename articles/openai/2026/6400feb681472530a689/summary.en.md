---
article_id: 6400feb681472530a689
source_content_hash: b6789231ab099a0b13c900fa362cc9919fe7473690569e3863f8ebbe6dc994e0
source_summary_hash: 08c4c19e6cfa74884bff6ac4ac76212b33582545c1430770b3109f5272c3c91e
generated_at: '2026-12-18T01:58:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we work alongside customers to understand their hardest problems and
  build solutions they can depend on
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:29+00:00'
  input_hash: 51364c83d0ac2af06962b6ce83808edfc591d65f08d3f5f4e0dd4c4d4e4a2b77
---

# What FDE Means at OpenAI

The blog describes OpenAI's Forward Deployed Engineering (FDE) team, formed in early 2025 to bridge the 'deployment gap' between model capabilities and reliable enterprise adoption. Its working principle is 'look at results first, engineer success, then scale': FDE embeds with customer teams to solve specific problems, then converts bespoke solutions into reusable ones as models improve. Examples include an AI verification pipeline with a semiconductor customer (targeted test generation saving ~48% time, kernel optimization delivering 22% median performance gains, debugging compressed from weeks to hours), later rebuilt on Codex by removing ~90% of custom code so onboarding a second team went from two months to one day; a Tax AI pilot with Thrive Holdings processing 7,000 tax forms with ~50% throughput gains; and a telecom voice customer service project that raised a key eval from ~60% to over 90% over six months.

## Practical use

Offers a methodology for enterprise AI deployment: building evals from concrete customer problems, working with Research to close model capability gaps, and replacing custom code with general product capabilities as models improve — a useful reference for AI delivery and deployment strategy.

## Evidence and limitations

All efficiency and performance figures are self-reported results from OpenAI's collaborations with specific customers (chip verification, tax processing, voice support) and may not generalize to other industries. The voice eval improvements depend on successive model snapshots and are vendor-reported rather than independently evaluated, and the Tax AI throughput gains come from a pilot with no data yet on long-term or larger-scale performance.

[Source](https://openai.com/index/forward-deployed-engineering-means)
