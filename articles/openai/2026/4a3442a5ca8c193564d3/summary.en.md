---
article_id: 4a3442a5ca8c193564d3
source_content_hash: 0a8342b22266f6152213bd16b91e80f57b2fd67984a1b5a78c3c420245766fa5
source_summary_hash: 6d0bdcdf4c8c31465927edd5e003ed028bdd23912d86268c2ee0928ff9c14896
generated_at: '2026-11-13T10:48:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A process could ignore the environment, bypass PATH, or just open sockets
  directly
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:54+00:00'
  input_hash: dcd988bc657be715e81dba8579b3bc908f697e962941eb8e3aa8123d3d3dac87
---

# Building a safe, effective sandbox to enable Codex on Windows

The article reviews the design of the Codex sandbox on Windows: earlier approaches used synthetic SIDs, write-restricted tokens, and ACLs to constrain file changes, but blocking network via proxy environment variables was easily bypassed. The final approach requires administrator privileges to initialize, creates separate online and offline accounts, restricts the offline account's outbound traffic with Windows Firewall, and launches restricted commands via a dedicated runner. The main program runs non-elevated, at the cost of more complex account, permission, and installation maintenance.

## Practical use

Provides a concrete case of combining OS permission mechanisms into an agent execution boundary, explaining why environment variables, per-program firewall rules, or ordinary app sandboxes are insufficient for open-ended development tasks.

## Evidence and limitations

It is an engineering account of the implementation at the time, with no independent security audit or attack-testing results; host ACLs still need modification, and initialization cost, read-permission coverage, and rule-adjustment complexity remain.

[Source](https://openai.com/index/building-codex-windows-sandbox)
