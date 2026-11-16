---
article_id: 5ed47882711baf4deed4
source_content_hash: a00252ea5f0743b1104ab82333d78fe6d5b53f699af62e8de88863894186a256
source_summary_hash: c7c7a67096a02e09102d2d2dc05a37e73f34060a2893e359259563e3aa4b2a56
generated_at: '2026-11-16T11:14:16+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: To do this, we trained Coconet on 306 of Bach’s chorale harmonizations
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:14:16+00:00'
  input_hash: 39e8e60d2adec35a16e2cd907e8c1193a5376fd603c481f1e9af08d6cdbdf50c
---

# The first AI-powered Google Doodle harmonized melodies in Bach’s style

The blog introduced Google’s first AI-powered Doodle, released at the time for Bach’s birthday: users entered a melody for Bach-style harmonization and could explore transformations of familiar tunes and a rock-style rendition. Magenta’s Anna Huang developed Coconet for harmonization, connecting musical fragments, and composing from scratch, then personalized it with 306 Bach chorale harmonizations. PAIR’s TensorFlow.js enabled in-browser inference, while devices that were not fast enough used Google’s then-new TPUs in data centers; Google described this as the first Doodle to use TPUs in that way.

## Practical use

It illustrates how domain-specific musical data can customize a generative model and how browser inference can be combined with a data-center TPU fallback.

## Evidence and limitations

The article describes an interactive demonstration and its implementation without quantitatively evaluating harmonization quality or similarity to Bach. Personalization used four-voice chorales, so the results cannot be generalized to other musical settings.

[Source](https://blog.google/innovation-and-ai/products/honoring-js-bach-our-first-ai-powered-doodle)
