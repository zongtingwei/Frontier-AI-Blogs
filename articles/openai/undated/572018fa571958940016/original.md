# Resilient AI Supercomputer Networking using MRC and SRv6

Source: https://cdn.openai.com/pdf/resilient-ai-supercomputer-networking-using-mrc-and-srv6.pdf

## Page 1

Resilient AI Supercomputer Networking using MRC and SRv6

          OpenAI                   Microsoft                   AMD                      Broadcom                     NVidia
        Joao Araujo             S. Anantharamu            K. Doddapaneni                Eric Davis                 Aviv Barnea
         Alex Chow               Abhishek Dosi           Murali Garimella           Dragos Dumitrescu             Idan Burstein
       Mark Handley∗               Mohit Garg                Vipin Jain              Mohan Kalkunte               Elazar Cohen
        Ryder Lewis             Mahdieh Ghazi                Yanfang Le               Bhaswar Mitra              Yamin Friedman
      Christoph Paasch          Torsten Hoefler            H. Nagulapalli           Guglielmo Morandin             Noam Katz
      Jitendra Padhye          Deepal Jayasinghe           S. Narayanan                Adrian Popa              Masoud Moshref
    Michael Papamichael            Jithin Jose∗               Rong Pan                 Costin Raiciu            Yuval Shpigelman
     Greg Steinbrecher          Abdul Kabbani             Rathina Sabesan               Eric Spada∗               Shahaf Shuler
     Amin Tootoonchian             Guohan Lu             Raghava Sivaramu              John Spillane               Shy Shyman
         Lihua Yuan                Yang Wang                 Rip Sohan∗              Niranjan Vaidya              Sayantan Sur∗


                          Abstract                                        As computations scale, communication becomes increas-
                                                                       ingly outlier-dominated [11] a phenomenon long known in
Tail latency dominates the performance of synchronous pre-
                                                                       the HPC community as system or network “noise” [22,32]. To
training jobs when running at very large scales. We describe
                                                                       make matters worse, network failures become more prevalent
a three-pronged approach: (1) a new RDMA-based trans-
                                                                       with scale; when they cause job failues they become expen-
port protocol, MRC, sprays across many paths and actively
                                                                       sive in lost GPU time. How then can we maintain acceptable
load-balances between them, eliminating the issue of flow
                                                                       training performance with jobs that require large numbers
collisions (2) the use of multi-plane Clos topologies to get
                                                                       of GPUs (up to 100,000 or more) to perform a synchronous
the benefits of high switch radix and redundancy, allowing
                                                                       computation? Broadly, any solution needs to do three things:
training clusters well over 100K GPUs to be built as two-tier
topologies while increasing physical redundancy, and (3) the           • Load balance the network evenly, so as to prevent conges-
use of static source-routing using SRv6 to allow MRC the                 tion due to flow collisions;
freedom to bypass failures by itself. We describe our experi-
ences running MRC and static SRv6 routing in production in             • Handle incast-based congestion without creating outliers;
OpenAI and Microsoft’s largest training clusters, where it has         • Handle link and fabric failures gracefully, without bringing
been used to train the latest frontier models. We demonstrate            down the training job.
how MRC allows AI training jobs to ride out many network
failures that previously would have interrupted training.                 To add to the problem, very small teams of people need to
                                                                       be able to manage the networks of multiple supercomputers
                                                                       each with many thousands of switches running multiple simul-
1     Introduction                                                     taneous training jobs with their own unique traffic patterns.
                                                                       We cannot rely on human intervention to diagnose and fix
As networks for AI training scale into the hundreds of thou-           individual network failures in a timely manner, so the protocol
sands of GPUs it becomes increasingly difficult to achieve             stack needs to be failure tolerant by design and the network
acceptable uptime and performance for the largest training             itself should have a very simple control plane, which requires
jobs. This is especially the case for synchronous pretraining,         almost no active management. Failed links or misbehaving
where each step of computation is performed in lock-step               switches need to be bypassed automatically. Failed nodes
by large numbers of GPUs, interspersed with communica-                 however, can already easily be removed from the running
tion between nodes to perform a combination of pipeline                jobs, without requiring global coordination.
parallelism, data parallelism, tensor parallelism and expert              To address these issues in very large training clusters we
parallelism [4, 36, 44]. The goal is to overlap communica-             designed, built and deployed Multipath RC (MRC), which
tion and computation to the maximum extent possible, so                extends the RoCE [26] Reliable Connection (RC) semantic
that the critical path is balanced and computation-dominated.          layer and draws upon lessons from Ultra Ethernet Transport
Achieving this at scale is challenging, as the duration of each        (UET) [10, 23]. Like UET, MRC employs packet spraying,
communications round is determined by the slowest transfer.            adaptive load balancing based on ECN, out-of-order memory
    1 Correspondingauthors: mjh@openai.com, jijos@microsoft.com,       placement of received data, selective retransmission, and uses
rip.sohan@amd.com, eric.spada@broadcom.com, ssur@nvidia.com            packet trimming to mitigate incast. Unlike UET, MRC is a


                                                                   1

## Page 2

a)                              T2 T2     1024 T2s   T2 T2      51.2Tb/s switches          2   Multi-plane Topology Co-Design
                     64 ports                                   (64 x 800Gb/s ports)

        32 ports                                                                           Consider a hypothetical cluster with 100,000 GPUs, each
            T1        32 T1s                 64                  32 T1s                    paired with an 800Gb/s NIC. We wish to achieve full bi-
                                            pods
     32 ports
                                                                                           section bandwidth to simplify workload placement. One op-
     32 ports                                                                              tion is a conventional three-tier Clos topology using today’s
            T0       32 T0s                                     32 T0s
     32 ports                                                                              fastest Ethernet switches (Fig. 1a). Currently datacenter-class
            32                    32                                         …
                                                                                           switches can achieve 51.2Tb/s giving 64 ports at 800Gb/s.
                                                        …
           NICs                  NICs                                                      Each Tier-0 (T0) switch connects down to 32 NICs and con-
                       64 pods x 32 T0s x 32 NICs = 65536 NICs                             nects up to 32 Tier-1 (T1) switches, giving a pod size of 1024
                                                                                           NICs. Each T2 switch connects to 64 different pods giving a
b)                                       256 T1s                                           cluster size of 64K NICs. If we wish to connect 100K GPUs
                            T1                     T1
                                        x 8 planes                                         we either need to use four tiers of switches, oversubscribe the
                                                            512 ports
                                                                                           network, or build multiple independent rails.
                                                               256 ports
                      T0           512 T0s x 8 planes T0
                                                                                              Alternatively, we can break out the 800Gb/s NIC by lane
                                                                 256 ports                 and use it as 8 x 100Gb/s ports (Fig. 1b). We build eight par-
                                                                  8 ports                  allel 100Gb/s Clos planes using the same 51.2Tb/s switches,
                        256                          256
                       NICs                         NICs                                   but now each switch has 512 ports. Each T0 switch connects
                   512 T0s x 256 NICs = 131,072 NICs (8 planes)                            down to 256 NIC ports and connects up to 256 T1 switches.
Figure 1: (a) 3-Tier 800 Gb/s single-plane topology vs (b)                                 Each T1 switch connects in turn down to 512 T0 switches,
2-Tier 8x100 Gb/s multi-plane topology                                                     giving a network of 131,072 GPUs. In this arrangement we
                                                                                           can easily accommodate our 100K GPUs using only two tiers
minimal extension to RoCE; MRC leverages and extends the                                   of switches. Such a multi-plane network has many advantages:
existing Verbs API but our AI workloads only require a subset
of the functionality so, at the transport level, only the RDMA                             • Latency is lower because the longest path traverses only
write and write-with-immediate operations are supported.                                     three switches rather than five or seven.

   Knowing that we would deploy MRC allowed us to co-                                      • Many more nodes are reachable in one hop (256 rather than
design the topology of training clusters with very high re-                                  32), so it is easier to take advantage of locality in the job,
silience in mind. Further, MRC’s adaptive load balancing                                     reducing latency and reducing load on T0 uplinks.
is extremely good at routing around failures by itself. We
took the unusual position of disabling dynamic routing in the                              • Cost and power consumption are reduced - for full bisection
switches because we didn’t want two adaptive routing mecha-                                  bandwidth we require 2/3 of the optics and 3/5 the number
nisms interacting with each other and dynamic routing wasn’t                                 of switches compared to a 3-tier network.
adding anything. Instead data packets are source-routed along
static paths using IPv6 segment routing (SRv6). Using static
                                                                                           • The impact of an in-network failure is much less. For ex-
routing seems at first glance to be the opposite of what we
                                                                                             ample, losing a T0-T1 link reduces capacity from a node
wish to achieve, but we will describe how this combination
                                                                                             by 3% in an 800Gb/s plane, vs 0.4% in a 100Gb/s plane.
leads to a highly resilient high performance training cluster at
the largest scale with a low operational burden.
                                                                                           • It is possible to lose a NIC-T0 link without bringing down
   In this paper we describe our experiences designing, de-                                  the training job. We still lose 12% of the NIC bandwidth, but
ploying and operating MRC at OpenAI and Microsoft. We im-                                    can easily ride out a link flap with the remaining capacity.
plemented MRC in 400 and 800Gb/s RDMA NICs: NVIDIA
ConnectX-8, AMD Pollara and Vulcano, and Broadcom Thor                                     It seems clear, therefore, that a multi-plane design has many
Ultra. We also implemented support for SRv6 in NVIDIA                                      advantages over a single-plane design, but there are some
Spectrum-4 and 5 switches running both Cumulus and SONiC,                                  challenges too. First, the workload needs to be able to survive
and collaborated with Arista to implement it in EOS on Broad-                              link and NIC port failures. Second, to fully use the network
com Tomahawk 5 switches. MRC is in large-scale production                                  we need to be able to load all network planes equally and
use in multiple very large AI training clusters, where it has                              load balance across all the many paths within a plane without
been used to train frontier large language models (LLMs)                                   suffering a loss of performance due to flow collisions. This is
for ChatGPT and Codex. We have released the MRC speci-                                     hard to do with traditional single-path transport protocols [2]
fication [41] under through OCP under an open license for                                  and is made harder by using lower speed network links which
anyone to use.                                                                             are easier to overload. This is where MRC comes in.


                                                                                       2

## Page 3

2.1    MRC Overview                                                     bisection bandwidth, the traffic aggregate should not experi-
                                                                        ence congestion, except from incast on the last hop, so ECN
MRC extends the RoCEv2 Reliable Connection (RC) trans-                  now acts as a load-balancing signal. The receiver echoes the
port protocol to support multi-path operation borrowing sev-            ECN signal back to the sender, indicating that this specific
eral features of UET [10, 23]. It supports the normal RoCE              path is more congested than others, and the sender temporar-
verbs interface and Queue Pair (QP) abstraction, but only               ily avoids it. Different MRC senders do not coordinate when
for write and write-with-immediate operations. At a protocol            choosing their EV sets, so even though each sender load bal-
level, the main features MRC adds are the following:                    ances well, the aggregate may be slightly uneven. ECN-based
• Every data packet contains the RDMA virtual address and               load balancing smooths out this unevenness, keeping internal
  remote key so the receiving NIC can write each arriving               queues from growing enough to cause congestive loss.
  packet to memory immediately, no matter the arrival order.               When a packet is not trimmed but actually lost, MRC as-
                                                                        sumes the path has failed and immediately stops using the
