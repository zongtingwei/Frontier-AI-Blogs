# AIY Vision Kit: Building Vision Devices with On-Device Neural Networks

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-11-30

The blog announced AIY Vision Kit, whose VisionBonnet board used the Intel Movidius MA2450 to run neural networks on-device and perform vision processing without a cloud connection. Its software supplied three TensorFlow models for recognizing a thousand common objects, recognizing faces and expressions, and detecting people, cats, and dogs, alongside a model compilation tool and a Python API for controlling the button, sounds, and GPIO. Full assembly required separately purchased Raspberry Pi Zero W hardware, a camera, a memory card, and a power supply.

## Practical use

Provides a hardware and software reference for offline vision prototypes, including how supplied models, deployment of custom-trained models, and peripheral control fit together.

## Evidence and limitations

The article reports no measured accuracy, processing speed, or power consumption. Projects such as plant and animal species recognition are application ideas rather than validated capabilities of the supplied models, and availability announcements reflect plans at publication.

[Source](https://blog.google/innovation-and-ai/products/introducing-aiy-vision-kit-make-devices-see)
