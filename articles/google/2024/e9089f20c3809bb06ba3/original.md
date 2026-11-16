# Label administration is becoming more discoverable and flexible in the Admin console 

Source: https://workspaceupdates.googleblog.com/2024/07/label-administration-in-admin-console.html

### What’s changing

We’re introducing several changes to make labels more discoverable and flexible for organizations:

**1. Label Manager’s New Location:**The Label Manager interface is moving from a standalone UI into the Workspace Admin console. Prior to this change, Label admins had to navigate to https://drive.google.com/labels to manage labels in their organization. Going forward, admins can access the Label Manager tool by going to

*Security > Access*and data control in the Admin console.

![Label Manager’s New Location](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEisqcbaiQodEFDSMvAtCnVbxdIlK2XIhi-4UmM1dcOlu8Nll__qR7Um6unzwZKKfqxsah-FhlgeE3iLgunm0RZ9QAoQAtBiIMIPxjNv47W_QtdJTIWsIRQNxbM25DGf1TMhWeihttiKfRqa1r14sXGsJHBNu_B1gQZVbxuk2bmlwA6P2o7MLHFr9Ibc2T8/s16000/Label%20Manager%E2%80%99s%20New%20Location.png)

**2. Combined Label Types:**Currently, there are two label types: Badged and Standard. Badged labels are single-field option lists with prominent visual display and coloring. Standard labels support complex metadata structures with up to ten fields of various formats. To make labels more adaptable, we’re combining these label types together, and going forward, every label will support up to 10 fields, one of which can be set as a “Badged list”.

![Combined Label Types](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj3JE86kxHwL9C6yFKDzOHkbblPgkh8GiHeHKULyyoVGMx-bHE_a5RhMMMM7szmQQihn2q18NamsnN5PHKts84MhRuafOg_2m22UnTAQ0rAAawDVAm37JqyBncSsfxaut_CtZ8LCvIyEiC9fqifJ6tRZ4eMYGpejEal0wYHaROPwWO6b2ch3qe6Vsq-Vp8/s16000/Combined%20Label%20Types.png)

**3. Label Ordinality:**With the combination of label types, organizations will now be able to create many labels with badge fields. As a result, there will be scenarios in which multiple badges are applied to a single file. Some UI surfaces only support the display of a single badge, so to address this, admins will now be able to configure label ordinality in the Label Manager list view. The ranking of label ordinality will govern which label is prominently displayed when there are multiple badged labels on the same file.

![Label Ordinality](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgq_q0ES9rfC8KtaRHiuuXhQNoXWKHQZA_xN4vOtbgNCzeXbMM4ZtM4cK_gtc-Yh4ipsdoLB0Ezg-P1tveGITdngE2DMmLkKbciITByrkcw3fjV1_W_UbJwvylLNfW8NZ11KEhUu8RzaUod8GNVPix6LQIbO6meesB-H46iu-x5tNPZj2fFydg8wSyZ-8s/s16000/Label%20Ordinality.png)

### Getting started

- **Admins:** To access the Label Manager in the Admin console, go to [https://admin.google.com/ac/dc/labels](https://admin.google.com/ac/dc/labels) or *Security > Access and data control > Label manager*).
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility) starting on July 25, 2024

### Availability

Available for Google Workspace:

- **Business** Standard, Plus
- **Enterprise** Standard, Plus
- **Essentials** Starter, Enterprise Essentials, Enterprise Essentials Plus
- **Education** Standard, Plus
- **Frontline** Starter, Standard
- **Nonprofits**