• Each packet contains an entropy value (EV) that dictates its          corresponding EV. Of course, not all loss is due to failed paths
  path through the network. The 32-bit EV is striped across            - packets can suffer bit errors or other issues - so permanently
  the UDP source port and IPv6 flow label in an MRC packet.             retiring an EV after one lost packet may leave us short of
  In a conventional network, changing the EV causes switches           working EVs. To avoid this, MRC sends background path
  to hash each packet to a different path from the ECMP                 probes to determine whether paths it assumed were bad are
  set. At QP startup, the sender generates an EV set for that           actually bad, and also detect if failed links have recovered. If
  QP—typically 128 to 256 entries. The sender then rotates              enough probes succeed, the EV is resurrected.
  through this set, using a different EV for each packet, so               At this point we have a transport protocol that can detect
  that all packets of a QP are sprayed across many paths on             path failures and bypass them in a few tens of microseconds.
  all planes in a multi-plane network without the application
  needing to know. This serves to load balance the network.
                                                                       2.2    Static Segment Routing
• Spraying is hard to combine with the priority flow control           In a conventional datacenter network we would use a dynamic
  (PFC) mechanism used in lossless Ethernet because a sin-             routing protocol such as BGP to determine reachability and
  gle flow reaches the last-hop switch over hundreds of paths.         route around failed links. Generally this works, though conver-
  Further, PFC tends to create head-of-line blocking between           gence can take a very large number of RTTs. Unfortunately,
  different collectives, hurting tail latency. Thus MRC dis-           high-radix two-tier topologies make this worse. Every desti-
  ables PFC and uses Ethernet in best-effort (lossy) mode.             nation corresponds to a large ECMP set - up to 256 entries in
                                                                       a 512-port T0 switch, one per uplink. This is not a problem
• The combination of best-effort Ethernet and out-of-order de-
                                                                       without failures, but most T1 switches may have at least one
  livery places a greater burden on recovering losses quickly.
                                                                       failed downlink. As a result a specific destination is unreach-
  MRC implements fast selective retransmission, using Se-
                                                                       able via some T1 switches, so a T0 switch cannot use the
  lective ACK (SACK) packets to indicate precisely which
                                                                       default ECMP set balanced across all uplinks to reach it. The
  packets have arrived at the receiver.
                                                                       number of large ECMP sets required in each T0 switch grows
• To further increase retransmission speed, especially un-             close to the total number of T0 switches. Maintaining so many
  der incast, MRC can use packet trimming [10, 20]. With               large ECMP sets can be challenging for dynamic routing and
  packet trimming, a packet that would have been dropped               for switch forwarding engines to support. Diagnosing routing
  due to congestion has its payload trimmed off and is priority-       problems at scale is notoriously difficult.
  forwarded to the destination. The receiving NIC then gen-               Given MRC will rapidly avoid failed paths and that we
  erates a NACK to trigger fast retransmission. This also lets         build redundant topologies, do we still need dynamic routing?
  MRC distinguish congestion loss from other packet loss,              In fact, combining end-system load balancing with switch-
  which in AI clusters is mostly due to link flaps and failures.       based dynamic routing makes network behavior harder to
                                                                       understand than either running alone. MRC reacts to a failure
   A protocol like MRC, designed around packet spraying, is a          first, avoiding the broken path; then dynamic routing re-routes,
very good fit for a multi-plane network. Each EV corresponds           changing ECMP mappings and disturbing load balancing.
to a specific path on a specific network plane. When MRC                  We took the position that, when running MRC, dynamic
generates its EV set, it chooses an equal number of EVs per            routing caused more problems than it solved, so we simply
plane. This immediately equalizes the traffic between planes.          disabled it, but we still need a way to map EVs to specific net-
   For each EV, MRC keeps a few bits of state about path               work paths. One option would be to run MRC with statically
health. In each switch, we enable Explicit Congestion Notifi-          configured ECMP routes, relying on MRC to avoid bad paths.
cation (ECN) in the normal randomized manner, but disable              The problem is that there still is not a simple mapping from
ECN on the last hop to the receiver. In a network with full            EV to path. For example, it would be hard to correlate MRC’s


                                                                   3

## Page 4

Figure 2: SRv6 forwarding using uN uSIDs

EV-based view of bad paths with the precise physical path,             Figure 3: Creating the SRv6 address from an EV and template
so we can report failures for repair. This led us to spray using
source routing, as prior work has suggested [20].                      switches, it still needs to be carried in data packets so the re-
   The approach we chose was to deploy IPv6 segment routing            ceiver can echo it. The SRv6 address itself cannot be echoed,
(SRv6) [15]. In the MRC NIC, at QP startup a set of entropy            as it is erased by the shifting process during forwarding.
values (EVs) are chosen, such that bits in each EV directly               To avoid holding both an SRv6 address and EV state per
embed the path choice available at each hop in the network.            path, we use an algorithmic mapping between each EV and
Each EV then maps to a specific unique path through the                its corresponding SRv6 address. Switch uSIDs are allocated
network to the destination NIC.                                        according to the network structure, allowing the EV value to
   SRv6 is a family of solutions; we use the micro-segment             be a compressed representation of the bits that vary between
ID (uSID) format [9], where the destination IPv6 address               SRv6 paths to that destination, plus the NIC port to be used.
consists of a 32-bit locator prefix followed by a sequence of             Fig. 3 illustrates how SRv6 destination addresses are cre-
16-bit uSIDs each corresponding to a specific switch along             ated for a QP traversing src→T0→T1→T0→dst. On QP
the path. We use the uN style of uSID, where each switch               startup, the NIC looks up the destination address prefix in
along the path is explicitly named. We describe the relation           a node-specific configuration file to obtain a generic SRv6
between EVs and SRv6 addressing in detail in Section 2.3.              address template for nodes in that row. The dst uSID in this
   The SRv6 forwarding process is shown in Fig. 2. When                template is specialized for this destination by copying in the
a packet arrives, the switch compares the first 48 bits of the         last-hop downlink number. This template is used by all pack-
destination address with the switch’s configured SRv6 locator          ets sent by the QP.
and uSID; if they match this is a valid SRv6 packet for the               The NIC also creates a set of EVs for this QP, striping
switch to process. The switch then left-shifts the uSID part of        across planes and paths within each plane. Each time a packet
the address by 16 bits, moving the next-hop uSID into the first        is sent, a new EV is selected from the active set. The tem-
48 bits. This new address is then looked up in the switch’s            plate is then further specialized to create the final destination
static forwarding table in the normal way. This forwarding             address by copying the plane number from the EV into all
table was configured when the switch was installed, and is gen-        uSIDs and the T0 uplink number into the T1 uSID. We also
erally never changed. The static route dictates which egress           use an extension of this scheme to forward between clusters.
port the packet uses. In all switches we deploy, this uN style
of SRv6 forwarding can be performed at line rate.
   MRC packets are IPv6 in IPv6 encapsulated, with the outer           2.4    Choosing Working Paths
destination address being the SRv6 path and the inner desti-           With a conventional protocol, resource management is split
nation address containing the destination NIC’s own address,           between routing and transport: routing delivers working paths
so that the receiving NIC can recognize and decapsulate the            to transport, and transport manages congestion on those paths.
packet before feeding it to the MRC RDMA pipeline.                     In a statically source-routed MRC network, all resource man-
                                                                       agement and failure handling is the role of MRC.
2.3    Mapping EVs to SRv6 Addresses                                      On QP startup, MRC must select a set of EVs, each map-
                                                                       ping to a unique path on a specific plane. MRC chooses EVs
MRC was designed to work with either hash-based ECMP                   equally split across the planes, then randomly selects a subset
forwarding or SRv6. The EV is embedded in each packet,                 of paths within each plane. Different senders in the same T0
striped across the UDP source port and the IPv6 flow label,            group do not coordinate their choices.
both of which are hashed by switches performing ECMP                      At pretraining job startup we ensure all nodes in the job
forwarding. The EV is also echoed in SACK and NACK                     have all NIC ports operational. MRC supports a denylist, al-
packets to indicate the congestion state on a path.                    lowing us to avoid paths that traverse links known to have
   When using SRv6, although the EV is not hashed by                   failed. To enable this, we implemented Clustermapper con-


                                                                   4

## Page 5

1x106                                                                               14                                    Cluster A




                                                                                   Number of link flaps
                                                          Cluster A




    Losses per sec
                                                                                                          12
                     100000                                                                               10
                      10000                                                                                8
                                                                                                           6
                       1000                                                                                4
                        100                                                                                2
                              5   10        15       20           25                                       0
                                                                                                               0   50    100       150    200          250
                                    Time (minutes)
                                                                                                                         Time (minutes)
  Figure 4: Startup losses without mapping out bad paths
                                                                                                          Figure 5: Link flaps between T0 and T1
sisting of an agent on every node; together these map which
links are currently down or have excessive loss. Static SRv6               using a randomly chosen EV. If the probe is acknowledged,
routing makes this very simple: unlike with ECMP hashing,                  the reverse EV for that plane is set to the probe’s EV. If data
we know exactly which path a Clustermapper probe packet                    traffic is sent, the reverse EV is updated from data SACKs
will take, and know it is the same path an equivalent MRC                  instead of needing EV probes. Thus the reverse EV set always
packet will take. Unlike switch-based telemetry, the resulting             contains EVs known to be up and working.
map gives ground truth about forwarding-plane health.
   In fact, for pretraining it has not proved necessary to use
Clustermapper to set denylists for failed T0–T1 links. QPs
                                                                           3   Operations
are very long lived and MRC quickly routes around failures
                                                                           A goal of MRC was to simplify network operations, so that
and settles on good paths. On CX8 MRC each QP starts by
                                                                           very large supercomputer networks can be operated by small
populating a large EV set, typically over 100 entries, plus a
                                                                           teams. Key to this is that with MRC, most network failures
backup EV set for failures. The QP starts spraying packets
                                                                           do not require quick reactions from the network operators.
across the corresponding paths. Some paths are down; packets
                                                                              Our experience has been that link failures and flapping links
are lost and retransmitted, and the EV is swapped with one
                                                                           between T0 and T1 switches can largely be ignored. We still
from the backup set. Even without prior knowledge, MRC
                                                                           schedule failed links for repair, but at lower priority. Figure 5
maps out bad paths quickly enough that the slight startup
                                                                           shows the total number of link flaps per minute between T0
performance loss is not a problem.
                                                                           and T1, as reported by the switches, while running a very large
   Fig. 4 shows the packet loss rate as a 75K GPU pretrain-
                                                                           synchronous pretraining job on Cluster A (Table 1). These
ing job starts without pre-populating the denylist. The figure
                                                                           links are left in service because they simply do not cause a
shows the total losses per second on one of the four NICs per
                                                                           problem. MRC spreads traffic across enough paths that when
node, summed across all nodes in the job. The graph uses a
                                                                           a link used by a QP flaps, only a very small number of packets
logscale to make the background rate visible. The horizontal
                                                                           per QP are lost, often just one, and the corresponding EV is
line shows one loss per second per NIC - at 800Gb/s this
                                                                           removed. The missing packet is selectively retransmitted on a
would be a loss rate of 1 packet in 25 million. The loss rate
                                                                           different path, and the impact on the job is negligible.
across the whole job falls well below this point within a cou-
                                                                              Prior to MRC, when a flappy link was banned for repair, it
ple of minutes, but even in the first minute less than 5 packets
                                                                           would be administratively taken down so data traffic could not
per QP are lost. Given that we have to ramp up large training
                                                                           use it. Only once it was repaired and tested would it be brought
jobs slowly to avoid destabilizing the power grid, this startup
                                                                           back up. Initially we took this approach with MRC too, but
