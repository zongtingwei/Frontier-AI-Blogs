# Move Mirror Matches Poses Against More Than 80,000 Images

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-07-19

Move Mirror was a browser-based AI experiment that used a webcam to recognize movements in real time, retrieve people in similar poses from a database of more than 80,000 images, and create shareable GIFs. It used PoseNet to locate key body joints and TensorFlow.js for on-device inference; according to the blog, pose estimation ran directly in the browser, without storing images or sending them to a server.

## Practical use

It shows how PoseNet, browser-based inference, and pose-based image retrieval can form an interactive application, with an implementation article available at the time.

## Evidence and limitations

A computer and webcam were required. The blog gives no matching accuracy, latency, or testing across different populations, and its description does not establish that the links or features remain available today.

[Source](https://blog.google/innovation-and-ai/products/move-mirror-you-move-and-80000-images-move-you)
