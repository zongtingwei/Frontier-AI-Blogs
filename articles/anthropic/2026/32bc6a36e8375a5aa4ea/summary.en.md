---
article_id: 32bc6a36e8375a5aa4ea
source_content_hash: 54965ba28408e59b831339cae61fd33fa1af297de8da9e466ae0ffc09016e392
source_summary_hash: 44d45b653c1c5db6660370e3c640a574f338f794f55fb8481e288e56ba9bacc4
generated_at: '2026-12-04T12:15:45+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: inside the virtual machine where Claude Cowork runs code
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:46+00:00'
  input_hash: d1cca588d54d5f20b3f0cad6b4be55ffc60c56afaeb44045cfb37f816983a72c
---

# Claude Cowork Beta Support for EDR Sensors

The changelog said security teams could run an endpoint detection and response sensor inside the virtual machine where Claude Cowork executed code, exposing activity that the computer's own sensor could not see. The sensor reported detected activity to tools already used by the security team but did not block it. The beta covered local Cowork sessions in Claude Desktop on macOS and Windows.

## Practical use

Enterprise security teams could use the information to assess how to bring activity inside Cowork virtual machines into existing monitoring workflows and understand its deployment and visibility boundaries.

## Evidence and limitations

The beta applied to Team and Enterprise plans and deployments through Amazon Bedrock, Google Cloud, or Microsoft Foundry. Nothing was installed until IT deployed a supported vendor's sensor through MDM. The sensor detected and reported activity but did not prevent it.

[Source](https://claude.com/changelog/cowork-edr-sensors-beta)
