# Expanding Kubernetes in the enterprise: Google Container Engine + Pivotal Container Service

Source: https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/vmware-and-pivotal-launch-new-hybrid-kubernetes-solution-optimized-gcp

# Expanding Kubernetes in the enterprise: Google Container Engine + Pivotal Container Service

![Article's hero media](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/vmware-pivotal-google-cloud.width-200.format-webp.webp) 

Cloud users are overwhelmingly opting for a hybrid cloud strategy. According to RightScale’s [2017 State of the Cloud Report,](https://www.rightscale.com/lp/state-of-the-cloud?utm_expid=41192858-91.jtIqNFs3SYKxQIK5XP0xxQ.0&utm_referrer=https%3A%2F%2Fwww.google.com%2F) 85% of enterprises now have a multi-cloud architecture strategy. Many of these customers are looking to container technology to help modernize their application development and DevOps functions across their cloud investments.

### Portability and simplification

To help organizations manage their container deployments across private and public clouds, Google is fostering an open path to hybrid cloud. This approach builds on the momentum and popularity of [Kubernetes](http://kubernetes.io), the open-source container orchestration system for cross-cloud portability and ease of management.

One of the companies we've been working closely with to deliver on this vision of an open, hybrid cloud is Pivotal — which we recently named our [Global Technology Partner of the Year](https://www.blog.google/topics/google-cloud/google-cloud-partner-awards-recognizing-customer-success-and-solution-innovation/). Last year, we announced that [PCF was available on Google Cloud Platform](https://cloudplatform.googleblog.com/2016/10/introducing-Pivotal-Cloud-Foundry-on-Google-Cloud-Platform.html), enabling enterprise customers to build and deploy apps that can scale, store and analyze data quickly both on-prem and in the cloud. And today we're excited to extend the work we're doing with Pivotal to more businesses looking to move to the cloud.

### Continuous innovation and collaboration with cloud industry leaders

Today, we're happy to [announce](http://vmware.com/go/vmware-pivotal) another collaboration with Pivotal, based on the open-source project [Kubo](https://pivotal.io/partners/kubo), a tool that instantiates, deploys and manages Kubernetes clusters with high availability on public and private clouds. We’re working closely with VMware and Pivotal to support Pivotal Container Service™ (PKS), a new service that enables enterprises and service providers to deliver production-ready Kubernetes on VMware vSphere and [Google Cloud Platform](https://cloud.google.com/) (GCP). PKS lets enterprises easily use the same container orchestration technology that Google uses for its web-scale services in their on-premise deployments. Specifically, PKS includes:

- Ops Manager tile & BOSH release within Pivotal Cloud Foundry
- On-Demand Service Broker, for deploying on-demand Kubo clusters from CF
- Google GCP Service Broker, for access to Google services to apps running on Kubo
- VMware NSX
- Integration to Wavefront and vROps monitoring tooling

![VMware-Pivotal](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/VMware-Pivotal.width-1200.format-webp.webp) 

### Complete workload portability with Google Container Engine

One of the key features of PKS is release-level synchronization with Google Container Engine (GKE), ensuring that PKS is always on the same Kubernetes release as Container Engine. Release-level synchronization lets developers and operators build their applications for on-premises or public cloud targets without having to worry about platform drift or compatibility.

### Access to Google Cloud Platform services

PKS will also come bundled with a new service broker that provides out-of-the-box access to GCP services including:

- [Google BigQuery](https://cloud.google.com/bigquery/)
- [Google Bigtable](https://cloud.google.com/bigtable/)
- [Google Cloud Spanner](https://cloud.google.com/spanner/)
- [Google Cloud Storage](https://cloud.google.com/storage/?utm_source=google&utm_medium=cpc&utm_campaign=2015-q2-cloud-na-storage-bkws-freetrial-en&gclid=CjwKEAjwhILABRDwo8mlqt6ug38SJACNSq_k7AeabQlqE0YkEPBXacgt8TKfT_JIfdclbw1pQujDCBoCXwfw_wcB)
- [Google Cloud SQL](https://cloud.google.com/sql/)
- [Google Cloud Pub/Sub](https://cloud.google.com/pubsub/)
- [Google Cloud Vision API](https://cloud.google.com/vision/)
- [Google Cloud Speech API](https://cloud.google.com/speech/)
- [Google Cloud Natural Language API](https://cloud.google.com/natural-language/)
- [Google Translate API](https://cloud.google.com/translate/)

These services will be available on day one, for all PKS deployments, giving you access to Google’s advanced cloud services for all of your container-based applications.

### Getting started

Visit the official [PKS](https://pivotal.io/pks) site for more details. Pivotal Container Engine is slated for general availability by end of 2017. Stay tuned for more updates and announcements soon or [reach out to us](https://docs.google.com/forms/d/e/1FAIpQLSf4YpXFCT3-4xf2VfZ4uOAI8BcJSwvcJPKnpmIaVZfGqwvOtg/viewform?usp=send_form) for more information.
