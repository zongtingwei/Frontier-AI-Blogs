# The first AI-powered Google Doodle harmonized melodies in Bach’s style

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-03-21

The blog introduced Google’s first AI-powered Doodle, released at the time for Bach’s birthday: users entered a melody for Bach-style harmonization and could explore transformations of familiar tunes and a rock-style rendition. Magenta’s Anna Huang developed Coconet for harmonization, connecting musical fragments, and composing from scratch, then personalized it with 306 Bach chorale harmonizations. PAIR’s TensorFlow.js enabled in-browser inference, while devices that were not fast enough used Google’s then-new TPUs in data centers; Google described this as the first Doodle to use TPUs in that way.

## Practical use

It illustrates how domain-specific musical data can customize a generative model and how browser inference can be combined with a data-center TPU fallback.

## Evidence and limitations

The article describes an interactive demonstration and its implementation without quantitatively evaluating harmonization quality or similarity to Bach. Personalization used four-voice chorales, so the results cannot be generalized to other musical settings.

[Source](https://blog.google/innovation-and-ai/products/honoring-js-bach-our-first-ai-powered-doodle)