transient has minimal impact on training time.
                                                                           it became clear it was unnecessary. Now we leave links in
                                                                           service while they are being repaired: MRC maps them out
Reverse Paths: MRC sends RoCE cumulative ACKs, MRC                         when they drop, and only brings them back when enough
SACKs and MRC NACKs on the reverse path. The EV set                        probes succeed over time. This requires less coordination
on the forward path is updated based on SACK and NACK                      and ensures links are available whenever they actually work,
information, but what EV should reverse path packets use?                  but not used when too unreliable. It is also robust to the
MRC isn’t especially sensitive to reverse-path loss, but it does           inevitable disruption caused when a technician repairing one
have some impact on tail latency.                                          link disturbs neighboring links, causing them to flap.
   With bidirectional traffic, control packets could use any EV               Switch software is complex and so prone to bugs [28,39,45]
from that endpoint’s active EV set, but many collective QPs                which can hinder fault detection and sometimes cause the
are unidirectional at any instant. We could reverse the SRv6               control plane to fail to route around failures. According to a
forward path, but unfortunately this won’t always work.                    datacenter study covering 180,000 switches over three months
   One solution we have found to work well is to keep a small              [39], 17% of switch failures are due to software bugs. Such
reverse EV set for control packets, with at least one EV per               bugs can cause control-plane and dataplane divergence, where
plane. Each RTT that the QP is active inbound but generates                the control plane fails to accurately detect dataplane failures
no outbound traffic, the receiver sends an EV probe packet                 [28, 39]. These studies match our own experience: we have


                                                                       5

## Page 6

Table 1: Experiment Platform Configurations
 Cluster      NIC                                                  Switch                           Topology
 Cluster A    NVIDIA GB200 + CX8 (800 Gbps)                        NVIDIA SP4 & BRCM TH5            2-Tier 4 x 200 Gbps Multi-plane
 Cluster B    NVIDIA GB200 + CX8 (800 Gbps)                        NVIDIA Spectrum 5                2-Tier 8 x 100 Gbps Multi-plane
 Cluster C    AMD MI355 + Pollara (400 Gbps)                       Broadcom Tomahawk 5              2-Tier 4 x 100 Gbps Multi-plane
 Cluster D    NVIDIA RTX 6000 + Broadcom Thor Ultra                Broadcom Tomahawk 5              2-Tier 400 Gbps Single-plane

seen a wide range of bugs, including cases where the control           The combination of T0 and T1 self-probes lets us immedi-
plane and links are up, but the switch stops forwarding packets.       ately localize precisely which link or switch has a problem:
This last case is particularly pernicious.                             if T0 probes show no problem but T1 probes do, we know
   When using static SRv6, MRC doesn’t care about the state            the issue is the T0–T1 link, not the NIC–T0 link. We could
of the control-plane: if packets don’t flow, it removes the            run this probing on demand, as soon as MRC reports a path
path. When we see a T1 switch that is not happy, we simply             problem, but in practice we found it useful for Clustermapper
reboot it without concern for routing convergence or needing           to detect issues even when no workload is running, and the
to coordinate with active training jobs. MRC maps out EVs              cost of continuous probes is low.
that traverse the failed switch and restores them afterwards,             Without SRv6, it is harder to get this level of ground truth
with negligible effect on job performance. We do have to be            on network health. It is much easier to interpret data from
more careful with NIC-T0 links and T0 switches, as these do            probes sent from an agent through the network back to itself,
have a measurable effect. A failed NIC link will not cause a           rather than mechanisms like pingmesh [19], which must send
QP failure; rather the NIC detects the link has dropped and            to a remote node that may not be up. Unlike with ECMP hash-
MRC remaps EVs to avoid the failed port. Many packets are              ing, there is no ambiguity about which path a probe packet
lost right after the link drops. Remapping all the EVs from            takes, there is no dynamic routing changing forwarding paths
the many QPs in use is not instantaneous in the CX8 MRC                underneath, and we know MRC data packets take the same
implementation, so this causes a glitch in job throughput.             paths. While directly pinging switches is possible without
MRC then uses a port state bitmap in SACK packets to notify            SRv6, ICMP probes are handled by the control plane, which
remote QP endpoints that the port is down, so they also remap          limits probing frequency. With SRv6, the switch treats a probe
their EVs to avoid the failed plane. Once this has happened,           like any other data traffic, handling it in the dataplane and
which typically takes a few seconds, the QPs are back to being         enabling high-frequency probing.
fully functional, but using one fewer plane.
   We have deployed both four-plane (4 x 200Gb/s) and eight-           4    Inter-plane Loading
plane (8 x 100Gb/s) MRC supercomputers. The impact of a
NIC port failure is obviously smaller with eight-planes, but           We took two decisions to simplify MRC behavior that have
even with four planes the effect on training job performance           consequences. First, when MRC maps an EV out of its active
can be relatively small – the precise amount depends on job            set, it replaces it with one from the same plane. This ensures
layout, but can be significantly less than the lost capacity. We       load balancing remains exactly equal between planes when
detect the failure and allow the job to continue with reduced          all NICs have all planes available. We made this choice to
performance. Most of the time the port recovers relatively             avoid false incast at the destination, where mild congestion
quickly with no lasting impact. When a port fails down and             on different flows’ T0 uplinks can cause them to load planes
stays down, we ban the node and report it for repair.                  unevenly, making some planes more congested than others
   Not requiring control-plane action for a training job to ride       when flows converge at a destination.
out failures is only part of the operations story. We still need          Keeping the active EV set equal between planes means two
good telemetry to root-cause failures, tune job performance,           cases are not handled well by default. First, if any single-path
and of course debug MRC itself.                                        traffic is present on the back-end MRC network, MRC will
   Clustermapper is key here. The Clustermapper agents run-            be constrained by the most congested plane and lose capacity.
ning on all cluster nodes together probe every link in the             This is obviously not a problem if the back-end network only
network every millisecond. This gives us fine-grained health           runs MRC. A consequence is that if we lost sufficiently many
data, allowing us to schedule links for repair or switches for         T0–T1 links in a single plane, that plane would become the
rebooting. A Clustermapper agent on each node probes each              bottleneck and we would lose performance. In practice, we
of the 16 or 32 directly connected T0s (one per port, on each          have not seen this in production.
of the four NICs per node) by sending probes source-routed                Second, and partly as a consequence of keeping planes
to the T0 and back to the same agent. This identifies issues           evenly loaded, if a NIC–T0 link does not fail completely
with NIC–T0 links or T0 switches. Each agent also probes a             but instead has an unacceptably high packet loss rate, MRC
subset of the T1 switches, again source-routing to the T1 and          cannot rebalance to avoid the bad plane because it cannot
back, so that all T0–T1 links are probed at high frequency.            reliably tell whether the problem is at its end or the remote end.


                                                                   6

## Page 7

8                                                                           6
Clustermapper can, because it probes to the local T0 and back.                                7
                                                                                                                                                                          5




                                                                          Throughput (Pb/s)                                                                                      NIC-T1 links down
Thus we delegate detecting this case to a Clustermapper policy                                6
                                                                                                                                                                          4
decision; the bad plane can then be avoided by specifying a                                   5

matching denylist entry.                                                                      4                                                                           3
                                                                                              3
   In practice, keeping all planes evenly loaded is a very useful                                                                                                         2
                                                                                              2                                                 Job Throughput
invariant. All planes normally look the same in network stats                                                                                 Ports down (NIC)            1
                                                                                              1
                                                                                                  Cluster A                                 Ports down (switch)
once MRC has avoided bad links, so if one plane looks worse                                   0
                                                                                                  0            10           20     30      40        50         60   70
                                                                                                                                                                          0

than the others, it generally points to a network problem.                                                                       Time (minutes)


                                                                          Figure 6: Impact of a flapping NIC-T0 switch transceiver
5     Experiments
                                                                                              7000                                                                        5
                                                                                                           Cluster A                               Loss, node A
We present results from four different AI Training clusters;                                  6000




                                                                                                                                                                              NIC-T0 ports down
                                                                                                                                                  Loss, node B            4



                                                                          Loss (pkts/sec)
                                                                                              5000                                                Loss, node C
the cluster configuration and topology details are presented                                                                                      Loss, node D
                                                                                                                                                                          3
                                                                                              4000                                                Loss, node E
in Table 1. All the clusters follow the 2-Tier multi-plane                                    3000
                                                                                                                                                   Loss, node F
                                                                                                                                                  Loss, node G            2
topology as described in Figure 1b. Each multi-plane NIC                                      2000                                                Loss, node H
                                                                                                                                              Ports down (NIC)            1
connects to a group of T0 switches, one per plane. T0 switches                                1000                                          Ports down (switch)
of corresponding planes are merged at T1 layer.                                                       0                                                                   0
                                                                                                          30           32         34          36           38        40
   If a flow goes from one NIC to another NIC in the same                                                                         Time (minutes)
T0 group, we refer to it as T0-local. Conversely, if the end-
points are in different T0 groups, the flow must traverse the                                 Figure 7: Packet loss rates during the event in Fig. 6
T1 switches; we refer to it as cross-T1.
                                                                            Fig. 7 zooms in on the loss rates of the eight most affected
                                                                         nodes. Red nodes are those whose ports flapped, whereas blue
5.1    Training Results                                                  ones were actively sending to the affected nodes at the time
                                                                         of the flap. MRC recovered the losses quickly enough that the
MRC has been used to train OpenAI’s most recent frontier
                                                                         impact on the job was relatively small.
models at very large scale. The constant rate of T0–T1 link
                                                                            During a 75K GPU pretraining job, we had four cases
flaps in Cluster A, shown in Fig. 5, has had almost no impact
                                                                         where T1 switches had to be rebooted. Fig. 8 shows one of
on performance. In fact, fixing these flaps is a very low priority
                                                                         them. The red line shows the percentage of packets the switch
activity, as the operational effort is better spent elsewhere.
                                                                         dropped, as seen by Clustermapper. The switch stopped for-
   We have observed many back-end network failures dur-
                                                                         warding packets, though it remained up. This was detected
ing training jobs; very few cause job failure or significant
                                                                         by automation and it was rebooted at t=0. The switch fully
performance degradation. Losing NIC–T0 links does affect
                                                                         resumed forwarding by t=2 mins. The purple line shows the
performance, though we observe that most such events are
                                                                         percentage of packets dropped each minute, multiplied by
transient and the job can often recover to full speed quickly
                                                                         10K to make it visible. Around a quarter of QPs were affected
without evicting nodes.
                                                                         and around 580K packets were dropped. The blue line shows
   Fig. 6 shows an event that occurred during a 50K GPU
                                                                         total job throughput: it dips when the switch initially failed,
production pretraining job at OpenAI using MRC on CX-8
                                                                         as many QPs lost packets, but they quickly mapped out the
NICs in Cluster A. This supercomputer network is configured
                                                                         bad path and throughput was largely unaffected afterwards.
as 4 x 200Gb/s ports per NIC, with MRC spraying each QP
                                                                         When the switch actually rebooted, there was no impact.
across all four ports. An optical transceiver on a T0 switch
                                                                            Despite this resiliency, some single points of failure remain.
suffered a glitch, and flapped all its four links in rapid suc-
                                                                         We use 800 Gb/s NIC optics, split into 4x200 Gb/s links. If
cession. These four links connected to NICs on four different
                                                                         the NIC transceiver itself flaps, we lose all ports on the NIC,
nodes, of which three were active in the training job at the
                                                                         and cannot ride this out because QPs fail. We do see such
