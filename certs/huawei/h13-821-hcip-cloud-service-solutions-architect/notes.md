# H13-821 HCIP-Cloud Service Solutions Architect (V3.5)

Status: passed (Nov 2026). Visual page: index.html in this folder.

From knowing services to **designing with them**: plan compute, network, storage, databases and security for a business; then containers, cloud native apps, O&M and new tech. Questions ask which service or design fits a requirement, and where two similar services differ.

## Architecture design principles

Five principles shape every design. The e-commerce case shows them in action.

### Five design principles

- **Security**: Secure workloads; shared responsibility
- **Availability**: Uninterrupted workloads: backup, HA, DR
- **Performance**: Good user experience: right resources, tuning
- **Scalability**: Easy upgrades: horizontal and vertical scaling
- **Cost control**: Lower spend: right specs, billing modes, budgets

### HA and DR by distance

1. **Local HA**: within one data center or AZ
2. **Intra-city HA and DR, ≤ 100 km**: active-active data centers, active-standby DR
3. **Remote DR, > 300 km**: geo-redundant 3-DC (two cities, three data centers), active-standby remote DR

### Drivers for cloud migration

- **Technological innovation**: AI, big data, cloud native
- **Business requirements**: Agility, elasticity, global reach
- **Government incentives**: Policies that reward cloud adoption

### E-commerce on Huawei Cloud

**Users** (DNS, CDN for static content) → **WAF + Anti-DDoS** (block attacks) → **ELB** (spread traffic across AZs) → **ECS in AS group** (scale for promotions) → **DCS + RDS/TaurusDB** (cache and database) → **OBS + CBR** (images and backups)

### Deeper detail

**Cost control**

- Pick the right flavor and billing mode: yearly/monthly for steady load, pay-per-use for bursts, spot for interruptible work.
- Budgets, transaction bills, usage bills and cost analysis; finance and engineering decide together.

**Performance design**

- Set targets (latency, QPS, IOPS), pick matching resources (e.g. ultra-high I/O disks, memory-optimized ECS), then optimize: caching, CDN, read/write splitting.

## Compute service planning

Read a flavor name, pick the ECS family, and know when to use DeH, BMS, Flexus or AS.

### Reading an ECS flavor: s6.2xlarge.4

**s6** (s = general computing, 6th generation (c = computing-plus, m = memory-optimized; k prefix = Kunpeng)) → **2xlarge** (2 × 4 = 8 vCPUs (small/medium = 1, large = 2, xlarge = 4)) → **.4** (memory : vCPU = 4 → 32 GiB)

### ECS families

| Family | Examples | Use |
|---|---|---|
| General computing-basic | T6 | Low baseline, occasional bursts |
| General computing | S6, S7 | Web, light databases, cache |
| General computing-plus | C6, C7, C9 | Heavy enterprise apps, e-commerce, games, finance |
| Memory-optimized | M6, M7, M9 | MPP warehouses, Hadoop, in-memory |
| Large-memory | E3, E7 | SAP HANA, huge in-memory DBs |
| Disk-intensive | D3, D6, D7 | Distributed file systems, big data |
| Ultra-high I/O | I3, I7, Ir7 | High-performance relational and NoSQL |
| GPU / AI / FPGA | P2v, G6, Ai1s, Fp1 | Training, inference, graphics |

### Which server type?

- Physical server, no virtualization, own images → **BMS**
- Physical host that runs your ECSs, BYOL, see sockets and cores → **DeH**
- SME website with packages and fixed EIP → **FlexusL**
- Flexible specs, x86 or Arm, lower cost than ECS → **FlexusX**
- Hardware offload, zero compute loss → **QingTian ECS**
- Cloud desktops → **Workspace**
- Huawei’s own Linux OS for cloud → **HCE (Huawei Cloud EulerOS)**

### Deeper detail

**QingTian**

