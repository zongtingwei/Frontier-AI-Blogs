---
article_id: 572018fa571958940016
source_content_hash: 1dbb588f5f820cade91bae6b3f4a176a67755e90e8e5895195352c5280b253c9
source_summary_hash: ab65df1564e04af169e6043e86a51032f7997acfb0bdbffbdee9a3f0a210215d
generated_at: '2026-11-13T15:53:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: MRC is designed to load balance a multi-plane network by
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: cc16c5f4687caecc6d859c845c6709173b0622b45c08437f31fa75bdfb8f45d1
---

# MRC and SRv6: Multipath Fault Tolerance for Large-Scale AI Training Networks

To address communication tail latency and network failures in synchronous pretraining, the report jointly designs Multipath Reliable Connection (MRC), a multiplane two-tier Clos topology, and static SRv6 source routing, using per-packet spreading, multipath congestion feedback, direct placement of out-of-order data, selective retransmission, and packet trimming to handle load and loss, with endpoints bypassing failed paths to reduce dynamic-routing interactions and operational coordination. The authors report production use at the time: during a 50,000-GPU job, multiple links flapping because of switch optical modules caused throughput to fall by about 25% over roughly one minute before recovering without job or connection failure; during a 75,000-GPU job, an upper-tier switch failure affected about one-quarter of connections and lost approximately 580,000 packets, but throughput was largely unaffected after failed paths were avoided, and a subsequent reboot also had no impact. Controlled tests achieved about 770 Gb/s of application bandwidth on an 800 Gb/s NIC and up to 92 GB/s per NIC in a 42,000-GPU NCCL send/receive test, while small-scale collective-communication comparisons favored MRC over the tested RoCE configuration for load balancing and loss recovery, although differing topologies and congestion-control settings prevent assuming equivalent gains in large-scale training.

## Practical use

The report informs joint evaluation of transport protocols, network topology, and routing for training clusters, with production incidents helping distinguish lost link capacity from interrupted jobs. Clustermapper's deterministic path probing also provides a reference for locating data-plane faults.

## Evidence and limitations

Evidence consists of author-reported production observations and controlled tests without a direct large-scale MRC–RoCE comparison, and the protocol supports only RDMA Write and Write with Immediate; plane balancing remains limited under mixed traffic that includes single-path flows or localized high loss, some anomalies require external probing and disabling policies, and NIC optical-module failures affecting all ports still cause connection failure. With 1% random packet loss injected simultaneously across every plane, MRC achieved only about one-third of target throughput, insufficient for sustained training.

[Source](https://cdn.openai.com/pdf/resilient-ai-supercomputer-networking-using-mrc-and-srv6.pdf)