time. The graph shows the times the NICs think the link was
                                                                         events when training at scale, but fortunately they are rare. A
down and when the switches think the link was down, which
                                                                         different optical design might avoid this issue altogether.
are not precisely the same times.
   As this is a synchronous pretraining job, the slowest node
dictates overall performance. In Fig. 6, throughput suffered             5.2                      Testbed Results
approximately a 25% reduction over the minute of flaps, then
recovered to full speed immediately afterwards. The job did              We present a range of experiments that demonstrate how MRC
not crash, no QP failed, and the affected nodes did not need to          behaves in more controlled testing environments using the
be removed from the job. Such transceiver glitches are rarer             MRC implementations on NVIDIA’s CX-8 NIC, AMD’s Pol-
than individual link flaps, but they do happen occasionally.             lara NIC and Broadcom’s Thor Ultra NIC.


                                                                     7

## Page 8

14                                                 Cluster A       100                 and recovers as they are restored. On link failure, MRC detects



 Throughput (Pb/s)
                     12
                     10
                                                                                        80                  the link down event and re-balances EVs across the remaining

                                                                                              Percent
                      8                                                                 60                  planes. It also updates the link-state bitmap in SACK packets
                      6             Loss via T1 (percent)                               40                  to notify the remote endpoint that the link is unusable, prompt-
                      4               Throughput (Pb/w)                                                     ing the remote MRC instance to remap its EV set to avoid
                              RTX total (percent x 10000)                               20
                      2                  Switch Rebooted
                      0                                                                 0
                                                                                                            the failed plane. We observe a brief interruption of less than a
                       -15         -10               -5             0               5                       second during failure detection, EV remapping, and packet
                                         Time (minutes from reboot)
                                                                                                            retransmission, after which both inbound and outbound QPs
                     Figure 8: Impact of a T1 switch failure and reboot                                     stabilize over the remaining links. As links recover, traffic in
                                                                                                            both directions quickly resumes using them.
5.2.1                     Point-to-Point Communication Performance                                             In Fig. 9b, we flap four of the eight links on a single CX8
                                                                                                            NIC to emulate a realistic production failure scenario in
The table below presents the point-to-point latency and                                                     which multiple links may be impacted simultaneously due to
bandwidth communication performance of MRC on CX-                                                           a shared OSFP port or transceiver. Such failures can cause all
8, measured on Cluster B using the ib_write_lat and                                                         links associated with the port to go down at once, resulting in
ib_write_bw perftest between a single client and a single                                                   the loss of up to four links concurrently. As shown in Fig. 9b,
server with one and four QPs, respectively.                                                                 MRC quickly stabilizes at approximately half the nominal
                                                                                                            bandwidth when all four links are taken down (around the 5
                     Topology     Message Size              Metric         Result
                                                                                                            second mark), and rapidly recovers once the links are restored
                     T0-Local     2B                        Latency        5.09 µs                          (around the 17 second mark). While link flap durations in
                     T0-Local     32 KB                     Bandwidth      ≈ 770 Gb/s                       practice are typically much shorter, this experiment synthet-
                     Cross-T1     2B                        Latency        6.54 µs                          ically induces a flap by disabling the links and re-enabling
                     Cross-T1     32 KB                     Bandwidth      ≈ 770 Gb/s                       them after a fixed interval.
   The bandwidth test performs back-to-back writes of a fixed                                                  Fig. 9c illustrates the impact of T0–T1 link failures on
32 KB message size and reports the achieved application-level                                               MRC traffic. Because MRC sprays packets from each QP
GPU-to-GPU bandwidth. Both T0-local and cross-T1 config-                                                    across a large number of paths, T0–T1 link failures have a
urations achieve approximately 770 Gb/s, corresponding to                                                   substantially smaller impact than NIC–T0 failures. In this
96% of the theoretical peak bandwidth. This indicates that                                                  experiment, we run cross-T1 ib_write_bw and synthetically
steady-state throughput is not constrained by whether traffic                                               disable twenty links sequentially. Telemetry collected dur-
remains within a single T0 or traverses T0 boundaries.                                                      ing the run indicates that the majority of these links were
   The latency test uses two-byte messages and measures the                                                 actively carrying traffic prior to failure, demonstrating broad
time from posting the write until completion is delivered at                                                utilization of the available paths. As links are taken down,
the sender, dividing the result by two to approximate one-way                                               MRC maps out the affected EVs and retransmits lost packets
latency. T0-local communication achieves a latency of 5.09 µs,                                              over alternate paths. Bandwidth is reported at approximately
while cross-T1 communication exhibits a higher latency of                                                   200 ms granularity, and we observe minimal impact on overall
6.54 µs. The T0-local latency reflects fixed MRC control-path                                               throughput even as active links are removed.
overheads such as queue pair processing, work request han-                                                     Fig. 9d also shows the effect of flapping eight T0–T1 links
dling, and path management. The additional latency observed                                                 simultaneously and restoring them after a few seconds, as may
in the cross-T1 case is attributable to extra switch hops when                                              occur due to a switch transceiver flap. Telemetry shows that
crossing between T0 domains. These effects modestly im-                                                     these links were carrying traffic prior to the flap. As in the pre-
pact short-message latency while having negligible effect on                                                vious experiment, MRC reroutes traffic and recovers rapidly,
large-message bandwidth.                                                                                    resulting in negligible impact on workload-level performance.


5.2.2                     MRC Response to Link Down and Flap Events                                         5.2.3   MRC Behavior with T0/T1 Switch Failures

We study how MRC responds to network failures on Cluster B,                                                 Although uncommon, switches may become unresponsive
including link down and link flap events at different points in                                             or crash during production workloads in large-scale train-
the network, as well as transceiver flaps. Results for similar                                              ing clusters. To evaluate the resulting impact on workload
experiments run on Cluster D are shown in the Appendix.                                                     performance, we conducted experiments on Cluster B in
   We first examine how the throughput of a transfer using                                                  which T0 and T1 switches were taken down while running
four QPs degrades gracefully as NIC–T0 links fail. We run                                                   ib_write_bw to drive network traffic.
bidirectional ib_write_bw between two T0-local NICs and                                                        Fig. 10 illustrates the impact of taking a T0 switch down
sequentially bring NIC–T0 links down. As shown in Fig. 9a,                                                  during the experiment. After EV remapping completes, the
throughput decreases as links are taken offline one at a time                                               steady-state bandwidth drops by approximately 100 Gb/s, re-


                                                                                                        8

## Page 9

1600                                                                                         1600




                        Throughput (Gb/s)
                                            1200                                                                                         1200

                                                800                                                                                       800

                                                400                                                                                       400

                                                                                                                         Cluster B                                                                                                                                                Cluster B
                                                  0                                                                                         0
                                                      0                  50                100              150               200               0                                 5                          10            15                                        20               25
                                                                                           Time (s)                                                                                                                Time (s)

                                                                    (a) T0-local: NIC–T0 link fail/recovery                                                                                (b) T0-Local: Four NIC Links Flap
                                            1600                                                                                         1600




                        Bandwidth (Gb/s)                                                                                                                                                                                                 Links restored
                                            1200                                                                                         1200


                                                                                                                                                                                           Links down
                                                800                   20 links                                                           800
                                                                      taken down
                                                                      sequentially
                                                400                   (1 s intervals)                                                    400

                                                                                                                        Cluster B                                                                                                                                                Cluster B
                                                 0                                                                                         0
                                                      0        5    10        15      20      25    30      35     40    45     50              0                        10           20                30        40      50                              60             70      80        90
                                                                                           Time (s)                                                                                                                Time (s)

                                                                          (c) Cross-T1: T0–T1 link fail                                                                                             (d) Cross-T1: T0–T1 link flap

                                                                   Figure 9: T0-Local and Cross-T1 Reliability Results with ib_write_bw (bi-directional)

                   1600                                                                                                                                             1600




   Throughput (Gb/s)                                                                                                                                Throughput (Gb/s)                                                                                          Switch restored
                   1200                                                                                                                                             1200



                                                                                                                                                                                                                        Switch failure
                       800                                                                                                                                              800

                       400                                                                                                                                              400

                                                                                                                  Cluster B                                                                                                                                                          Cluster B
                           0                                                                                                                                             0
                                            0             20        40             60      80         100        120      140                                                 0                   50              100                  150                       200               250       300
                                                                                    Time (s)                                                                                                                                         Time (s)


Figure 10: T0-Local ib_write_bw during T0 switch failure.                                                                                  Figure 11: Cross-T1 ib_write_bw during T1 failure/recovery.

flecting the removal of EVs associated with the failed T0                                                                                  NVIDIA’s MRC debug capability to inject controlled errors
switch from the active EV set. Throughput then stabilizes at a                                                                             at the EV level. Specifically, we configured a selected EV to
level proportional to the remaining available network capacity.                                                                            drop 20% of its packets and measured the resulting EV state
This behavior closely mirrors the results presented in Fig. 9a,                                                                            transitions and end-to-end performance using the cross-T1
confirming that MRC failure handling is driven by end-to-                                                                                  bidirectional ib_write_bw benchmark. To isolate and clearly
end path availability rather than the specific location or type                                                                            observe EV status updates, we restricted the system to a small
of underlying fabric fault. As a result, switch-level failures                                                                             fixed set of 16 paths, forcing just two paths per each of the
manifest as a predictable reduction in usable path diversity,                                                                              eight planes.
while preserving application progress and maintaining stable
                                                                                                                                              During the experiment, we continuously monitored EV
throughput over the remaining healthy paths.
                                                                                                                                           status to capture how the system reacts to injected faults. As
   Fig. 11 illustrates the impact of taking a T1 switch down
                                                                                                                                           shown in Fig. 13, EV-A is initially active while EV-B remains
during a cross-T1 ib_write_bw experiment with four QPs.
                                                                                                                                           inactive. At approximately 51 s, when packet drop is induced
In this scenario, each QP is sprayed across a large number
                                                                                                                                           on EV-A, its status transitions immediately to inactive, and EV-
of paths, and sufficient alternative EVs remain available to
                                                                                                                                           B is activated as a replacement. This behavior demonstrates
sustain the aggregate network capacity. Consequently, no
                                                                                                                                           MRC’s ability to promptly detect faults and switch traffic to an
steady-state bandwidth degradation is observed despite the
                                                                                                                                           alternative EV, aligning with the sustained line-rate bandwidth
failure. Once the T1 switch is restored, transient fluctuations
                                                                                                                                           observed in Fig. 12.
subside and bandwidth returns to a stable level.
                                                                                                                                             We repeated the experiment with different packet drop rates
5.2.4                        Robustness to Path-Level Packet Loss                                                                          and observed the same qualitative behavior: the affected EV
                                                                                                                                           was promptly removed from the active set, traffic was trans-
To evaluate the robustness of MRC under transient link im-                                                                                 parently redirected to alternative paths, and application-level
pairments, we conducted this experiment on Cluster B using                                                                                 bandwidth remained stable.


                                                                                                                                     9

## Page 10