- Hardware–software architecture: host + QingTian cards over PCIe, two isolated security domains.
- Zero resource reservation, zero compute loss, zero jitter, strong isolation; supports VMs, BMS and containers.

**IMS**

- Default formats: ZVHD (zlib) and ZVHD2 (zstd, lazy loading); also QCOW2, VMDK, VHD, RAW and others for import and export.
- Lifecycle: create, share, replicate, export, delete.
- Scenarios: share images across accounts, batch deployment.

**Auto Scaling**

- **Lifecycle hooks** pause an instance while scaling so you can run scripts (install software, drain connections).
- Policies: alarm, scheduled, periodic; cooldown avoids flapping.

**DeH vs BMS**

- DeH: virtualization provided; ECS images and ECS flavors on your own host.
- BMS: no virtualization; BMS images; use the whole server or install your own hypervisor.

## Networking service planning

Plan CIDRs first, then protect, connect and expose.

### Planning order

**VPC** (one per system or environment; non-overlapping CIDRs if they’ll connect) → **Subnets** (by tier and AZ; leave room) → **Route tables** (default + custom) → **Security groups + ACLs** (least privilege) → **Connectivity** (peering, VPCEP, ER, VPN, DC, CC) → **Exposure** (EIP, ELB, NAT, DNS)

### Which connection?

- Two VPCs in one region, full access → **VPC peering**
- Expose one service to another VPC, even with overlapping CIDRs → **VPC Endpoint (VPCEP)**
- Hub for many VPCs and on-premises, BGP routing → **Enterprise Router**
- VPCs across regions, global private network → **Cloud Connect**
- Encrypted over the internet, quick → **VPN (S2C or P2C)**
- Private line, stable and low latency → **Direct Connect**
- Bind a public IP in any region → **Global EIP**
- Private servers out to internet → **Public NAT: SNAT**
- Talk to on-premises with overlapping CIDRs → **Private NAT**

### VPC peering vs VPC endpoint

|  | VPC peering | VPC endpoint |
|---|---|---|
| What is reachable | All resources in the VPC | Only the endpoint service (ECS or ELB) |
| Overlapping CIDRs | Not supported | Supported |
| Direction | Both ways | Endpoint → service only |
| Routes | You configure | System configures |

### Dedicated vs shared ELB

|  | Dedicated | Shared |
|---|---|---|
| Resources | Dedicated; choose specs | Shared cluster |
| Performance | Up to 20 million concurrent connections per AZ, multiplied by AZs | Guaranteed: 50,000 concurrent, 5,000 new/s, 5,000 QPS |
| Protocols | TCP, UDP, HTTP/HTTPS, TLS, QUIC, HTTP/2, gRPC, WebSocket | TCP, UDP, HTTP/HTTPS, HTTP/2, WebSocket |

### Deeper detail

**ELB algorithms**

- **Weighted round robin**: short connections like HTTP.
- **Weighted least connections**: long connections like databases.
- **Source IP hash**: keep a client on one server.
- **Connection ID**: QUIC, dedicated only. Weights 0–100.

**Security groups vs network ACLs**

- Security group: instance level, mandatory, 3-tuple; earlier-associated group wins, then priority; deny beats allow at equal priority.
- Network ACL: subnet level, optional, one per subnet, 5-tuple, rule number order.

**VPN**

- S2C: VPN gateway + customer gateway + connection; deploy two connections for HA.
- P2C: individual clients (laptops) into the VPC.

**Direct Connect**

- **Standard connection**: exclusive port; create on the console; multiple locations for redundancy.
- **Hosted connection**: shared port from a partner carrier.

**DNS**

- Public zones (internet), private zones (inside VPCs), reverse resolution; intelligent resolution by line.

## Storage service planning

Match the data to block, object or file; then protect it with backup or DR.

### Which storage?

