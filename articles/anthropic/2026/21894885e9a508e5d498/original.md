# Finding and fixing an 18-year-old vulnerability in server firmware

Source: https://www.anthropic.com/research/server-firmware-vulnerability

Selected excerpts on disclosure and remediation

Alongside these findings, Claude developed a patch, which our team verified and shared with EDK II’s maintainers during the disclosure process.

They merged a refined version into the EDK II reference code on October 15.

Getting the fix onto deployed machines is much harder because of the way UEFI firmware is built and shipped.

UEFI firmware is not a single product but a stack of layers, each built by a different party.

The vulnerability is now fixed in the EDK II reference code on GitHub, and we have been coordinating with TianoCore and vendors including AMI, Insyde, AMD, Intel, Dell, and Supermicro.

The fix still has to move downstream into vendors’ firmware and across product lines.