1600                                                                                                                                                          client1–server1
                                                                                                                                                           Active




                                                              Packet drop imposed
   Throughput (Gb/s)
                          1200
                                                                                                                                      Activity
                                                                                                                                                                                                                EV-A
                                                                                                                                                                                                                EV-B
                              800
                                                                                                                                                          Inactive
                              400                                                                                                                                    0     20      40            60        80          100

                                                                                                                Cluster B                                                               client2–server2
                                      0
                                          0        20    40              60         80   100       120    140    160    180                                Active

                                                                                                                                      Activity
                                                                                    Time (s)
                                                                                                                                                                                                                EV-A

                                  Figure 12: Packet-drop reliability experiment.                                                                          Inactive                                                   Cluster B
                                                                                                                                                                     0     20      40            60        80          100
                                                                                                                                                                                           Time (s)
                                                                                                                  Cluster B
                       Active
                                                                                                                                    Figure 14: Path activity during load balancing experiment.

   Activity
                                                                                                           EV-A                                             800
                                                                                                           EV-B




                                                                                                                                      Throughput (Gb/s)
                                                                                                                                                            600


                       Inactive
                                                                                                                                                            400
                                  0           20        40         60                80      100    120     140        160
                                                                                                                                                            200
                                                                                    Time (s)
                                                                                                                                                                                                                  Cluster B
                                                                                                                                                              0
  Figure 13: Path activity during packet-drop experiment.                                                                                                                64M    128M      256M      512M        1G           2G
                                                                                                                                                                                       Message Size
5.2.5                             Load Balancing Across EVs
                                                                                                                                   Figure 15: NCCL send/recv performance at 42K GPUs scale.
We evaluate MRC’s ability to dynamically balance load across
EVs using a controlled two-flow experiment in Cluster B.                                                                           used the NCCL-tests sendrecv benchmark, in which each
The setup consists of two communication pairs operating                                                                            node concurrently sends data to and receives data from a
over two EVs (EV-A and EV-B) within the same plane. We                                                                             neighboring peer, forming a steady-state bidirectional commu-
first establish an initial flow between client1 and server1.                                                                       nication pattern. The reported bandwidth corresponds to the
In the steady state, this flow is mapped entirely onto EV-A,                                                                       measured per-NIC throughput. As shown in Fig. 15, NCCL
achieving near line-rate bandwidth while EV-B remains idle.                                                                        over MRC achieves up to 92 GBytes/s for large message sizes
At approximately 65 s, we introduce a second flow between                                                                          at a scale of 42K GPUs.
client2 and server2, which is explicitly forced to use EV-A.
This creates transient congestion, with both flows contending                                                                      5.2.7                      Comparison with RoCE
for the same EV.
   Upon detecting this congestion via ECN, MRC triggers                                                                            We don’t have a large deployment that can perform a direct
traffic redistribution to rebalance load across the available                                                                      comparison between MRC and RoCE, but we built two small
EVs. Specifically, the client1-server1 flow is migrated to                                                                         scale testbeds, one using AMD Pollara NICs (Cluster C) and
EV-B, while the client2-server2 flow continues on EV-A.                                                                            one using Broadcom Thor Ultra NICs (Cluster D), to compare.
This transition is clearly visible in the per-EV activity traces                                                                      Cluster C consists of 64 GPUs, each paired with a Pol-
shown in Fig. 14: EV A transitions from serving a single flow                                                                      lara 400 Gb/s NIC, using TH5 switches in a two-tier Clos
to hosting the second flow exclusively, while EV-B becomes                                                                         topology. For RoCE, we configure a single-plane network, as
active as it assumes responsibility for the migrated flow. Im-                                                                     is common, with 400 Gb/s links and ECMP routing. In this
portantly, this redistribution occurs without observable perfor-                                                                   configuration, PFC is enabled and DCQCN is used as conges-
mance degradation. Both client-server flows sustain near-peak                                                                      tion control to avoid excessive PFC activation. For MRC, we
bandwidth throughout the transition, with aggregate through-                                                                       configure a four-plane network with four 100 Gb/s links per
put remaining close to line rate. The results demonstrate that                                                                     NIC; we disable PFC and use SRv6 routing. This is the clos-
MRC can effectively rebalance traffic across EVs in response                                                                       est like-for-like comparison we can build while giving each
to dynamic load changes, maintaining stable, high throughput                                                                       protocol its preferred environment: the GPUs, NICs, switches,
with minimal disruption.                                                                                                           and aggregate bandwidth are identical.
                                                                                                                                      We wish to understand two things. First, does MRC load
                                                                                                                                   balance better than RoCE, even with QP scaling? Second,
5.2.6                             NCCL Collective Execution at Scale
                                                                                                                                   does MRC’s selective retransmit really help typical AI collec-
We also conducted NCCL microbenchmark experiments on                                                                               tives in the presence of network problems? To answer this, we
Cluster B to evaluate the scalability of MRC. Specifically, we                                                                     run two sets of experiments. First, we run all-reduce on a ring,


                                                                                                                              10

## Page 11

400
                             Cluster C                                                          can retransmit fast enough that 0.1% loss has little impact. At
                       350       MRC, 1 QP
                                                                                                smaller message sizes the collective is more latency-bound,


   Throughput (Gb/s)
                       300      RoCE, 1 QP
                              RoCE, 16 QPs
                       250          No loss                                                     and recovering packet losses has more impact due to tail
                       200        0.1% loss
                                    1% loss                                                     losses not being possible to mask. MRC still performs rel-
                       150
                       100                                                                      atively well though. We don’t expect an AI cluster to have
                       50                                                                       persistent high loss rates, but we do see a range of causes of
                        0                                                                       loss transients; synchronous pretraining does not care about
                                 4        16   64       256        1024     4096   16384
                                               Message Size (MB)                                mean performance—only the tail matters—so at scale, having
                                                                                                a protocol that tolerates loss is important.
Figure 16: MRC and RoCE performing 64-way ring all-
reduce, for varying message size and loss rates                                                    At 1% loss RoCE is pretty much ususable and even MRC
                                                                                                only gets around a third of the intended throughput. This is
                       400                                                                      enough to ride out a short transient burst of loss, but not good
                             Cluster C
                       350                                                                      enough for continued training. It is worth noting that this test


   Throughput (Gb/s)
                       300                                                                      shows worse performance than MRC would get in typical
                       250
                       200
                                                                                                real-world scenarios because the loss is applied on all planes
                                                                      MRC, 1 QP
                       150                                           RoCE, 1 QP                 simultaneously. If a T0-T1 link is dropping at a high rate,
                                                                   RoCE, 16 QPs
                       100                                               No loss                MRC will simply stop using it, as in Fig. 13. If a NIC-T0
                       50                                              0.1% loss
                                                                         1% loss                link is dropping at a high rate, our Clustermapper monitor
                        0
                                 4        16   64       256        1024     4096   16384        will detect it, and a denylist entry can be added to avoid the
                                               Message Size (MB)
                                                                                                broken plane, limiting the performance degradtion to just the
Figure 17: MRC and RoCE performing 64-way all-to-all, for                                       fraction of bandwidth lost by dropping one plane. Whether
varying message size and loss rates                                                             this is sufficient to allow the node to persist in a training job
                                                                                                is then a policy decision.
which generally requires each node to send to one node and                                         Fig. 17 shows mean bandwidth when performing all-to-
receive from one node simultaneously, with the goal that all                                    all for increasing message sizes. Again the solid lines are
transfers reach line rate. Any glitch will cause a bubble and                                   baseline with no loss, and the dashed lines add random loss.
hurt overall performance. Second, we run all-to-all, which re-                                  In this case more QPs are active simultaneously, so RoCE’s
quires every node to send to and receive from multiple nodes                                    load balancing is not such an issue. Indeed, we see that QP
simultaneously. The goal is to observe load balancing and re-                                   scaling is not helping RoCE: 16 RoCE QPs per destination
transmit performance during a collective that can cause incast                                  actually perform slightly worse than one QP and performance
congestion.                                                                                     starts to drop off slightly with more than two QPs. For all
    Fig. 16 shows mean bandwidth when performing all-reduce                                     message sizes MRC outperforms RoCE, but the difference is
for increasing message sizes. For MRC we use one QP,                                            greater in the regime that is bandwidth-bound.
whereas for RoCEv2 we show the results using one QP and                                            With loss, RoCE suffers worse than MRC, as expected, but
16 QPs. The solid curve shows the baseline results with no                                      the difference is much greater at smaller message sizes. At
induced packet loss. For small message sizes, the collective                                    large message sizes and 0.1% loss, RoCE barely sees any
is latency-bound, and there is little difference between RoCE                                   degradation. This is because so many QPs are active simul-
and MRC. For larger message sizes we become increasing                                          taneously that few packets are in flight on each one. When
bandwidth-bound. RoCE with one QP suffers from ECMP                                             the transfers are large enough one QP pausing for retrans-
hash collisions and generally achieves only half the possible                                   mission is mostly masked by others being active. At small
throughput. The conventional way to improve load balancing                                      message sizes, there isn’t time to mask loss, and RoCE does
with RoCE is by QP scaling - load balancing a transfer across                                   very poorly. MRC’s SACK-based retransmission helps greatly
multiple QPs to reduce the impact of flow collisions. We find                                   here, despite this test causing loss on all planes.
that, for RoCE, QP scaling does indeed help, but we see very
little gain beyond 8 QPs (the figure shows 16). In contrast,                                    5.2.8   Collateral Damage
one MRC QP spraying across 256 paths achieves better per-
formance than 16 QPs, primarily due to doing a good job of                                      Multiple collectives performing different axes of training par-
load-balancing the network.                                                                     allelism may run simultaneously and can interfere with each
    The dashed lines show performance as we add packet loss                                     other. This can particularly be a problem with PFC, which
at 0.1% and 1% levels. We do this by adding an inline P4 [1]                                    MRC was designed to avoid. Lossless networks struggle with
program to all NICs in the cluster that randomly drops incom-                                   incast traffic patterns when the congestion spreads and can
ing packets at a prescribed rate. RoCE was not designed to be                                   affect unrelated “victim” traffic. To test this behaviour we run
resilient to packet loss and, as expected, it suffers poor perfor-                              a cross-spine 7 to 1 incast traffic pattern, and in parallel we
mance. MRC is more resilient - with large message sizes it                                      have another “victim” connection to an idle destination in the


                                                                                           11

## Page 12

400                                                                     400                                                                           400
                                                      Victim                                                                        Victim                                           Victim
                     350                                                                     350                                                                           350




 Throughput (Gb/s)                                                       Throughput (Gb/s)                                                             Throughput (Gb/s)
                     300                                                                     300                                                                           300
                     250                                                                     250                                                                           250
                     200                                                                     200                                                                           200
                     150                                                                     150                                                                           150
                     100                                                                     100                                                                           100
                      50                                                                      50                                                                            50
                                                           Cluster D                                                                      Cluster D                                                                        Cluster D
                       0                                                                       0                                                                             0
                           0   10   20   30      40   50       60   70                             0   10   20   30      40    50    60      70   80                             0     10     20   30      40    50   60     70    80
                                          Time (s)                                                                    Time (s)                                                                          Time (s)

                           (a) RoCEv2 with DCQCN, 1 QP                                         (b) RoCEv2 with DCQCN, 10 QPs                                                                  (c) MRC, 1 QP

                                         Figure 18: 7 to 1 incast with a victim flow destined to a different node in the same rack.


same rack as the incast target.                                                                                           that provide in-order per flow delivery to hosts (Drill [18],
   The testbed for this experiment is Cluster 4, a small-scale                                                            CONGA [3] and Stardust [49]; commercial offerings from
testbed with 16 servers each with one RTX6000 GPU and a                                                                   Broadcom and Cisco) - however, these are proprietary solu-
Broadcom Thor Ultra NIC. We use VRFs on Broadcom TH5                                                                      tions and require homogeneous networks.
switches to emulate a single-plane 2-tier Clos topology with                                                                 Many deployments today rely on RoCEv2 with ECMP
4 racks each with 4 servers and four spine switches. Due to                                                               routing but use application-level multipath transports, typi-
server limitations we run all links in this testbed at 400 Gb/s.                                                          cally implemented in the collective communication layer to
   With RoCE, if we do not use DCQCN and rely solely on                                                                   reduce the effects of colisions, e.g. NCCL [25] QP scaling,