- System and database disk → **EVS**
- Massive unstructured data, static website, data lake → **OBS**
- Big data on OBS with file semantics → **OBS parallel file system**
- Shared files, many small files, AI training, EDA → **SFS Turbo**
- Physically isolated storage pool for one tenant → **DSS**
- Backup of servers, disks, SFS Turbo, desktops, databases → **CBR**
- Server DR across AZs or regions, RPO in seconds → **BRS**
- Speed up downloads of OBS content → **CDN**

### OBS classes in detail

|  | Standard | Infrequent Access | Archive | Deep Archive |
|---|---|---|---|---|
| Access | Frequent | About monthly | Months to a year | Hardly ever |
| Availability (single AZ) | 99.99% | 99% | 99% | 99% |
| Multi-AZ | 99.995% availability | 99.5% | Not supported | Not supported |
| Min. storage | None | 30 days | 90 days | 180 days |
| Image processing | Yes | Yes | No | No |

### Backup vs DR

|  | Backup (CBR) | DR (BRS) |
|---|---|---|
| Protects against | Mistakes, viruses, software faults | Site disasters: fire, earthquake |
| Focus | Restore data to points in time | Service continuity |
| Frequency | Up to 24 backups a day | Continuous replication, RPO seconds |
| Recovery | Hours | Minutes (RTO < 30 min) |

### Deeper detail

**EVS**

- Disk modes: VBD (default) and SCSI (needed for clusters with SCSI reservations).
- Capacity expansion online; snapshots for rollback; three replicas; KMS encryption.

**OBS**

- Lifecycle rules move objects to colder classes or delete them.
- Versioning, static website hosting, cross-region replication, bucket policies and ACLs.
- Changing a bucket’s default class doesn’t change existing objects.

**RPO and RTO**

- **RPO** = how much data you can lose, measured in time.
- **RTO** = how long services can be down.
- Full backup first, then incremental.

**DSS**

- Dedicated, physically isolated pools; 99.9999999% durability.
- High I/O and ultra-high I/O pools; works with ECS, BMS and DCC.

## Database service planning

Start with RDS; move to TaurusDB or GaussDB as scale grows; pick NoSQL by data model.

### Upgrade path for relational workloads

1. **RDS primary/standby**: small and medium systems
2. **RDS read replicas + read/write splitting**: heavy reads
3. **TaurusDB**: MySQL-compatible, compute–storage split, 15 read replicas
4. **GaussDB distributed**: massive data, high-concurrency writes, core systems

### Which database?

- MySQL, PostgreSQL, SQL Server or MariaDB managed → **RDS**
- MySQL-compatible, no sharding, RPO 0 failover → **TaurusDB**
- Distributed, finance-grade, Huawei’s own → **GaussDB**
- MongoDB-compatible documents → **DDS**
- Redis, Cassandra, MongoDB, InfluxDB APIs on decoupled storage → **GeminiDB**
- In-memory Redis cache → **DCS**
- Online migration and real-time sync → **DRS**
- Convert heterogeneous schemas and SQL (e.g. Oracle) → **UGO**
- Manage databases from a web console → **DAS**

### TaurusDB layers

**SQL parsing layer** (MySQL 8.0 compatible; 1 primary + read replicas) → **Storage abstraction layer (SAL)** (turns table operations into distributed storage) → **DFV storage** (shared, strongly consistent, three copies)

### Deeper detail

**RDS highlights**

- Cross-AZ HA with automatic failover; read replicas; Database Proxy for read/write splitting by weight.
- Automated backups and PITR; storage and specification autoscaling.
- FlexusRDS for small, simple workloads.

**TaurusDB**

- Up to 15 read replicas; adding nodes scales nearly linearly.
- Operator pushdown (NDP) and parallel query speed analytics.
- Primary fails → replica promoted with RPO 0.

**GaussDB**

- Distributed (CN + DN, scale out) or centralized (primary/standby); x86 and Arm; Basic and Enterprise editions.

**NoSQL**

