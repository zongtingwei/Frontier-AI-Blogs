# MRC and SRv6: Multipath Fault Tolerance for Large-Scale AI Training Networks

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/7713e039cb2ad859471547658937d239c28766b51dfb967af679f0afa64b5aae.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

To address communication tail latency and network failures in synchronous pretraining, the report jointly designs Multipath Reliable Connection (MRC), a multiplane two-tier Clos topology, and static SRv6 source routing, using per-packet spreading, multipath congestion feedback, direct placement of out-of-order data, selective retransmission, and packet trimming to handle load and loss, with endpoints bypassing failed paths to reduce dynamic-routing interactions and operational coordination. The authors report production use at the time: during a 50,000-GPU job, multiple links flapping because of switch optical modules caused throughput to fall by about 25% over roughly one minute before recovering without job or connection failure; during a 75,000-GPU job, an upper-tier switch failure affected about one-quarter of connections and lost approximately 580,000 packets, but throughput was largely unaffected after failed paths were avoided, and a subsequent reboot also had no impact. Controlled tests achieved about 770 Gb/s of application bandwidth on an 800 Gb/s NIC and up to 92 GB/s per NIC in a 42,000-GPU NCCL send/receive test, while small-scale collective-communication comparisons favored MRC over the tested RoCE configuration for load balancing and loss recovery, although differing topologies and congestion-control settings prevent assuming equivalent gains in large-scale training.

## Practical use

The report informs joint evaluation of transport protocols, network topology, and routing for training clusters, with production incidents helping distinguish lost link capacity from interrupted jobs. Clustermapper's deterministic path probing also provides a reference for locating data-plane faults.

## Evidence and limitations

Evidence consists of author-reported production observations and controlled tests without a direct large-scale MRC–RoCE comparison, and the protocol supports only RDMA Write and Write with Immediate; plane balancing remains limited under mixed traffic that includes single-path flows or localized high loss, some anomalies require external probing and disabling policies, and NIC optical-module failures affecting all ports still cause connection failure. With 1% random packet loss injected simultaneously across every plane, MRC achieved only about one-third of target throughput, insufficient for sustained training.

[Source](https://cdn.openai.com/pdf/resilient-ai-supercomputer-networking-using-mrc-and-srv6.pdf)
