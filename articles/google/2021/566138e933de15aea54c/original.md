# Google Docs will now use canvas based rendering: this may impact some Chrome extensions

Source: https://workspaceupdates.googleblog.com/2021/05/Google-Docs-Canvas-Based-Rendering-Update.html

### Update

\[May 26, 2021\]: We’ve updated the “Additional details” section of this post with more information on Google Docs accessibility features and support. Please see below for more information.

### What’s changing

We’re updating the way Google Docs renders documents. Over the course of the next several months, we’ll be migrating the underlying technical implementation of Docs from the current HTML-based rendering approach to a [canvas-based](https://www.w3.org/TR/2dcontext/) approach to improve performance and improve consistency in how content appears across different platforms.

We don’t expect this change to impact the functionality of the features in Docs. However, this may impact some Chrome extensions, where they may no longer work as intended.

### Who’s impacted

Admins and developers

### Why it’s important

Some Chrome extensions rely on the way the backend of a Google Doc is structured or specific bits of HTML to function properly. By moving away from HTML-based rendering to a canvas-based rendering, some Chrome extensions may not function as intended on docs.google.com and may need to be updated.

Admins should review the current extensions deployed in their organization. [See this file for an example of a Google Doc using canvas-based rendering and to test out your extensions](https://docs.google.com/document/d/1vUnn0ePU-ynArE1OdxyEHXR2G0sl74ja_st_4OOzlgE/preview).

If you are building your own integrations with Google Docs,  we recommend using [Google Workspace Add-ons framework](https://developers.google.com/workspace/add-ons/concepts/types), which uses the supported Workspace APIs and integration points. This will help ensure there will be less work in the future to support periodic UI implementation changes to Docs.

If your company has developed a private Chrome Extension that you believe will be impacted and you are unable to migrate to the Google Workspace Add-ons framework, you can [submit this form to provide feedback and notify our team](https://docs.google.com/forms/d/e/1FAIpQLScFxMgvXlq2KMsp0UIM66pvThTF1hpojiXQTqyq9txW79OWag/viewform?usp=sf_link).

### Additional details

Compatibility for supported [assistive technologies](https://support.google.com/docs/answer/6282736?hl=en&ref_topic=6039805) such as screen readers, braille devices, and screen magnification features, will not be impacted by the canvas-based rendering change. We will continue to ensure assistive technology is supported, and work on additional accessibility improvements enabled by canvas-based rendering.

### Getting started

- **Admins and developers:** 
- To see an example of a Google Doc using canvas-based rendering, please see this [example file](https://docs.google.com/document/d/1vUnn0ePU-ynArE1OdxyEHXR2G0sl74ja_st_4OOzlgE/preview). We strongly recommend reviewing the current extensions used in Google Docs that are deployed within your organization.
- To ensure any Chrome extensions you build in-house continue to work as intended, we recommend [migrating them to the Google Workspace Add-ons framework](https://developers.google.com/workspace/add-ons/concepts/types).
- **End users:** No action required.

### Rollout pace

- Google Docs will be migrating slowly from HTML to canvas based rendering over the course of the next several months.
