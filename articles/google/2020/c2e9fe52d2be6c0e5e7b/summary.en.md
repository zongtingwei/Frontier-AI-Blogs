---
article_id: c2e9fe52d2be6c0e5e7b
source_content_hash: f869ebc1beaebf4672ad3a00004d0e4f14288dad119ab7fc13e53649049c6952
source_summary_hash: 1bf0086cd5e7d598b8b0226e5d228f9943cb6268954329c2bb8596b854b9f99e
generated_at: '2026-11-16T12:41:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: you can use a USB or NFC security key directly on an iOS device, without
  installing the Google Smart Lock app
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:37+00:00'
  input_hash: 3d1d937677447905f73e10cf45cb971b9c43332c6ea8dd1beb4c2e771b96665d
---

# Use NFC and USB Security Keys Natively on iOS Devices

The blog announces that Google enabled native support for the W3C WebAuthn implementation on Apple devices running iOS 13.3 and above, so users can verify their Google Account with a USB or NFC security key directly on an iOS device without installing the Google Smart Lock app. The blog notes that security keys provide the strongest form of 2-Step Verification against phishing, especially within the Advanced Protection Program for the enterprise.

## Practical use

iOS users can learn three usage options: tapping an NFC-equipped Titan Security Key on the back of an iPhone, using any USB security key via a USB port or an Apple Lightning to USB camera adapter, and using Bluetooth keys or a phone's built-in security key via the Smart Lock app; it also covers setup steps (the feature is off by default for end users).

## Evidence and limitations

Native support requires iOS 13.3 or above; the end-user feature is off by default and must be enabled manually. The 'strongest form of 2SV' claim comes from research Google cited at the time and is vendor-reported.

[Source](https://workspaceupdates.googleblog.com/2020/06/use-nfc-usb-security-keys-ios-google-apple.html)