- DDS: cluster, replica set and single node; cross-AZ DR.
- GeminiDB: multi-model NoSQL, decoupled storage and compute; used in gaming and energy.
- DCS: single-node, master/standby, cluster, read/write splitting; Redis 4–7.

## Cloud security planning

Five layers of protection, each with its own services.

### Five aspects of cloud security

| Layer | Services |
|---|---|
| Workload security | HSS (hosts, containers, web tamper protection), CBH (bastion) |
| Network security | Security groups, ACLs, CFW, Anti-DDoS (AAD), EdgeSec |
| Application security | WAF, MAF (model application firewall) |
| Data security | DEW (KMS, CSMS, KPS, Dedicated HSM), DBSS, CCM, DSC |
| Security management | IAM, agencies, Landing Zone, SecMaster |

### Which security service?

- Single entry for O&M: SSO, MFA, session audit → **CBH**
- Protect internet border and VPC-to-VPC traffic → **CFW**
- Protect websites (reverse proxy) → **WAF**
- Protect AI model apps from prompt attacks → **MAF**
- Free DDoS protection for EIPs → **CNAD Basic**
- Up to 1 Tbit/s DDoS scrubbing → **Advanced Anti-DDoS**
- Audit and encrypt databases, O&M of DB access → **DBSS**
- SSL certificates → **CCM**
- Classify and protect sensitive data → **DSC**
- Unified security operations (was Situation Awareness) → **SecMaster**
- Multi-account governance blueprint → **Landing Zone**

### WAF vs CFW

|  | WAF | CFW |
|---|---|---|
| Protects | Web services (domains, IPs) | EIPs and VPC borders |
| How | Reverse proxy filtering HTTP(S) | All traffic: internet border, cross-VPC, NAT |
| Stops | SQL injection, XSS, CC, bots | Intrusions, unauthorized outbound |

### Deeper detail

**Anti-DDoS editions**

- **CNAD Basic**: free, protects Huawei Cloud EIPs (≤ 5 Gbit/s in Chinese mainland; less elsewhere).
- **CNAD Advanced**: paid, 20 Gbit/s to 1 Tbit/s for EIPs.
- **Advanced Anti-DDoS**: DNS or IP access, any internet-facing asset, up to 1 Tbit/s.
- When traffic exceeds the limit, the IP enters a **black hole** (blocked for a period).

**Landing Zone**

- Multi-account structure: isolate faults and security risks, separate finances, avoid single-account quotas.
- Unified management of users, finances, resources, network and compliance.

**DEW**

- KMS: keys (envelope encryption). CSMS: secrets with rotation. KPS: SSH key pairs. Dedicated HSM: your own crypto hardware.

## Containers and Kubernetes

Containers share the host kernel. Kubernetes keeps the desired number of pods running.

### VM vs container

|  | Virtual machine | Container |
|---|---|---|
| Isolation | Strong: own OS | Weaker: shares host kernel |
| Start-up | Minutes | Seconds |
| Density and overhead | Low density, high overhead | High density, light |
| Fits | Mixed OS, strict isolation | Microservices, DevOps |

### Which Kubernetes object?

- Stateless app, rolling updates → **Deployment (manages ReplicaSets)**
- Database pods needing stable names and own storage → **StatefulSet + PVC**
- One pod on every node (log agent, kube-proxy) → **DaemonSet**
- Run to completion / on a schedule → **Job / CronJob**
- Config and passwords → **ConfigMap / Secret**
- Stable access to changing pods → **Service**
- HTTP routing by host and path → **Ingress**
- Pod-to-pod firewall rules → **NetworkPolicy**
- Scale pods / scale nodes → **HPA / Cluster Autoscaler**

### Storage objects

**StorageClass** (how to create storage) → **PersistentVolumeClaim** (the pod’s request) → **PersistentVolume** (the actual storage)

### Deeper detail

**Key ideas**

