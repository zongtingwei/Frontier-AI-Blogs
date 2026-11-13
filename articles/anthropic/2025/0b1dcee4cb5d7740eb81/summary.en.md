---
article_id: 0b1dcee4cb5d7740eb81
source_content_hash: 0a7d0b39f6da41b29108e1979e369ba1fdff7cc845682a0540db17e33c015f0c
source_summary_hash: 04896c52ae5553da4e92d98df0e5e3c82f258bfc695b7622d056391176187b97
generated_at: '2026-11-13T10:49:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: However, it lagged behind the best human teams at the toughest challenges.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:18+00:00'
  input_hash: 3080dcf1979e411c1ba789db4469bb6ae92efcd5cf7e56e87f9e79db4aa93293
---

# Claude is competitive with humans in (some) cyber competitions

Anthropic reports on having Claude compete in seven cybersecurity competitions: it placed in the top 25% in several events and top 3% globally in PicoCTF, but solved no challenges in PlaidCTF or DEF CON qualifiers. Parallel running and autonomous tool access let it solve easier tasks quickly, while longer runs exposed failure modes such as context filling with terminal animations and drifting off-task after summarization. The authors conclude that automating simple attacks may pressure defenders, but sustained autonomous defense remains limited by memory and context.

## Practical use

Provides a reference for designing security capability evaluations closer to real conditions, highlighting how tool setup, sustained run time, dynamic adversaries, and unusual inputs affect agent performance.

## Evidence and limitations

In some defensive events Claude faced fewer attacks and did not need to protect certain physical devices human teams faced; tooling and human intervention were not uniform, and competition rankings do not directly translate to real-world offensive or defensive capability.

[Source](https://www.anthropic.com/research/cyber-competitions)
