# The new maker toolkit: IoT, AI and Google Cloud Platform

Source: https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/new-maker-toolkit-iot-ai-and-google-cloud-platform

# The new maker toolkit: IoT, AI and Google Cloud Platform

Voice interaction is everywhere these days—via phones, TVs, laptops and smart home devices that use technology like the [Google Assistant](https://assistant.google.com/). And with the availability of maker-friendly offerings like [Google AIY’s Voice Kit](https://aiyprojects.withgoogle.com/voice), the maker community has been getting in on the action and [adding voice to their Internet of Things (IoT) projects](https://developers.googleblog.com/2017/08/aiy-projects-update-new-maker-projects.html).

As avid makers ourselves, we wrote an [open-source, maker-friendly tutorial](https://aiyprojects.withgoogle.com/voice/#makers-guide-4-2--google-actions-particle-photon-via-dialogflow) to show developers how to piggyback on a Google Assistant-enabled device (Google Home, Pixel, Voice Kit, etc.) and add voice to their own projects. We also created [an example application](https://github.com/google/voice-iot-maker-demo/) to help you connect your project with GCP-hosted web and mobile applications, or tap into sophisticated AI frameworks that can provide more natural conversational flow.

Let’s take a look at what this tutorial, and our example application, can help you do.

## Particle Photon: the brains of the operation

The [Photon microcontroller from Particle](https://www.particle.io/products/hardware/photon-wifi-dev-kit) is an easy-to-use IoT prototyping board that comes with onboard Wi-Fi and USB support, and is compatible with the popular [Arduino](https://www.arduino.cc/) ecosystem. It’s also a great choice for internet-enabled projects: every Photon gets its own webhook in [Particle Cloud](https://www.particle.io/products/platform/particle-cloud), and Particle provides a host of additional integration options with its web-based IDE, JavaScript SDK and command-line interface. Most importantly for the maker community, Particle Photons are super affordable, starting at just $19.

![voice-kit-gcp-particle](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/new-maker-toolkit.width-1200.format-webp.webp) 

## Connecting the Google Assistant and Photon: Actions on Google and Dialogflow

The Google Assistant (via Google Home, Pixel, Voice Kit, etc.) responds to your voice input, and the Photon (through Particle Cloud) reacts to your application’s requests (in this case, turning an LED on and off). But how do you tie the two together? Let’s take a look at all the moving parts:

- [Actions on Google](https://developers.google.com/actions/) is the developer platform for the Google Assistant. With Actions on Google, developers build apps to help answer specific queries and connect users to products and services. Users interact with apps for the Assistant through a conversational, natural-sounding back-and-forth exchange, and your Action passes those user requests on to your app.
- [Dialogflow](https://dialogflow.com/) (formerly API.AI) lets you build even more engaging voice and text-based conversational interfaces powered by AI, and sends out request data via a webhook.
- A server (or service) running Node.js handles the resulting user queries.

Along with some sample applications, our guide includes a Dialogflow agent, which lets you parse queries and route actions back to users (by voice and/or text) or to other applications. Dialogflow provides a variety of interface options, from an easy-to-use web-based GUI to a robust Node.js-powered SDK for interacting with both your queries and the outside world. In addition, its powerful machine learning tools add intelligence and natural language processing. Your applications can learn queries and intents over time, exposing even more powerful options for making and providing better results along the way. (The recently announced [Dialogflow Enterprise Edition offers greater flexibility and support to meet the needs of large-scale businesses.](https://cloudplatform.googleblog.com/2017/11/introducing-Dialogflow-Enterprise-Edition-a-new-way-to-build-voice-and-text-conversational-apps.html))

## 

Backend infrastructure: GCP

It’s a no-brainer to build your IoT apps on a [Google Cloud Platform](https://cloud.google.com/) (GCP) backend, as you can use a single Google account to sign into your voice device, create Actions on Google apps and Dialogflow agents, and host the web services. To help get you up and running, we developed two sample web applications based on different GCP technologies that you can use as inspiration when creating a voice-powered IoT app:

- **Cloud Functions for Firebase**. If your goal is quick deployment and iteration, [Cloud Functions for Firebase](https://firebase.google.com/docs/functions/) is a simple, low-cost and powerful option—even if you don’t have much server-side development experience. It integrates quickly and easily with the other tools used here. Dialogflow, for example, now allows you to drop Cloud Functions for Firebase code directly into its graphical user interface.

- **App Engine**. For those of you with more development experience and/or curiosity, [App Engine](https://cloud.google.com/appengine/) is just as easy to deploy and scale, but includes more options for integrations with your other applications, additional programming language/framework choices, and a host of third-party add-ons. App Engine is a great choice if you already have a [Node.js application](https://cloud.google.com/nodejs/) to which you want to add voice actions, you want to tie into more of Google’s [machine learning](https://cloud.google.com/products/machine-learning/) services, or you want to get deeper into [device connection and management](https://cloud.google.com/iot-core/).

## Next steps

As makers, we’ve only just scratched the surface of what we can do with these new tools like IoT, AI and cloud. Check out our [full tutorials](https://aiyprojects.withgoogle.com/voice/#makers-guide-4-2--google-actions-particle-photon-via-dialogflow), and grab the code [on Github](https://github.com/google/voice-iot-maker-demo/). With these examples to build from, we hope we’ve made it easier for you to add voice powers to your maker project. For some extra inspiration, check out what other [makers have built with AIY Voice Kit](https://developers.googleblog.com/2017/08/aiy-projects-update-new-maker-projects.html). And for even more ways to add machine learning to your maker project, check out the [AIY Vision Kit](https://www.blog.google/topics/machine-learning/introducing-aiy-vision-kit-make-devices-see/), which just went on [pre-sale](http://www.microcenter.com/site/content/Google_AIY.aspx?ekw=aiy&rd=1) today.

We can’t wait to see what you build!