- Namespaces and cgroups give container isolation and limits; images are layered.
- Kata Containers: lightweight VMs for stronger isolation.
- Pod: smallest deployable unit; evicted when node resources run out.

**Health probes**

- **Liveness**: restart if broken. **Readiness**: only send traffic when ready. **Startup**: slow-starting apps.

**Architecture**

- Control plane: API server, scheduler, controller manager, etcd.
- Nodes: kubelet, kube-proxy, container runtime.

## Cloud native services

CCE for managed Kubernetes, CCI and FunctionGraph for serverless.

### Which cloud native service?

- Managed Kubernetes clusters you control → **CCE Standard / Turbo**
- Serverless Kubernetes, no node management → **CCE Autopilot**
- Run containers with no cluster at all, per-second billing → **CCI**
- Burst CCE workloads into serverless pods → **CCE → CCI scheduling**
- Serverless app hosting for web and microservices → **CAE**
- Event-driven functions → **FunctionGraph**
- Private image registry → **SWR**
- Manage clusters across clouds and on-premises → **UCS**

### Kubernetes Service types on CCE

| Type | Reach from | Typical use |
|---|---|---|
| ClusterIP | Inside the cluster (default) | Frontend pod → backend DB |
| NodePort | Node IP : static port | Testing, low volume |
| LoadBalancer | ELB in front of NodePort | Production web apps, L4 and L7 |
| DNAT | NAT gateway shares an EIP across nodes | More reliable than one node’s EIP |

### CCE auto scaling

- **Workload scaling**: HPA (metrics), CronHPA (schedule), more pods
- **Node scaling**: CCE Cluster Autoscaler adds ECS or CCI capacity when pods can’t be scheduled

### Deeper detail

**Cloud Native 2.0**

- Moving from “on cloud” to “in cloud”: apps built natively, with distributed cloud, AI and data.

**CCE networking**

- Container network models: container tunnel network, VPC network, Cloud Native Network 2.0 (pods get VPC IPs).
- Ingress via ELB (LoadBalancer Ingress Controller) or NGINX Ingress Controller.

**Serverless**

- No servers to manage, pay per use, scale to zero.
- CCI: high security (Kata-style isolation), fast scaling, O&M free.

## Cloud native application architecture

From monolith to microservices, then the services that run, govern, connect and ship them.

### Architecture evolution

**Monolithic** (one deployable; simple, hard to scale) → **SOA / ESB** (services over a bus) → **Microservices** (small, independent services) → **Service mesh** (sidecars handle traffic, security, observability)

### Which service?

- Deploy and govern microservice apps (CI/CD, dark launch) → **ServiceStage**
- Istio-based service mesh, grayscale release → **ASM**
- Microservice registry and config center → **CSE**
- Managed Kafka, RabbitMQ or RocketMQ → **DMS**
- Publish and manage APIs → **APIG**
- DevOps from requirements to deployment → **CodeArts**

### Kafka vs RabbitMQ vs RocketMQ (DMS)

| Feature | Kafka | RabbitMQ | RocketMQ |
|---|---|---|---|
| Priority queue | No | Yes | No |
| Delayed queue | No | Partly | Yes |
| Dead letter queue | No | Yes | Yes |
| Message retry | No | Partly | Yes |
| Consumption | Pull | Pull and push | Pull and push |
| Best at | Throughput: logs, streams, big data | Flexible routing, priorities | Transactions, e-commerce and finance |

### Deeper detail

**Release strategies**

- **Grayscale (canary)**: send a slice of traffic to the new version by weight or header.
- **Blue-green**: run both, switch all traffic at once.
- Dark launch in ServiceStage; grayscale policies in ASM.

**CodeArts**

- Req (planning), Repo (Git), Check (code quality), Build, Artifact, Deploy, TestPlan, PerfTest.

**Frameworks**

- Spring Cloud, Dubbo, ServiceComb (Java microservice frameworks); Istio for service mesh.

