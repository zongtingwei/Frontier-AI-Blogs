# Dynamic Hybrid-SMR: an OCP proposal to improve data center disk drives

Source: https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/dynamic-hybrid-smr-ocp-proposal-improve-data-center-disk-drives

# Dynamic Hybrid-SMR: an OCP proposal to improve data center disk drives

![Article's hero media](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/OCP-hero.width-200.format-webp.webp) 

Early last year, we published a whitepaper on [the need for new disks in data centers](https://cloudplatform.googleblog.com/2016/02/Google-seeks-new-disks-for-data-centers.html), and announced we were joining the [Open Compute Project](https://cloudplatform.googleblog.com/2016/03/Google-joins-Open-Compute-Project-to-drive-standards-in-IT-infrastructure.html) (OCP) to help drive innovation in IT infrastructure. Since then, we’ve been collaborating with members of the OCP storage project to align on a collection of common [Cloud Hard Disk Drive (HDD)](http://www.opencompute.org/wiki/Storage#Cloud_HDD) features and interfaces to adapt to exponentially growing storage needs in data centers.

Today, we’re announcing that we’re sharing a [proposal](http://files.opencompute.org/oc/public.php?service=files&t=50192ac3fff6f7d96c314dc39cd92f26) with OCP for Dynamic Hybrid Shingled Magnetic Recording (HSMR) HDD Product Requirements. Our goal is to work with major cloud HDD vendors, customers and partners to collaborate on defining such an HDD behavior and interface.

As we explained in detail in the [Disks for Data Center](https://research.google.com/pubs/archive/44830.pdf) whitepaper, a regular [Shingled Magnetic Recording](https://en.wikipedia.org/wiki/Shingled_magnetic_recording) (SMR) HDD enables physical data compression through recording layout optimizations that lower the cost per byte of an HDD by up to 10-20 percent. While such a cost reduction for cloud storage is highly sought after, the complexity of a distributed file system managing data placement onto separate SMR and CMR drives, while eliminating IOP stranding, is significant. An HSMR HDD, on the other hand, allows IOPs to be shared across SMR and CMR data, reducing the likelihood of stranding.

We believe Hybrid-SMR is the next major milestone in our ongoing pursuit to lower the cost of storage in data centers. We look forward to continued collaboration with adopters and contributors as we draft and innovate on this new HDD technology together through OCP.  To learn more, and participate in the discussion, join us at the [OCP storage project meetings](http://opencompute.org/projects/projects-calendar/).
