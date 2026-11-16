---
article_id: 34b14adc537b7bc86d25
source_content_hash: 1c2797f36715be610983915299c98c90cb888f63565b8379a8f1e14dee662499
source_summary_hash: 2457420b4dfa3095e08b8f5ca00917428b7c017eb9751c9e46881253b6a393bc
generated_at: '2026-11-16T11:31:29+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: this capability strictly prevents the transfer of that data to personal
  accounts within the same managed Google application
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:31+00:00'
  input_hash: 1e36f56ab35eaea1c3fae9668aa74ee5adb997a5ad8d957d281865303a4fec49
---

# Managed third-party apps gain corporate data transfers with personal account isolation

The blog described revised transfer restrictions for corporate Workspace accounts: data could move to authorized, managed third-party apps, while transfers to personal accounts within the same managed Google app or to unmanaged personal apps were blocked. In its example, a client's email address from corporate Gmail could be pasted into a managed CRM but not into personal Gmail. The feature was off by default; administrators could enable it by organizational unit and enforce restrictions for each Workspace app using iOS AppConfig through their MDM provider.

## Practical use

The announcement can guide administrators in configuring data transfers between corporate email and managed apps such as a CRM while maintaining boundaries between corporate data and personal accounts.

## Evidence and limitations

The text described an iOS AppConfig management scenario with no end-user setting. Eligible editions at the time were Enterprise Standard/Plus, Education Standard/Plus, Frontline Standard, Enterprise Essentials Plus, and Cloud Identity Premium. The example illustrated intended behavior rather than independent security validation.

[Source](https://workspaceupdates.googleblog.com/2026/06/enhanced-data-protection-for-managed-third-party-apps.html)