PFC to manage congestion, the victim flow is pulled down to                                                               MSCCL [37], NCCLX [38], UCCL [47]. Application-level
a rate not much greater than the incast flows (see Appendix                                                               multipathing mitigates the issues but does not completely
for details). DCQCN is designed to greatly reduce PFC, and                                                                solve them, as we have shown in our evaluation.
we find it does help, but is not sufficient. With a single QP                                                                Multipath TCP (MPTCP [35]) improves utilization by
(Fig. 18a), victim-flow performance still degrades by about                                                               spreading a single connection across multiple subflows.
25%. With eight QPs (Fig. 18b), sharing is worse, but the                                                                 MPTCP and similar approaches must keep state per subflow
average impact on the victim flow is smaller; however, there                                                              however, but they can be used for any datacenter topology
are one-second intervals where the victim’s throughput is                                                                 and work particularly well with long running traffic. Google’s
100Gbps, a 75% drop from optimal. In both cases, DCQCN                                                                    Falcon [40] uses this approach to implement a multipath re-
cannot properly control the bottleneck queue and still gener-                                                             placement for RoCEv2 in the NIC.
ates some PFCs. In contrast, MRC (Fig. 18c) almost perfectly                                                                 Per-packet load balancing (or packet spraying) has been
shares the bottleneck link among the incast flows and has no                                                              proposed for Clos networks to reduce the amount of state.
impact on the victim flow.                                                                                                RPS [12], Homa [31] and NDP [20] are oblivious to path state,
   In principle DCQCN parameter tuning should reduce this                                                                 but struggle with asymmetric congestion and partial/gray fail-
issue. However, configuring DCQCN properly is very hard                                                                   ures. By keeping a small amount of state per (virtual) path,
because it is traffic pattern specific, to the point that some                                                            feedback-driven methods like MPRDMA [29], Hermes [46],
hyperscalers have disabled it in production [16]. We provide                                                              REPS [7] or Strack utilize ECN or delay signals to move
some tuning results in the Appendix that illustrate this.                                                                 traffic away from congested or failed paths.
                                                                                                                             MRC changes RoCEv2 to enable packet-level load bal-
                                                                                                                          ancing, selective retransmissions and improve reliability in
6                     Related Work                                                                                        multi-plane networks; its target deployment is best-effort (i.e.
                                                                                                                          lossy) networks that support packet trimming. To achieve this,
Load balancing effectiveness is defined by distribution gran-                                                             MRC builds upon a wide body of prior work as follows. IRN
ularity: per-flow, per subflow and per packet. Single path                                                                was one of the first approaches to add selective retransmission
transports (RoCEv2) using per-flow ECMP [24] are simple                                                                   to RoCEv2 [30], while MPRDMA added multipath opera-
but collision-prone. Solutions to improve flow placement                                                                  tion and selective retransmission as well as keeping per path
span centralized (Hedera [2] or MicroTE [5]), switch-based                                                                state [29]. These approaches still rely on lossless networks,
(Flowlet switching [42], Presto [21] and DLB [8]) and host-                                                               but it is difficult to completely avoid HoL blocking issues.
based approaches (e.g. PLB [34], Flowcut [6], and FlowBen-                                                                   MRC is similar to the Ultra Ethernet Transport, an industry-
der [27]). All these approaches often react too slowly for                                                                driven standard that replaces RoCEv2 with a brand new proto-
bursty AI traffic, and have had limited success under high                                                                col stack aiming to support both HPC and AI workloads [10].
load. Multipath operation is needed for collisions to be effi-                                                            UET has standardized packet trimming, and also targets oper-
ciently avoided. Switch-based multipathing solutions exist                                                                ation in best-effort networks.


                                                                                                                  12

## Page 13

In contrast to most existing works which use host-driven             Glover, Guru Harakere, Damian Hazen, John Huber, Richard
ECMP routing or switch spraying, MRC uses source routing               Hughes, Rita Hui, Tony Hurson, Changho Hwang, Iva Ivanov,
with SRv6 to increase robustness at scale. Filsfils et al. [14]        Vivek Jain, Riff Jiang, Anuj Kalia, Ali Kamali, Nemanja Ka-
have validated SRv6 micro-segment (uSID) based path place-             menica, Vivek Kashyap, Bhunu Kathavarayan, Ady Khalifa,
ment for single path RoCEv2.                                           Xinhao Kong, Shilpa Kothapalli, Gawaskar Kumar, Ariel Lev-
  We are not the first to propose topology co-design for AI            kovich, Binyang Li, Xin Liu, Jie Mao, Ilias Marinos, Charlie
network (see [17] for an overview of this space). Alibaba’s            Mbariky, Scott McDaniel, John Mead, Sharad Mehrotra, Luke
HPN [33] uses a dual-ToR, rail optimized networks, connect-            Melton, Yan Mo, Scott Moe, Malek Musleh, Nikhil Nanal,
ing up to 15K GPUs in a two-tier design. Wang et al. [43]              Suresh Nedunchezhian, Duc Phong Nguyen, Lisa Nguyen,
propose using a rail-only approach to have a single tier of            Wael Noureddine, Vlad Olteanu, Shane O’Neil, Shahar Oren,
switches. However, we are among the first to design and de-            Kumaresh Perumal, Jonas Pfefferle, Rajesh Pukhraj Jain,
ploy a multi-plane network to reach 100K+ GPUs with two                Catalin Puscoci, Melur Raghuraman, Mahdi Ramezani, David
switch tiers.                                                          Riddoch, Uday Ruddarraju, Kathryn Russell, Neelabh Sahay,
  Experiences from multiple hyperscalers have highlighted              Lorenzo Saino, Rafael Salas, Siva Santosh Pyla, Emnaual
the negative effect of failures on training jobs [13, 33]. Our         Scaria, Brent Schartung, Karen Schramm, Hemal Shah, Gilad
multi-plane, static-routed SRv6 approach directly targets be-          Shainer, Sanjay Shanbhogue, Rohit Sharma, Eden Shimoni
ing able to ride out network failures.                                 Delna Sholapurwalla, Pradeep Sindhu, Prince Sunny, Vijay
                                                                       Swaminathan, Jason Teplitz, Gaurav Thareja, Bejoy Thomas,
                                                                       Sam Truslow, Dev Upadhyay, Vamsi Vadlamuri, Srihari Veg-
7   Conclusions                                                        esna, Ram Velaga, Jijun Wang, Yossi Wortzel, Changrong Wu,
                                                                       Weijia Yuan, Reza Zamani, Jie Zhang, Yanzhao Zhang,
MRC is designed to load balance a multi-plane network by
spraying each QP across all planes and many paths in each
plane, performing fine-grain active load balancing and rout-           References
ing around failures. We implemented MRC in 800Gb/s NICs
from Nvidia, Broadcom, and AMD, and built multiple super-               [1] P4 Open Source Programming Language. https://p4.
computers that use a two-tier multi-plane topology running                  org/.
MRC in the back-end network. MRC’s ability to route around              [2] Mohammad Al-Fares, Sivasankar Radhakrishnan,
failures allowed us to disable dynamic routing; instead, we                 Barath Raghavan, Nelson Huang, and Amin Vahdat.
use SRv6 source routing with static routes in the switches.                 Hedera: Dynamic Flow Scheduling for Data Cen-
These supercomputers have been used to train OpenAI’s latest                ter Networks. In Networked Systems Design and
frontier models, and we have observed that this design allows               Implementation (NSDI). USENIX Association, 2010.
very large AI pretraining jobs to ride out network failures
that would previously have caused the job to fail, while most           [3] Mohammad Alizadeh, Tom Edsall, Sarang Dharma-
failures have minimal impact on job step time. We find that                 purikar, Ramanan Vaidyanathan, Kevin Chu, Andy Fin-
static source routing gives us very good observability and                  gerhut, Vinh The Lam, Francis Matus, Rong Pan, Navin-
reduces operational burden, while MRC’s resilience means                    dra Yadav, and George Varghese. CONGA: Distributed
that many network failures are not even urgent to repair.                   Congestion-aware Load Balancing for Datacenters. In
                                                                            Special Interest Group on Data Communication (SIG-
                                                                            COMM). ACM, 2014.
8   Acknowledgments
                                                                        [4] Tal Ben-Nun and Torsten Hoefler. Demystifying parallel
Developing and successfully deploying MRC has involved                      and distributed deep learning: An in-depth concurrency
a great many people; we would particularly like to thank                    analysis. ACM Comput. Surv., 52(4), August 2019.
the following (in alphabetical order): Rukhsana Ansari, Dra-            [5] Theophilus Benson, Ashok Anand, Aditya Akella, and
gos Argint, Cristi Baciu, Bar Becker, Omri Ben David, Shai                  Ming Zhang. Microte: fine grained traffic engineer-
Ben Haim, Paul Blakey, Jeremias Blendin, Brian Box, Greg                    ing for data centers. In Proceedings of the Seventh
Brockman, Mihai Brodschi, Evan Burness, Trevor Cai, Rory                    COnference on Emerging Networking EXperiments and
Carmichael, Miguel Castro, Peng Cheng, James Crooks, Janet                  Technologies, CoNEXT ’11, New York, NY, USA, 2011.
Cui, Valerie Cutts, Michael Dalton, Biswa Dash, Shawn                       Association for Computing Machinery.
Dashuai Zhang, Mark Debbage, Karl Deng, Weixin Deng,
Gregor Dick, Saurabh Dighe, Qixin Dong, Gili Doweck, Iulian             [6] Tommaso Bonato, Daniele De Sensi, Salvatore Di Giro-
Dracea, Peter Dunning, Yakov Dyadkin, Madan Easwaramoor-                    lamo, Abdulla Bataineh, David Hewson, Duncan
thy, Elliot Edmunds, Sally Egan , Lior Erets Kdosha, Ze                     Roweth, and Torsten Hoefler. Flowcut switching: High-
Gan, Naren Gathoo, Renaud Gaubert, Ahmad Ghalayini, Jeff                    performance adaptive routing with in-order delivery


                                                                  13

## Page 14

guarantees. IEEE Transactions on Networking, 34:1974–          [17] Alexandru M. Gherghescu, Vlad-Andrei Bădoiu,
     1987, 2026.                                                         Alexandru Agache, Mihai-Valentin Dumitru, Iuliu
                                                                         Vasilescu, Radu Mantu, and Costin Raiciu. I’ve got
 [7] Tommaso Bonato, Abdul Kabbani, Ahmad Ghalayini,                     99 problems but FLOPS ain’t one. In Proceedings of
     Michael Papamichael, Mohammad Dohadwala, Lukas                      the 23rd ACM Workshop on Hot Topics in Networks,
     Gianinazzi, Mikhail Khalilov, Elias Achermann,                      HotNets ’24, page 195–204, New York, NY, USA, 2024.
     Daniele De Sensi, and Torsten Hoefler. REPS: Recycled               Association for Computing Machinery.
     entropy packet spraying for adaptive load balancing and
     failure mitigation, 2026.                                      [18] Soudeh Ghorbani, Zibin Yang, P. Brighten Godfrey,
                                                                         Yashar Ganjali, and Amin Firoozshahian. DRILL: Mi-
 [8] Broadcom. ECMP Dynamic Load Balancing. https:                       cro load balancing for low-latency data center networks.
     //docs.broadcom.com/doc/56980-DS, 2019.                             In Proceedings of the Conference of the ACM Special In-
                                                                         terest Group on Data Communication, SIGCOMM ’17,
 [9] Weiqiang Cheng, Clarence Filsfils, Zhenbin Li, Bruno                page 225–238, New York, NY, USA, 2017. Association
     Decraene, Dezhong Cai, Daniel Voyer, Francois Clad,                 for Computing Machinery.
     Shay Zadok, Jim Guichard, Aihua Liu, Robert Raszuk,
     and Cheng Li. Compressed SRv6 Segment List Encod-              [19] Chuanxiong Guo, Lihua Yuan, Dong Xiang, Yingnong
     ing. RFC 9800, June 2025.                                           Dang, Ray Huang, Dave Maltz, Zhaoyi Liu, Vin Wang,
                                                                         Bin Pang, Hua Chen, Zhi-Wei Lin, and Varugis Kurien.