## Cloud O&M planning

Monitor resources, logs, applications and traces, then automate the fix.

### Which O&M service?

- Resource metrics and alarms → **Cloud Eye**
- Log collection, structuring, search, alerts → **LTS**
- Full-stack app and container monitoring, Prometheus, CMDB → **AOM**
- Call chains, topology, Apdex, find the slow method → **APM**
- Automated O&M: batch operations, patching, fault management → **COC**
- Who did what → **CTS**

### Monitor, then locate

**AOM finds the symptom** (alarm on a metric) → **APM traces the request** (which service and method) → **LTS shows the log** (the error) → **COC fixes at scale** (scripts, runbooks)

### Open-source O&M tools

- **Ansible**: Agentless automation
- **Zabbix**: Classic monitoring
- **Elastic Stack**: Logs: Elasticsearch, Logstash, Kibana
- **SkyWalking**: Tracing (APM)
- **Prometheus**: Metrics, pull model
- **Grafana**: Dashboards

### Deeper detail

**APM**

- Agents collect traces without code changes; application topology.
- **Apdex** 0–1 with threshold T: satisfied ≤ T, tolerating ≤ 4T, frustrated > 4T.

**AOM**

- UniAgent installs collectors; CMDB of applications and resources; Container Insight; managed Prometheus.

## AI, big data, IoT and integration

AI, big data, IoT and integration services you should place in a solution.

### Which service?

- Develop, train and deploy AI (Notebook, Workflow, AI Gallery) → **ModelArts**
- Huawei’s industry large models → **Pangu models**
- Hadoop, Spark, Flink, HBase clusters → **MRS**
- Cloud data warehouse (GaussDB-based) → **DWS**
- Serverless Spark and Flink SQL → **DLI**
- Data integration, development, governance, catalog → **DataArts Studio**
- Connect and manage IoT devices → **IoTDA**
- Integrate apps, data, APIs and devices → **ROMA Connect**
- Video meetings → **Huawei Cloud Meeting**
- Software marketplace → **KooGallery**

### ROMA Connect parts

- **FDI**: Data integration
- **APIC**: API connect
- **MQS**: Message queue
- **LINK**: Device integration

### Deeper detail

**Big data roles**

- MRS: open-source big data clusters, storage–compute decoupling with OBS.
- DWS: MPP warehouse for analytics and real-time import.
- DLI: serverless; pay per query.

## Flashcards

- **s6.2xlarge.4**: 8 vCPUs, 32 GiB, general computing, 6th gen.
- **k prefix in a flavor**: Kunpeng (Arm).
- **Intra-city vs remote DR distance**: ≤ 100 km vs > 300 km.
- **VPC endpoint and overlapping CIDRs**: Works; peering doesn’t.
- **Dedicated ELB max connections**: 20 million per AZ.
- **Shared ELB guarantee**: 50,000 concurrent, 5,000 new/s.
- **OBS Standard multi-AZ availability**: 99.995%.
- **BRS RPO / RTO**: Seconds / under 30 minutes.
- **CBR max backups a day**: 24.
- **TaurusDB read replicas**: Up to 15; RPO 0 failover.
- **UGO**: Converts heterogeneous schemas and SQL.
- **DRS**: Online migration and real-time sync.
- **GeminiDB**: Multi-model NoSQL: Redis, Cassandra, MongoDB, InfluxDB APIs.
- **CBH**: Bastion host: SSO, MFA, session audit.
- **CFW vs WAF**: Borders and VPCs vs websites.
- **SecMaster**: Was Situation Awareness.
- **Black hole**: IP blocked when attack exceeds protection.
- **StatefulSet**: Stable IDs and own PVC per pod.
- **DaemonSet**: One pod per node.
- **HPA vs CA**: Pods vs nodes.
- **ClusterIP**: Default; inside cluster only.
- **CCI**: Serverless containers, no cluster.
- **ASM**: Istio service mesh.
- **Apdex**: User satisfaction score in APM.
- **ROMA FDI**: Data integration.

