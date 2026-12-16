---
article_id: e51626a89019671c6737
source_content_hash: d1885833a8c1f81ec65e671c7f7c41ffc2c10388c7d82c6dbf589f9e48a6fd76
source_summary_hash: b22482c2b7351f6090fd934ad3f39e75eb44964137f0f4f921a640852e9a4df5
generated_at: '2026-12-16T03:44:39+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: An SSH session runs Claude Code on a remote machine you manage.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T03:44:39+00:00'
  input_hash: d1bc56a3a795d68f7852830311de9ca66cfc4d2a4ad0377a082b06db9b25f729
---

# SSH Sessions Become Generally Available in Claude Desktop

The blog announces that SSH sessions in the Code tab of Claude Desktop were generally available at the time, running Claude Code on a user-managed remote Linux, macOS, or Windows machine. Users add an SSH connection through the environment selector below the prompt box and choose a remote folder; Pro, Max, Ultra, Team, and Enterprise plans were supported at the time.

## Practical use

This provides the connection steps, supported operating systems, and then-current plan requirements for starting Claude Code sessions on trusted remote machines.

## Evidence and limitations

Claude Code signs in and runs commands as the user, so sessions are intended only for trusted machines. The post provides no security-isolation or performance testing, and its availability claims may not reflect the current state.

[Source](https://claude.com/changelog/ssh-sessions-in-claude-desktop-are-generally-available)