[10] Ultra Ethernet Consortium. Ultra Ethernet specification
                                                                         Pingmesh: A large-scale system for data center network
     v1.0.1, 2025.
                                                                         latency measurement and analysis. SIGCOMM Comput.
[11] Jeffrey Dean and Luiz André Barroso. The tail at scale.             Commun. Rev., 45(4):139–152, August 2015.
     Commun. ACM, 56(2):74–80, February 2013.
                                                                    [20] Mark Handley, Costin Raiciu, Alexandru Agache, An-
[12] Advait Dixit, Pawan Prokash, Charlie Y. Hu, and Ra-                 drei Voinescu, Andrew W. Moore, Gianni Antichi, and
     mona R Kompella. On the Impact of Packet Spraying in                Marcin Wójcik. Re-architecting Datacenter Networks
     Data Center Networks. In International Conference on                and Stacks for Low Latency and High Performance. In
     Computer Communications (INFOCOM). IEEE, 2013.                      Special Interest Group on Data Communication (SIG-
                                                                         COMM). ACM, 2017.
[13] Aaron Grattafiori et al. The LLaMa 3 herd of models,
     2024.                                                          [21] Keqiang He, Eric Rozner, Kanak Agarwal, Wes Felter,
                                                                         John Carter, and Aditya Akella. Presto: Edge-based
[14] Clarence Filsfils, Pablo Camarillo, Ahmed Abdelsalam,               load balancing for fast datacenter networks. In Proceed-
     Arianna Quinci, Angelo Tulumello, Andrea Mayer, Pier-               ings of the 2015 ACM Conference on Special Interest
     paolo Loreti, Lorenzo Bracciale, and Stefano Salsano.               Group on Data Communication, SIGCOMM ’15, page
     Toward deterministic path placement in AI backends:                 465–478, New York, NY, USA, 2015. Association for
     A practical SRv6-based architecture. In 21st Interna-               Computing Machinery.
     tional Conference on Network and Service Management
     (CNSM), Bologna, Italy, October 2025. IFIP.                    [22] Torsten Hoefler, Timo Schneider, and Andrew Lums-
                                                                         daine. Characterizing the influence of system noise on
[15] Clarence Filsfils, Darren Dukes, Stefano Previdi, John              large-scale applications by simulation. In Proceedings
     Leddy, Satoru Matsushima, and Daniel Voyer. Segment                 of the 2010 ACM/IEEE International Conference for
     Routing over IPv6 (SRv6) Network Programming. RFC                   High Performance Computing, Networking, Storage and
     8986, February 2021.                                                Analysis, SC ’10, page 1–11, USA, 2010. IEEE Com-
                                                                         puter Society.
[16] Adithya Gangidi, Rui Miao, Shengbao Zheng,
     Sai Jayesh Bondu, Guilherme Goes, Hany Morsy,                  [23] Torsten Hoefler, Karen Schramm, Eric Spada, Keith Un-
     Rohit Puri, Mohammad Riftadi, Ashmitha Jeevaraj                     derwood, Cedell Alexander, Bob Alverson, Paul Bot-
     Shetty, Jingyi Yang, Shuqiang Zhang, Mikel Jimenez                  torff, Adrian Caulfield, Mark Handley, Cathy Huang,
     Fernandez, Shashidhar Gandham, and Hongyi Zeng.                     Costin Raiciu, Abdul Kabbani, Eugene Opsasnick, Rong
     Rdma over ethernet for distributed training at meta                 Pan, Adee Ran, and Rip Sohan. Ultra ethernet’s design
     scale. In Proceedings of the ACM SIGCOMM 2024                       principles and architectural innovations, 2025.
     Conference, ACM SIGCOMM ’24, page 57–70, New
     York, NY, USA, 2024. Association for Computing                 [24] C. Hopps. Analysis of an Equal-Cost Multi-Path Algo-
     Machinery.                                                          rithm. RFC 2992, November 2009.


                                                               14

## Page 15

[25] Zhiyi Hu, Siyuan Shen, Tommaso Bonato, Sylvain                      for large language model training. In Proceedings of the
     Jeaugey, Cedell Alexander, Eric Spada, James Dinan,                 ACM SIGCOMM 2024 Conference, ACM SIGCOMM
     Jeff Hammond, and Torsten Hoefler. Demystifying                     ’24, page 691–706, New York, NY, USA, 2024. Associ-
     NCCL: An in-depth analysis of GPU communication                     ation for Computing Machinery.
     protocols and algorithms, 2026.
                                                                    [34] Mubashir Adnan Qureshi, Yuchung Cheng, Qianwen
[26] InfiniBand Trade Association (IBTA). The RoCE initia-               Yin, Qiaobin Fu, Gautam Kumar, Masoud Moshref, Jun-
     tive. (Accessed: May 2021).                                         hua Yan, Van Jacobson, David Wetherall, and Abdul
                                                                         Kabbani. PLB: congestion signals are simple and ef-
[27] Abdul Kabbani, Balajee Vamanan, Jahangir Hasan, and                 fective for network load balancing. In Proceedings of
     Fabien Duchene. FlowBender: Flow-level Adaptive                     the ACM SIGCOMM 2022 Conference, SIGCOMM ’22,
     Routing for Improved Latency and Throughput in Data-                page 207–218, New York, NY, USA, 2022. Association
     center Networks. In Conference on Emerging Network-                 for Computing Machinery.
     ing Experiments and Technologies (CoNEXT). ACM,
     2014.                                                          [35] Costin Raiciu, Sebastien Barre, Christopher Pluntke,
                                                                         Adam Greenhalgh, Damon Wischik, and Mark Hand-
[28] Hongqiang Liu, Yibo Zhu, Jitu Padhye, Jiaxin Cao, Sri               ley. Improving Datacenter Performance and Robustness
     Tallapragada, Nuno Lopes, Andrey Rybalchenko, Guo-                  with Multipath TCP. In Special Interest Group on Data
     han Lu, and Lihua Yuan. CrystalNet: Faithfully emulat-              Communication (SIGCOMM). ACM, 2010.
     ing large production networks. In SOSP ’17 Proceedings
     of the 26th Symposium on Operating Systems Principles,         [36] Samyam Rajbhandari, Conglong Li, Zhewei Yao, Min-
     pages 599–613. ACM, October 2017.                                   jia Zhang, Reza Yazdani Aminabadi, Ammar Ahmad
                                                                         Awan, Jeff Rasley, and Yuxiong He. DeepSpeed-MoE:
[29] Yuanwei Lu, Guo Chen, Bojie Li, Kun Tan, Yongqiang                  Advancing mixture-of-experts inference and training to
     Xiong, Peng Cheng, Jiansong Zhang, Enhong Chen, and                 power next-generation ai scale, 2022.
     Thomas Moscibroda. Multi-path transport for RDMA in
     datacenters. In 15th USENIX Symposium on Networked             [37] Aashaka Shah, Vijay Chidambaram, Meghan Cowan,
     Systems Design and Implementation (NSDI 18), pages                  Saeed Maleki, Madan Musuvathi, Todd Mytkowicz, Ja-
     357–371, Renton, WA, April 2018. USENIX Associa-                    cob Nelson, Olli Saarikivi, and Rachee Singh. TACCL:
     tion.                                                               Guiding collective algorithm synthesis using communi-
                                                                         cation sketches, 2022.
[30] Radhika Mittal, Alexander Shpiner, Aurojit Panda, Eitan
     Zahavi, Arvind Krishnamurthy, Sylvia Ratnasamy, and            [38] Min Si, Pavan Balaji, Yongzhou Chen, Ching-Hsiang
     Scott Shenker. Revisiting network support for RDMA.                 Chu, Adi Gangidi, Saif Hasan, Subodh Iyengar, Dan
     In Proceedings of the 2018 Conference of the ACM                    Johnson, Bingzhe Liu, Regina Ren, Deep Shah,
     Special Interest Group on Data Communication, SIG-                  Ashmitha Jeevaraj Shetty, Greg Steinbrecher, Yulun
     COMM ’18, page 313–326, New York, NY, USA, 2018.                    Wang, Bruce Wu, Xinfeng Xie, Jingyi Yang, Mingran
     Association for Computing Machinery.                                Yang, Kenny Yu, Minlan Yu, Cen Zhao, Wes Bland,
                                                                         Denis Boyda, Suman Gumudavelli, Prashanth Kannan,
[31] Behnam Montazeri, Yilong Li, Mohammad Alizadeh,                     Cristian Lumezanu, Rui Miao, Zhe Qu, Venkat Ramesh,
     and John Ousterhout. Homa: A Receiver-driven Low-                   Maxim Samoylov, Jan Seidel, Srikanth Sundaresan,
     latency Transport Protocol Using Network Priorities. In             Feng Tian, Qiye Tan, Shuqiang Zhang, Yimeng Zhao,
     Special Interest Group on Data Communication (SIG-                  Shengbao Zheng, Art Zhu, and Hongyi Zeng. Collective
     COMM). ACM, 2018.                                                   communication for 100k+ GPUs, 2026.
[32] Fabrizio Petrini, Darren J. Kerbyson, and Scott Pakin.         [39] Rachee Singh, Muqeet Mukhtar, Ashay Krishna, Anirud-
     The case of the missing supercomputer performance:                  dha Parkhi, Jitendra Padhye, and David Maltz. Surviv-
     Achieving optimal performance on the 8,192 processors               ing switch failures in cloud datacenters. SIGCOMM
     of ASCI Q. In Proceedings of the 2003 ACM/IEEE Con-                 Comput. Commun. Rev., 51(2):2–9, May 2021.
     ference on Supercomputing, SC ’03, page 55, New York,
     NY, USA, 2003. Association for Computing Machinery.            [40] Arjun Singhvi, Nandita Dukkipati, Prashant Chandra,
                                                                         Hassan M. G. Wassel, Naveen Kr. Sharma, Anthony
[33] Kun Qian, Yongqing Xi, Jiamin Cao, Jiaqi Gao, Yichi                 Rebello, Henry Schuh, Praveen Kumar, Behnam Mon-
     Xu, Yu Guan, Binzhang Fu, Xuemei Shi, Fangbo Zhu,                   tazeri, Neelesh Bansod, Sarin Thomas, Inho Cho, Hy-
     Rui Miao, Chao Wang, Peng Wang, Pengcheng Zhang,                    ojeong Lee Seibert, Baijun Wu, Rui Yang, Yuliang Li,
     Xianlong Zeng, Eddie Ruan, Zhiping Yao, Ennan Zhai,                 Kai Huang, Qianwen Yin, Abhishek Agarwal, Srinivas
     and Dennis Cai. Alibaba HPN: A data center network                  Vaduvatha, Weihuang Wang, Masoud Moshref, Tao Ji,


                                                               15

