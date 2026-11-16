# Bringing intelligence to the edge with Cloud IoT

Source: https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/bringing-intelligence-to-the-edge-with-cloud-iot

# Bringing intelligence to the edge with Cloud IoT

![Article's hero media](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Next18_IoT.width-200.format-webp.webp) 

The internet of things (IoT) presents us with enormous opportunities to positively affect the world around us—everything from increasing air quality to easing traffic to saving water and electricity. We can measure the world in new ways that can impact lives for the better.

But just as opportunities increase with IoT, so does data. [IDC estimates](https://www.emc.com/leadership/digital-universe/2014iview/executive-summary.htm) that the total amount of data generated from connected devices will exceed 40 trillion gigabytes by 2025. This is where advanced data analytics and AI systems can help, to extract insights from all that data quickly and easily.

There are also many benefits to be gained from intelligent, real-time decision-making at the point where these devices connect to the network—what’s known as the “edge.” Manufacturing companies can detect anomalies in high-velocity assembly lines in real time. Retailers can receive alerts as soon as a shelved item is out of stock. Automotive companies can increase safety through intelligent technologies like collision avoidance, traffic routing, and eyes-off-the-road detection systems.

But real-time decision-making in IoT systems is still challenging due to cost, form factor limitations, latency, power consumption, and other considerations. We want to change that.

## Bringing machine learning to the edge

Today, we’re announcing two new products aimed at helping customers develop and deploy intelligent connected devices at scale:
[**Edge TPU**](https://cloud.google.com/edge-tpu), a new hardware chip, and

**[Cloud IoT Edge](https://cloud.google.com/iot-edge)**, a software stack that extends Google Cloud’s powerful AI capability to gateways and connected devices. This lets you build and train ML models in the cloud, then run those models on the Cloud IoT Edge device through the power of the Edge TPU hardware accelerator.

![Edge TPU](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Edge_TPU.width-1200.format-webp.webp) 

**Edge TPU** is Google’s purpose-built ASIC chip designed to run TensorFlow Lite ML models at the edge. When designing Edge TPU, we were hyperfocused on optimizing for “performance per watt” and “performance per dollar” within a small footprint. Edge TPUs are designed to complement our Cloud TPU offering, so you can accelerate ML training in the cloud, then have lightning-fast ML inference at the edge. Your sensors become more than data collectors—they make local, real-time, intelligent decisions.

The Edge TPU chip, shown with a standard U.S. penny for reference

![Edge TPU Chip](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Edge_TPU_chip.width-1200.format-webp.webp) 

**Cloud IoT Edge** is the software that extends Google Cloud’s powerful data processing and machine learning capabilities to gateways, cameras, and end devices, making IoT applications smarter, more secure and more reliable. It lets you execute ML models trained in Google Cloud on the Edge TPU or on GPU- and CPU-based accelerators. Cloud IoT Edge can run on Android Things or Linux OS-based devices, and its key components are:

- A runtime for gateway class devices, with at least one CPU, to locally store, translate, process, and derive intelligence from data at the edge, while seamlessly interoperating with the rest of Cloud IoT platform.

- The Edge IoT Core runtime that more securely connects edge devices to the cloud, enabling software and firmware updates and managing the exchange of data with Cloud IoT Core.
- The [TensorFlow Lite](https://www.tensorflow.org/mobile/tflite/)-based Edge ML runtime that performs local ML inference using pre-trained models, significantly reducing latency and increasing the versatility of edge devices. Because the Edge ML runtime interfaces with TensorFlow Lite, it can execute ML inference on a CPU, GPU or an Edge TPU in a gateway class device, or in an end device such as a camera.

### How machine learning at the edge benefits businesses

Businesses can benefit by bringing machine learning to the edge in several different ways.

### Increased operational reliability

Because you can locally store, process, and derive intelligence from data at the edge, you can build robust IoT solutions on-premise, without worrying about intermittent cloud connectivity. This can be helpful for video and audio applications that require real-time processing, or use cases where devices can’t reliably connect to an external network or the internet.

### Faster real-time predictions

By running on-device machine learning models, Cloud IoT Edge with Edge TPU provides significantly faster predictions for critical IoT applications than general-purpose IoT gateways—all while ensuring data privacy and confidentiality. Plus, Cloud IoT Edge and Edge TPU have been extensively tested to natively run open source reference models like [MobileNet](https://github.com/tensorflow/models/blob/master/research/slim/nets/mobilenet_v1.md) and [Inception V3](https://github.com/tensorflow/models/tree/master/research/inception).

### Increased security for devices and data

Cloud IoT Edge can process and analyze images, videos, gestures, acoustics, and motion locally on edge devices, instead of needing to send raw data to the cloud and then wait for a response. This local processing addresses certain industry-specific compliance needs and reduces data privacy risks. And Cloud IoT Edge uses a JSON Web Token to [authenticate edge devices](https://cloud.google.com/blog/big-data/2018/05/securing-cloud-connected-devices-with-cloud-iot-and-microchip) so that the private key never leaves the device.

### Introducing the Edge TPU development kit

To jump-start development and testing with the Edge TPU, we’ve built a development kit. This kit includes a system on module (SOM) that combines Google’s Edge TPU, a NXP CPU, Wi-Fi, and Microchip’s secure element in a compact form factor. It’ll will be available to developers this October. To request early access to the Edge TPU development kit, sign up
[via this form](https://docs.google.com/forms/d/e/1FAIpQLSea1Ip0Sq_2xZhCuZ26-678NewSVglt29SVCyg38rgYsSvS4w/viewform).

The Edge TPU development kit—SOM (above) and base board (below)

![Edge TPU Deve kit](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Edge_TPU_development_kit.width-1200.format-webp.webp) 

We’re also working with our IoT ecosystem partners to develop intelligent devices that take advantage of Google Cloud IoT innovations at the edge. Semiconductor partners will create the SOM with the Edge TPU chip inside. Device makers will make industrial IoT gateways—like the kind used in factories, locomotives, oil rigs, and more—that include the SOM and Edge TPU.

Partners we're working with include:

- **Semiconductor companies:** [NXP](https://www.nxp.com), [ARM](https://www.arm.com/products/iot-solutions)
- **Gateway device makers:** [Accton](http://www.accton.com/solutions-iot/), [Harting](https://www.harting-mica.com), [Hitachi Vantara](https://www.hitachivantara.com/en-us/products/internet-of-things.html), [Nexcom](http://www.nexcom.com/Products/industrial-computing-solutions), [Nokia](https://networks.nokia.com/)
- **Edge computing:** [ADLINK Technology](https://www.adlinktech.com), [Kelvin](http://www.kelvininc.com), [Olea Edge Analytics](https://www.oleaedge.com), [Smart Catch](http://www.smart-catch.com/), [Trax](https://traxretail.com)

## What our customers are saying

“Our Intelligent Vision Inspection solution enables us to deliver enhanced quality and efficiency in the factory operations of various LG manufacturing divisions. With Google Cloud AI, Google Cloud IoT Edge, and Edge TPU, combined with our conventional MES systems and years of experience, we believe Smart Factory will become increasingly more intelligent and connected,” says Shingyoon Hyun, the CTO of LG CNS. “With Intelligent Vision Inspection, we are eager to make a better working place, raise the quality of product, and save millions of dollars each year. Google Cloud AI and IoT technologies with LG CNS expertise make this possible.”

"Smart Parking enables our customers to deploy and manage frictionless parking services for both on-street and off-street situations. We are very excited about our ability to use Cloud IoT Edge and Edge TPU for building ML-enabled parking experiences for our customers,” says John Heard, CTO of Smart Parking. “At Smart Parking, our mission is to re-invent the parking experience for every solution user. The introduction of Cloud IoT Edge, Google Cloud IoT enables us to deliver on this promise in new ways within our SmartSpot gateway products.”

“At XEE, we’re working to make driving simpler, safer and more economical through our connected car platform,” explains Romain Crunelle, CTO at XEE. “Cloud IoT Edge and Edge TPU will help us to address use cases such as driving analysis, road condition analysis, and tire wear and tear in real time and in a much more cost efficient and reliable way. Enabling accelerated ML inference at the edge will enable the XEE platform to analyze images and radar data faster from the connected cars, detect potential driving hazards and alert drivers with real-time precision."

"Trax is helping retailers build a sound foundation for digital transformation,” says David Gottlieb, General Manager, Global Retail at Trax. “Cloud IoT Edge and Edge TPU will help address critical use cases such as improving on shelf availability (OSA), optimizing click-and-collect processes, and modernizing the shopping experience. This Google technology will enable accelerated machine learning at the edge—in-store images are captured and flowed through the Trax platform, where those digitized shelf images are analyzed at an increasingly faster rate providing retailers with the agility to both respond to issues in real time and to consistently delight shoppers.”

## Getting started

Cloud IoT Edge, Edge TPU and Cloud IoT Core are opening up completely new possibilities with IoT. With powerful data processing and ML capabilities at the edge, devices such as robotic arms, wind turbines and smart cars can now act on the data from their sensors in real time and predict outcomes locally. For IoT, this is the future—and we can’t wait to see what you build with
[Google Cloud IoT](http://cloud.google.com/iot).
