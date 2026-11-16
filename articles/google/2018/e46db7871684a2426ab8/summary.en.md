---
article_id: e46db7871684a2426ab8
source_content_hash: 4abcd570e34fddb42019472b0291a96175a52563d1a44c30d70186ab417fedbd
source_summary_hash: 3f3c8c63552c7cc555ad77174bc37892c72572b7c29e9d586c0dcaa113d44807
generated_at: '2026-11-16T11:20:16+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Move Mirror takes the input from your camera feed and maps it
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:20:16+00:00'
  input_hash: cb5566294920b86e1698075ea12cd63b8497e0e7879901f9762c396338d8bd5f
---

# Move Mirror Matches Poses Against More Than 80,000 Images

Move Mirror was a browser-based AI experiment that used a webcam to recognize movements in real time, retrieve people in similar poses from a database of more than 80,000 images, and create shareable GIFs. It used PoseNet to locate key body joints and TensorFlow.js for on-device inference; according to the blog, pose estimation ran directly in the browser, without storing images or sending them to a server.

## Practical use

It shows how PoseNet, browser-based inference, and pose-based image retrieval can form an interactive application, with an implementation article available at the time.

## Evidence and limitations

A computer and webcam were required. The blog gives no matching accuracy, latency, or testing across different populations, and its description does not establish that the links or features remain available today.

[Source](https://blog.google/innovation-and-ai/products/move-mirror-you-move-and-80000-images-move-you)