## Confused pairs

- **VPC peering** (all resources, no overlap) vs **VPC endpoint** (one service, overlap OK)
- **Enterprise Router** (hub in a region) vs **Cloud Connect** (across regions)
- **Standard DC connection** (exclusive port) vs **Hosted DC connection** (shared partner port)
- **CBR** (backup: data points in time) vs **BRS** (DR: service continuity)
- **DeH** (virtualized dedicated host) vs **BMS** (bare metal, no hypervisor)
- **TaurusDB** (MySQL-compatible, shared storage) vs **GaussDB** (distributed, Huawei engine)
- **UGO** (schema and SQL conversion) vs **DRS** (data migration and sync)
- **WAF** (web apps) vs **CFW** (network borders)
- **CNAD** (Huawei Cloud EIPs) vs **Advanced Anti-DDoS** (any internet asset)
- **Deployment** (stateless) vs **StatefulSet** (stateful with own storage)
- **NodePort** (node IP:port) vs **LoadBalancer** (ELB entry)
- **CCE Autopilot** (serverless cluster) vs **CCI** (no cluster at all)
- **Grayscale** (gradual by weight) vs **Blue-green** (switch all at once)
- **AOM** (what is wrong) vs **APM** (where in the code)

## Self-test

1. How many vCPUs and how much memory does c7.4xlarge.2 have?
   - Answer: **16 vCPUs, 32 GiB**. 4 × 4 = 16 vCPUs; ratio 2 → 32 GiB.
2. Two VPCs have overlapping CIDRs. One needs to call a single service in the other:
   - Answer: **VPC endpoint**. Endpoints don’t care about overlap.
3. Remote disaster recovery is usually more than:
   - Answer: **300 km**. Intra-city is ≤ 100 km.
4. Which ELB algorithm suits long database connections?
   - Answer: **Weighted least connections**. Least connections spreads persistent sessions.
5. Protect against a fire destroying the data center, RPO seconds:
   - Answer: **BRS**. DR replication, not backup.
6. MySQL app needs read scale-out to 15 replicas and RPO 0 failover without sharding:
   - Answer: **TaurusDB**. Shared DFV storage.
7. Migrate an Oracle schema to GaussDB:
   - Answer: **UGO**. UGO converts schemas and SQL; DRS moves data.
8. Which is a reverse proxy protecting websites?
   - Answer: **WAF**. CFW guards borders and VPCs.
9. Single O&M entry with MFA and session recording:
   - Answer: **CBH**. Cloud Bastion Host.
10. A distributed database where each pod needs its own disk and stable name:
   - Answer: **StatefulSet**. Uses PVCs that survive rescheduling.
11. A log agent must run once on every node:
   - Answer: **DaemonSet**. One pod per node.
12. HPA scales:
   - Answer: **Pods**. Cluster Autoscaler scales nodes.
13. Expose a production web app on CCE through a stable entry:
   - Answer: **LoadBalancer**. Backed by ELB.
14. Run containers without creating any cluster, billed per second:
   - Answer: **CCI**. Serverless containers.
15. Shift 10% of traffic to a new version first:
   - Answer: **Grayscale release**. Canary by weight.
16. Which tool finds the slow method in a call chain?
   - Answer: **APM**. Tracing and topology.
17. Which OBS class does not support multi-AZ?
   - Answer: **Archive**. Archive and Deep Archive are single-AZ.
18. Which ROMA Connect part integrates data?
   - Answer: **FDI**. APIC = APIs, MQS = messages, LINK = devices.
19. Hardware architecture giving zero compute loss for ECS:
   - Answer: **QingTian**. Offload cards with isolated security domains.
20. Serverless Spark SQL on data in OBS:
   - Answer: **DLI**. Data Lake Insight.
