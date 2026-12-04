# Messages API requests can now be up to 128 MB

Source: https://claude.com/changelog/messages-128mb

Requests to the Messages API and the Token Counting API can now be up to 128 MB on the native Claude API, up from 32 MB. Long agent conversations and requests with many images or documents are less likely to need trimming first. Past the limit you get a 413 `request_too_large` error.

Other platforms keep their original limits, from 20 MB on Amazon Bedrock to 32 MB on Microsoft Foundry.
