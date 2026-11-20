# LLMs are making formal software verification feasible at a much larger scale

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-22

Anthropic and Theorem converted OSS-Fuzz fuzz testing into specifications and used Claude to prove, at the RISC-V binary level, that 239 entry points across 123 open-source libraries crash on no input under 64MB, producing about 180 million lines of Rocq proofs and fixing hundreds of bugs found along the way, including an out-of-bounds write triggered only by a specific ~20MB input and a reproduction of CVE-2026-56132. Other cases include proving Linux kernel zlib conforms to RFC 1950 using a self-built x86 semantics, and verifying a Rust Python interpreter with Verus, which matched CPython behavior on 99.95% of 1.7 million random programs. The post also reports that a shared workspace cut agent token consumption by 17%, and Opus 5.5 completed half of 36 verification tasks with about 40% fewer tokens than Opus 5.

## Practical use

Developers can adopt the fuzz-testing-to-specification verification workflow and reuse the published Rocq proofs, RISC-V and Linux semantics, and Claude skills to verify their own code; security teams can learn a viable path to memory-safety proofs at the binary level and the boundaries of trusted components.

## Evidence and limitations

The proofs cover only single-threaded static RISC-V binaries, musl libc, inputs under 64MB, and the verified entry points, which does not mean the code is bug-free; trusted components like Rocq, the ISA, and OS semantics may still be wrong, ASan cannot detect all memory-safety issues, caller misuse of libraries is out of scope, and token costs are high. The zlib cases involve only a few libraries, and corner-case bugs found have not all been fixed upstream.

[Source](https://www.anthropic.com/research/formal-verification)