## Page 16

David Wetherall, and Amin Vahdat. Falcon: A reliable,           [49] Noa Zilberman, Gabi Bracha, and Golan Schzukin. Star-
     low latency hardware transport. In Proceedings of the                dust: Divide and conquer in the data center network. In
     ACM SIGCOMM 2025 Conference, SIGCOMM ’25,                            16th USENIX Symposium on Networked Systems Design
     page 248–263, New York, NY, USA, 2025. Association                   and Implementation (NSDI 19), pages 141–160, Boston,
     for Computing Machinery.                                             MA, February 2019. USENIX Association.
[41] Rip Sohan, Eric Spada, Eric Davis, Mark Handley, Idan
     Burstein, Tony Hurson, Jithin Jose, Vivek Kashyap,              Appendix
     Rong Pan, and Sayantan Sur. Multipath Reliable Con-
     nection (MRC) Specification. Specification Version 1.0,         We provide some additional results demonstrating MRC’s
     Open Compute Project, 2026.                                     robustness using Broadcom’s Thor Ultra NIC in Cluster D;
[42] Erico Vanini, Rong Pan, Mohammad Alizadeh, Parvin               this is a small 400Gb/s single-plane two-tier network. MRC
     Taheri, and Tom Edsall. Let it flow: Resilient asym-            uses SRv6, and we compare with the Thor Ultra plain RoCE
     metric load balancing with flowlet switching. In 14th           implementation running with PFC and DCQCN enabled.
     USENIX Symposium on Networked Systems Design and                   We first test the resilience of MRC on Thor Ultra to link fail-
     Implementation (NSDI 17), pages 407–420, Boston, MA,            ures. In Figure 19a NIC–T0 and T0–T1 links are all 400Gb/s,
     March 2017. USENIX Association.                                 and we show the throughput reported by IB _ WRITE _ BW as we
                                                                     progressively fail three of the four T0–T1 links. In this case
[43] Weiyang Wang, Manya Ghobadi, Kayvon Shakeri, Ying               there is sufficient capacity on the remaining T0–T1 link and,
     Zhang, and Naader Hasani. Rail-only: A low-cost                 as in Figure 9d, MRC on Thor Ultra is able to quickly recover
     high-performance network for training LLMs with tril-           from failed links with no discernible impact for end-to-end
     lion parameters. In 2024 IEEE Symposium on High-                throughput.
     Performance Interconnects (HOTI), pages 1–10, 2024.
                                                                        In our next experiments we reduce the speed of the T0–T1
[44] Zijie Yan, Hongxiao Bai, Xin Yao, Dennis Liu, Tong Liu,         links to just 100 Gb/s, so that as links fail a bandwidth bottle-
     Hongbin Liu, Pingtian Li, Evan Wu, Shiqing Fan, Li Tao,         neck is created. Figure 19b shows the effect of sequentially
     et al. Scalable training of mixture-of-experts models           disabling three of four links and then adding them back. This
     with Megatron Core. arXiv preprint arXiv:2603.07685,            experiment differs from that Figure 9a in that the failures are
     2026.                                                           not the directly attached NIC links. MRC is able to fail onto
                                                                     the remaining path while giving throughput that tracks the
[45] Zuoning Yin, Matthew Caesar, and Yuanyuan Zhou. To-             remaining available capacity. Figure 19c shows a variation of
     wards understanding bugs in open source router soft-            the same experiment where we drop two links at once, and
     ware. SIGCOMM Comput. Commun. Rev., 40(3):34–40,                then bring them back; the results confirm that MRC can track
     June 2010.                                                      the available capacity closely.
[46] Hong Zhang, Junxue Zhang, Wei Bai, Kai Chen, and                Load balancing micro-benchmarks. MRC’s spraying and
     Mosharaf Chowdhury. Resilient datacenter load balanc-           active load balancing is designed to eliminate congestion
     ing in the wild. In Proceedings of the Conference of the        caused by flow collisions. We present some results using
     ACM Special Interest Group on Data Communication,               RoCEv2 that illustrate the nature of this problem.
     SIGCOMM ’17, page 253–266, New York, NY, USA,                      We have two racks (8 hosts) send data to the other two
     2017. Association for Computing Machinery.                      racks, in a one-to-one pattern using ib_write_bw that fully
                                                                     loads the T0 uplinks. When using a single QP per transfer
[47] Yang Zhou, Zhongjie Chen, Ziming Mao, ChonLam
                                                                     with RoCEv2, some flows get line rate, but some suffer from
     Lao, Shuo Yang, Pravein Govindan Kannan, Jiaqi Gao,
                                                                     flow collisions and achieve only a half or a third of line rate;
     Yilong Zhao, Yongji Wu, Kaichao You, Fengyuan Ren,
                                                                     the outcome is the same when using DCQCN [48] or PFC
     Zhiying Xu, Costin Raiciu, and Ion Stoica. UCCL-
                                                                     alone and the number of collisions varies between runs. See
     Tran: An extensible software transport layer for machine
                                                                     Figure 20a for a run with PFC but no DCQCN. In contrast, in
     learning workloads. USENIX OSDI, 2026.
                                                                     this same scenario, MRC using a single QP is able to achieve
[48] Yibo Zhu, Haggai Eran, Daniel Firestone, Chuanxiong             390 Gbps for all flows (not shown).
     Guo, Marina Lipshteyn, Yehonatan Liron, Jitendra Pad-              When we use 8QPs per transfer, it matters whether we use
     hye, Shachar Raindel, Mohamad Haj Yahia, and Ming               PFC alone or DCQCN with PFC, as shown in Figures 20b
     Zhang. Congestion control for large-scale RDMA de-              and 20c. When only PFC is used, having multiple QPs only
     ployments. In Proceedings of the 2015 ACM Conference            marginally helps: the QPs experiencing most congestion will
     on Special Interest Group on Data Communication, SIG-           cause the sending NIC to be throttled by PFC, which will in
     COMM ’15, page 523–536, New York, NY, USA, 2015.                turn slow down all other QPs from the same host. DCQCN
     Association for Computing Machinery.                            avoids this phenomenon by reducing the sending rate based


                                                                16

## Page 17

400                                                                                                                    400                                                                                                               400
                              350                                                                                                                    350                                                                                                               350




Throughput (Gbps)                                                                                                                Throughput (Gbps)                                                                                                 Throughput (Gbps)
                              300                                                                                                                    300                                                                                                               300
                              250                                                                                                                    250                                                                                                               250
                              200                                                                                                                    200                                                                                                               200
                              150                                                                                                                    150                                                                                                               150
                              100                                                                                                                    100                                                                                                               100
                              50                                                                                                                      50                                                                                                                   50
                               0                                                                                                                          0                                                                                                                0
                                    0       5        10    15    20    25     30   35    40        45                                                         0        20         40        60       80         100     120                                                     0        5    10   15      20 25 30        35   40   45    50
                                                                 Time (s)                                                                                                                Time (s)                                                                                                            Time (s)

(a) Throughput while sequentially remov-                                                                                     (b) Sequentially removing and then adding                                                                             (c) Sequentially removing and then adding
ing three out of four 400Gb/s T0-T1 links                                                                                    three of four 100Gb/s T0-T1 links                                                                                     three of four 100Gb/s T0-T1 links.

                                                                Figure 19: ib_write_bw performance between two servers in different racks during failures.

                               400                                                                                                              400                                                                                               400
                               350                                                                                                              350                                                                                               350




          Throughput (Gbps)                                                                                  Throughput (Gbps)                                                                                                Throughput (Gbps)
                               300                                                                                                              300                                                                                               300
                               250                                                                                                              250                                                                                               250
                               200                                                                                                              200                                                                                               200
                               150                                                                                                              150                                                                                               150
                               100                                                                                                              100                                                                                               100
                                50                                                                                                                   50                                                                                           50
                                    0                                                                                                                0                                                                                                   0
                                        0       10        20    30      40    50    60        70        80                                                0       10         20         30      40    50           60    70                                            0        10           20    30      40    50     60      70    80
                                                                     Time (s)                                                                                                            Time (s)                                                                                                       Time (s)

                                            (a) RoCEv2 with PFC, 1QP                                                                                          (b) RoCEv2 with PFC, 8QPs                                                                                (c) RoCEv2 with DCQCN, 8QPs

                                                Figure 20: Permutation throughput when servers from two racks source flows to servers in other two racks.

                               400                                                                                                              400                                                                                               400
                                                                                   Victim                                                                                                                 Victim                                                                                                      Victim
                               350                                                                                                              350                                                                                               350




          Throughput (Gbps)                                                                                  Throughput (Gbps)                                                                                                Throughput (Gbps)
                               300                                                                                                              300                                                                                               300
                               250                                                                                                              250                                                                                               250
                               200                                                                                                              200                                                                                               200
                               150                                                                                                              150                                                                                               150
                               100                                                                                                              100                                                                                               100
                                50                                                                                                                   50                                                                                           50
                                    0                                                                                                                0                                                                                                   0
                                        0       10         20        30      40    50       60          70                                                0       10        20     30      40    50        60      70    80                                            0            10        20        30      40    50        60    70
                                                                      Time (s)                                                                                                          Time (s)                                                                                                         Time (s)

                                                          (a) MRC, 8QPs                                                                                   (b) RoCEv2 with PFC only, 1QP                                                                           (c) RoCEv2 with PFC only, 8QPs

                                                                                   Figure 21: 7 to 1 incast with a victim flow destined to the same rack.




                                        (a) Default DCQCN parameters                                                                                      (b) More aggressive CC profile                                                                               (c) Most aggressive CC profile

                                                                Figure 22: DCQCN leaf-host queue dynamics in a 15:1 incast where flows arrive 5s apart.


                                                                                                                                                                                       17

## Page 18

on ECN signals [48]. Again, for MRC the throughput is line
rate also with 8QPs.
Collateral damage of incast. Lossless networks struggle with
incast traffic patterns when the congestion spreads and can
affect unrelated “victim” traffic as discussed in Section 5.2.8.
Here we present some additional results for the same cross-
spine 7 to 1 incast traffic pattern run in parallel to a “victim”
connection when using RoCEv2 with PFC only, and when
using MRC with 8QPs. Results for RoCEv2 with DCQCN
and MRC with 1QP have been presented in Figures 18a, 18b
and 18c.
    We show the results in Figures 21a, 21b and 21c. With PFC
alone the effect on the victim flow is dire, with the victim
flow only achieving 30 to 100Gbps depending on ECMP
path choice and fairness. MRC with 8QPs behaves exactly
the same as with 1QP, perfectly sharing the bottleneck link
among the incast flows and has no impact on the victim flow.
    In principle DCQCN parameter tuning should fix this issue.
However, configuring DCQCN properly is very hard because
it is traffic pattern specific.
    To show why this is the case, we show the TOR queue size
to the destination during a 15-to-one incast where flows arrive
sequentially every 5s. We tested three different DCQCN pro-
files recommended to customers: the default one (Fig. 22a), a
more aggressive CC profile (Fig. 22b) and a most aggressive
one (Fig. 22c). In the default case, the queue controlled with a
small number of flows (less than 10) and then it goes into PFC
mode, but the bottleneck throughput is line-rate. In the more
aggressive profile the queue is controlled (with some wild dy-
namic range) but the queue is sometimes empty and this leads
to around 10% loss in bottleneck throughput. Finally, with the
most aggressive setting, the queue usage spikes are similar
but average utilization is lower, and the total throughput is
20% slower than line-rate.




                                                                    18
