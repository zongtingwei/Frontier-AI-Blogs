# Developers can now add form field validation to Google Workspace add-ons and Google Chat app cards 

Source: https://workspaceupdates.googleblog.com/2025/02/add-form-field-validation-to-add-ons-and-chat-apps.html

### What’s changing

Starting today, Workspace add-ons and Chat app developers can add client-side input validation to Chat apps and add-ons.

Specifically, the [card UI](https://developers.google.com/workspace/chat/design-components-card-dialog) now supports required form field validation on the date-time picker, the multi select menu, the drop down menu and text input widgets via the Action API for [add-ons](https://developers.google.com/workspace/add-ons/reference/rpc/google.apps.card.v1#action) and [Chat apps.](https://developers.google.com/workspace/chat/api/reference/rest/v1/cards#action) Additionally, text inputs now support input type and format validation with input length limits via the Validation API for [add-ons](https://developers.google.com/workspace/add-ons/reference/rpc/google.apps.card.v1#validation) and [Chat apps](https://developers.google.com/workspace/chat/api/reference/rest/v1/cards#validation).

As a result, developers can ensure data accuracy and improve their app's user experience by catching errors before information is submitted.

![Example of the form validating if the user has populated all the required fields before submitting a form.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgAg-XAyQ0q8nX-5wh28vlKIz77RqJa7TVtuSU-g7yAkxvMpbiKFgXmHtBdyB5YODprre24CV5-a3S30o1i7v7ibXI8h5eWBzWw2fzo1HY5ynaD51VmCnBxqAw4alz34h0Y9XNSY9KzbF4SJkfMv-ZqMcgerdBzOgJHfRZOLCz5pqeIPkzeW3RpqPFYG2Y/s16000/Example%20of%20the%20form%20validating%20if%20the%20user%20has%20populated%20all%20the%20required%20fields%20before%20submitting%20a%20form.png)

*Example of the form validating if the user has populated all the required fields before submitting a form.*

![Example of the form validating the input type for text fields. The supported types are text, integers, decimals, email and emoji.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj7d8rBc0r_tjOI9NDz5m5x1k1zpIg4R_PUEyvLUBUZUogKaceJmmsJZHTwkhVahZPhc-NW2gk9OZUXz9r4TPL2P0kyyZaurju38JAPbub-SceM4unFxu2MqVXLqLid_5U58Xx7IdQ_vJswEDuyOGL5AOHN2MqgCT4ELhlekgYOzLlNCPVCJGC-M9r8Uok/s16000/Example%20of%20the%20form%20validating%20the%20input%20type%20for%20text%20fields.%20The%20supported%20types%20are%20text,%20integers,%20decimals,%20email%20and%20emoji.png)

*Example of the form validating the input type for text fields. The supported types are text, integers, decimals, email and emoji.*

![Example of the form limiting the allowed text input length to a specified length.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhCvrxh4XxJWyiC9KHA7YC-FHOfJ2RoeBhQno43axgig8APqEvhQyIEYrcBffN-V6DkVRVio-M_0uw6CPpyaOu4kgpuSqPkmzjPqmtEcI16-AJWAU3VntOujSa25Od4zYxS3G4KPTMECA-RxesRPrlNH_cy9U0r1Hymww3bWDcpmzmrKxJZwDf_Mzlo87s/s16000/Example%20of%20the%20form%20limiting%20the%20allowed%20text%20input%20length%20to%20a%20specified%20length.png)

*Example of the form limiting the allowed text input length to a specified length.*

### Getting started

- **Admins:** There is no admin control for this feature.
- **Developers:** Visit the Developer Documentation to learn more about [building interactive cards for add-ons](https://developers.google.com/workspace/add-ons/how-tos/interactions) and [building cards for Google Chat apps](https://developers.google.com/workspace/chat/design-components-card-dialog).

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Available now.

### Availability

- Available to all Google Workspace customers
