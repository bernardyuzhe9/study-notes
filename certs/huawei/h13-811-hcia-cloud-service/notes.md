# H13-811 HCIA-Cloud Service (V3.5)

Status: passed (Oct 2026). Visual page: index.html in this folder.

The foundation of Huawei Cloud: what each core service is, the words it uses (region, AZ, VPC, EVS, OBS…), and how the services fit together. Questions test **what a service is and is not**, so the notes stress boundaries between similar services.

## Cloud basics and Huawei Cloud

Why enterprises move to the cloud, the service and deployment models, and how Huawei Cloud is organized.

### Service models

| Model | Provider gives you | You still manage | Huawei Cloud example |
|---|---|---|---|
| IaaS | Servers, storage, network | OS, middleware, apps, data | ECS, EVS, VPC |
| PaaS | Platform: OS, database, middleware | Your code and data | CCE, RDS, ServiceStage |
| SaaS | The finished application | Just use it | Workspace, WeLink |

### Deployment models

- **Private cloud**: One organization only; data stays in its data center
- **Public cloud**: Owned and run by a provider, shared over the internet
- **Hybrid cloud**: Public + private, seen as one cloud

### Huawei Cloud “Everything as a Service”

**Infrastructure as a Service** (one global network of compute and storage) → **Technology as a Service** (ModelArts, CodeArts, DataArts Studio, MetaStudio) → **Experience as a Service** (industry aPaaS built from Huawei’s 30 years of experience)

### Eight characteristics of cloud computing

- **Massive scale**: 
- **Homogeneity**: standardized, like power sockets
- **Virtualization**: split resources, decouple from hardware
- **Resilient computing**: elastic supply
- **Low-cost software**: 
- **Advanced security**: 
- **Geographical distribution**: 
- **Service orientation**: 

### Deeper detail

**Region and AZ**

- A **region** is a geographic area; resources in different regions can’t talk over the intranet by default. Choose by user location, latency and compliance.
- An **AZ** is one or more physical data centers with independent power and network, connected to other AZs in the region by low-latency links.
- Deploy across AZs for disaster recovery; across regions for remote DR.

**Why public cloud**

- Traditional servers often run at 10–40% utilization; the cloud lets you size to need.
- Concerns: security, performance, data ownership, reliability, consistency.
- Shared responsibility: provider secures **of** the cloud (infrastructure, platform); customer secures **in** the cloud (data, apps, identities, configurations).

## Accounts, IAM and projects

The account owns and pays. IAM users get only the permissions they are given.

### Who is who

- **Account**: Highest permissions; owns resources and pays for everything
- **IAM user**: Created by the account; has own password or access keys; cannot pay or own resources
- **User group**: Grant permissions to groups; a user in many groups gets all their permissions; default group **admin** has all permissions
- **Agency**: Trust relationship: delegate another account or a cloud service to use your resources

### Roles vs policies

|  | Roles | Policies |
|---|---|---|
| Granularity | Coarse, by job duty | Fine-grained, specific actions and conditions |
| Types | Limited service-level roles; must add dependent roles | System-defined (can’t edit) and custom (JSON or visual editor) |
| Best for | Quick broad access | Least privilege |

### IAM project vs enterprise project

|  | IAM project | Enterprise project |
|---|---|---|
| Isolation | Physical, within one region | Logical |
| Regions | One region | Can span regions |
| Move resources? | No: delete and recreate | Yes: move in and out |
| Use | Separate resources per region | Group by department or project, grant permissions, see costs |

### Deeper detail

**IAM facts**

- IAM is a **global** service; it’s free.
- **Federated identity**: create an identity provider (IdP) for SSO with your enterprise login; no Huawei Cloud users needed.
- Refined permissions: e.g. one user can manage VPCs in project B while another can only view them.
- IAM advantages: fine-grained permissions, secure access, batch authorization by group, delegation, federation.

## Compute services

ECS is the workhorse. BMS, DeH, CCE, Flexus and CPH fill special needs.

### Which compute service?

- General virtual server, flexible billing → **ECS**
- Physical server, no virtualization overhead, core databases, HPC → **BMS**
- A whole physical host for your ECSs, BYOL, compliance → **DeH (Dedicated Host)**
- Managed Kubernetes for containers → **CCE**
- Simple out-of-the-box servers for SMEs and developers → **Flexus L / Flexus X**
- Cloud phones running Android in the cloud → **CPH**
- Add or remove ECSs automatically → **Auto Scaling (AS)**
- Templates to create or migrate servers → **IMS images**

### BMS vs ECS vs physical server

|  | BMS | ECS | Physical server |
|---|---|---|---|
| Resources | Exclusive | Shared | Exclusive |
| Provisioning | Flexible, minutes | Flexible | Slow |
| Best for | Mission-critical, high performance | General workloads | Traditional services |
| Cloud features | Auto provisioning, VPC, shared storage | Same | Traditional only |

### ECS billing modes

- **Yearly/Monthly**: Prepaid; cheapest for predictable long use
- **Pay-per-use**: Postpaid by duration; flexible
- **Spot price**: Market price by supply and demand; cheaper but can be reclaimed

### Image types (IMS)

- **Public**: Standard OS images from the platform; everyone can use
- **Private**: Created by you from an ECS, external file or ISO; only you see it
- **Shared**: Someone else’s private image shared with you
- **Marketplace**: Third-party images with software preinstalled

### Auto Scaling building blocks

**AS configuration** (the template: flavor, image, disks) → **AS group** (min, expected, max instances; ELB and VPC) → **AS policy** (alarm-based, scheduled or periodic) → **Scaling action** (add or remove ECSs; can also change EIP bandwidth)

### Deeper detail

**ECS details**

- Choose region, AZ, flavor, image, disks (system + data), VPC, security group, EIP, login (password or key pair).
- Login: Windows via RDP or VNC; Linux via SSH (key pair or password) or VNC.
- **ECS group** with anti-affinity places ECSs on different hosts.
- You can change flavor (usually needs a stop), reinstall or change the OS, and reset the password.

**Images**

- Image uses: migrate servers to the cloud or between clouds, deploy a specific software environment, back up server environments.
- Common operations: create, share, replicate across regions, export to OBS.

**CCE**

- Enterprise Kubernetes, fully compatible with Kubernetes APIs and kubectl.
- Supports GPU, NPU and Arm; 3 master nodes for an HA control plane.
- Scales workloads in seconds.

## Network services

A VPC is your isolated network. Everything else connects it, protects it, or balances traffic into it.

### Inside a VPC

- **Private CIDR**: 10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16
- **Subnet**: All resources live in subnets; CIDR can’t change after creation; mask from VPC size to /28
- **Route table**: Controls where traffic goes
- **Security group**: Instance-level allow rules; default: all out, no in
- **Network ACL**: Optional subnet-level allow and deny
- **ENI / virtual IP**: Extra NICs; a VIP for active/standby HA
- **IP address group**: Reuse sets of IPs in security group rules
- **VPC peering**: Two VPCs in the **same region**

### Security group vs network ACL

|  | Security group | Network ACL |
|---|---|---|
| Protects | Instances (ECS, databases, containers) | Subnets |
| Required? | Yes | Optional |
| Rules | Allow (deny also supported) | Allow and deny |
| Matching | Priority within group | By rule number, first match |
| Filtering | 3-tuple | 5-tuple |

> **Trap:** The HCIA text says security groups have only allow rules; the HCIP comparison table says both allow and deny are supported, with deny winning at equal priority.

### Which network service?

- Public IP you can bind and unbind → **EIP**
- Spread traffic across servers, remove unhealthy ones → **ELB**
- Encrypted tunnel to your data center over the internet → **VPN**
- Private line to your data center → **Direct Connect**
- Connect VPCs in different regions → **Cloud Connect**
- Central hub for many VPCs and on-premises, BGP → **Enterprise Router**
- Many servers share one EIP to reach the internet → **NAT Gateway: SNAT**
- Expose a private server port to the internet → **NAT Gateway: DNAT**
- Domain names, public and private zones → **DNS**

### EIP line types

| Type | Routing | Availability |
|---|---|---|
| Static BGP | Manual static routes; slow to react | 99% |
| Dynamic BGP | Auto failover to the best path | 99.95% |
| Premium BGP | Best path, low latency (Chinese mainland ↔ Hong Kong) | 99.95% |

### Deeper detail

**ELB parts**

- **Load balancer** (public with EIP, or private) → **listener** (protocol and port) → **backend server group** → **health check**.
- Layer 4: TCP, UDP. Layer 7: HTTP, HTTPS.
- Algorithms: weighted round robin, weighted least connections, source IP hash, connection ID (dedicated only). Weights 0–100; weight 0 gets no traffic.
- Scenarios: heavy traffic, zero single points of failure (cross-AZ).

**VPN**

- Site-to-cloud parts: **VPN gateway**, **customer gateway**, **VPN connection** (IPsec encrypted tunnels).
- Also point-to-cloud VPN for individual clients.
- VPN is cheaper and quicker; Direct Connect gives lower latency, higher stability and security.

**NAT Gateway**

- Public NAT: SNAT and DNAT with EIPs, up to 20 Gbit/s; serves cloud and on-premises servers (via VPN/DC).
- Private NAT: share a transit private IP to reach on-premises or other VPCs; solves overlapping CIDRs.

## Storage services

EVS is a disk, OBS is a bucket of objects, SFS is a shared folder, CBR backs them up.

### EVS vs OBS vs SFS

|  | EVS (block) | OBS (object) | SFS (file) |
|---|---|---|---|
| Stores | Binary blocks; format before use | Objects with metadata | Files and folders |
| Access | Attach to ECS/BMS and initialize | HTTP/HTTPS over internet or private line | Mount via NFS or CIFS |
| Capacity | TB | EB | PB (General Purpose) |
| Latency | Sub-millisecond | ~10 ms | 3–10 ms |
| Typical use | System and database disks | Backup, big data, static websites, VoD | Shared files, rendering, media processing |

### EVS disk types (max IOPS)

- **Extreme SSD**: 128,000 (sub-ms; core databases, AI)
- **General Purpose SSD V2**: 128,000 (IOPS and throughput set separately)
- **Ultra-high I/O**: 50,000 (I/O-intensive, NoSQL, Oracle)
- **General Purpose SSD**: 20,000 (office, web apps, system disks)
- **High I/O**: 5,000 (dev and test)

### OBS storage classes

| Class | Access | Min. storage | Retrieval |
|---|---|---|---|
| Standard | Multiple times a month; small files | None | Instant |
| Infrequent Access | < 12 times a year, fast when needed | 30 days | Per GB fee |
| Archive | About once a year | 90 days | Restore takes hours |
| Deep Archive | Once every few years | 180 days | Restore takes longer |

### Backup vs snapshot

|  | EVS backup (CBR) | EVS snapshot |
|---|---|---|
| Stored in | OBS, not the disk | OBS, not the disk |
| Range | Same region; replicate across regions | Same region; no cross-region |
| Billed by | Vault capacity | Snapshot size and time |
| Use | Long-term protection, cross-region DR | Fast rollback before changes, batch-clone disks |

### Deeper detail

**EVS features**

- Device types: **VBD** (default, basic SCSI read/write) and **SCSI** (passes SCSI commands; for clusters). Chosen at purchase, can’t change.
- **Shared disks** attach to many servers; need a cluster file system.
- Encryption with **XTS-AES-256** and KMS keys.
- Three-copy redundancy: data split into 1 MiB blocks, 3 copies on different nodes and cabinets, strong consistency.

**OBS**

- Buckets and objects are **private by default**.
- Control access with IAM permissions and bucket policies.
- Versioning, cross-region replication, server-side encryption.
- Access: console, OBS Browser+, obsutil, APIs and SDKs.

**SFS**

- **General Purpose**: large capacity, high bandwidth, low cost; not for many small files.
- **SFS Turbo**: low latency, high IOPS, many small files (code, logs, web, AI, EDA); backed up by CBR.

**CBR**

- Backups live in **vaults**; **backup policies** say when and how long; **replication policies** copy to another region.
- One-off or periodic backups.
- Crash-consistent for multi-disk servers; app-consistent for databases; incremental forever cuts backup time by 95%; RPO as low as 1 hour.

## O&M services

Watch metrics, collect logs, audit operations, and send alerts.

### Which O&M service?

- Resource metrics, dashboards, alarm rules → **Cloud Eye**
- Collect, search and analyze logs → **LTS**
- Record who did what to which resource → **CTS**
- Push notifications by email, SMS or HTTP → **SMN**
- Who can do what → **IAM**

### SMN publish / subscribe

**Publisher** (Cloud Eye, OBS, AS, FunctionGraph…) → **Topic** (the channel; policies control publishers) → **Subscriptions** (confirmed endpoints) → **Subscriber** (email, SMS, phone, HTTP(S) URL)

### LTS building blocks

**ICAgent** (collector installed on hosts) → **Log group** (retention set here) → **Log stream** (unit you read and write) → **Search, structure, alarm, transfer** (to OBS or DMS)

### Deeper detail

**Cloud Eye**

- Starts monitoring automatically once resources exist.
- Server monitoring (with agent for OS metrics), event monitoring, cloud service monitoring, panels.
- Alarms notify through SMN; without a topic they go to the account email.

**CTS**

- First time you enable it, a **management tracker** named **system** is created.
- Trace list shows the last 7 days; queries are not recorded.
- Uses: security analysis, track resource changes, locate faults, compliance audit.

**Cloud-era O&M**

- From manual to automated and intelligent O&M.
- O&M staff: monitoring, change, fault handling, capacity, security.

## Database services

RDS runs familiar engines for you; GaussDB is Huawei’s own enterprise distributed database.

### Which database?

- Popular open-source web database → **RDS for MySQL**
- Extensible, GIS with PostGIS, 90+ plug-ins → **RDS for PostgreSQL**
- Commercial Microsoft engine → **RDS for SQL Server**
- Distributed or centralized, finance-grade, Huawei’s own → **GaussDB**
- Open-source GaussDB kernel → **openGauss**

### RDS for MySQL high availability

- **Cross-AZ HA**: Primary/standby across AZs, switchover in seconds; standby is invisible, access via virtual IP
- **Read replicas**: Up to 5; can’t exist alone
- **Read/write splitting**: One proxy address, no app change; health checks remove slow replicas
- **PITR**: Full backups + binlogs every 5 min; keep backups up to 732 days; restore to any point ≥5 min ago

### Deeper detail

**Cloud vs self-built databases**

- Cloud: no hardware purchase, automated patching and backup, scale in minutes, HA built in.
- Self-built: upfront cost, manual O&M, weeks to expand.

**Database types**

- Relational (SQL): structured tables, ACID.
- Non-relational (NoSQL): key-value, document, graph, time series; scale out.

## Security, CDN, AI and data

One-line jobs for the security, delivery, AI and big-data services.

### Which security service?

- Protect servers: intrusion detection, vulnerabilities, web tamper protection → **HSS**
- Block SQL injection, XSS, CC attacks on websites → **WAF**
- Keys, secrets, key pairs, dedicated HSM → **DEW**
- Speed up content delivery from edge nodes → **CDN**

### AI and big data

- One-stop AI development platform → **ModelArts**
- Large models as a service → **MaaS**
- AI coding agent → **CodeArts Agent**
- Graph analysis → **GES**
- Hadoop, Spark, Flink big data clusters → **MRS**
- Cloud data warehouse → **DWS**
- Data integration, development and governance → **DataArts Studio**

### Deeper detail

**HSS**

- Agent on the host reports to the cloud; asset management, vulnerability, baseline checks, intrusion detection.
- Editions add container security and web tamper protection (WTP).

**WAF**

- Inspects HTTP/HTTPS; protects web apps and APIs.
- Cloud, dedicated and ELB access modes.

**DEW**

- KMS (keys), CSMS (secrets), KPS (SSH key pairs), Dedicated HSM.

**CDN**

- Caches content at edge nodes close to users; reduces origin load.
- Scenarios: website acceleration, file downloads, video on demand.

## Flashcards

- **Who pays for IAM users’ resources?**: The account.
- **Agency**: Delegate another account or a cloud service.
- **IAM project vs enterprise project**: Physical in one region vs logical across regions.
- **Default security group**: Allows all outbound, denies inbound; members talk to each other.
- **Subnet CIDR after creation**: Cannot be changed.
- **VPC peering scope**: Same region; your account or another.
- **Cloud Connect**: Connect VPCs across regions.
- **SNAT**: Private servers share an EIP to reach the internet.
- **DNAT**: Internet users reach a private server port.
- **Static BGP availability**: 99%; Dynamic BGP 99.95%.
- **ELB connection ID algorithm**: Dedicated load balancers only.
- **EVS encryption algorithm**: XTS-AES-256 with KMS.
- **EVS reliability**: Three copies of each 1 MiB block.
- **OBS default access**: Private.
- **OBS Archive min. storage**: 90 days; Deep Archive 180 days.
- **SFS Turbo**: Many small files, low latency.
- **CBR stores backups in**: Vaults.
- **CTS trace list keeps**: 7 days; queries not recorded.
- **First CTS tracker name**: system.
- **RDS MySQL read replicas**: Up to 5.
- **RDS backup retention**: Up to 732 days.
- **BMS**: Physical server with cloud provisioning; no virtualization loss.
- **DeH**: Physical host you run ECSs on; BYOL.
- **Spot price ECS**: Cheaper, price follows supply and demand.

## Confused pairs

- **Security group** (instance level, required) vs **Network ACL** (subnet level, optional)
- **VPC peering** (same region) vs **Cloud Connect** (across regions)
- **VPN** (cheap, internet, quick) vs **Direct Connect** (private line, stable)
- **SNAT** (out to internet) vs **DNAT** (in from internet)
- **EVS** (block disk, sub-ms) vs **SFS** (shared files, NFS/CIFS)
- **OBS** (objects over HTTP) vs **EVS** (disk attached to a server)
- **Backup** (cross-region possible, long-term) vs **Snapshot** (fast rollback, same region)
- **BMS** (physical server, no hypervisor) vs **DeH** (physical host with virtualization)
- **Roles** (coarse) vs **Policies** (fine-grained)
- **Cloud Eye** (metrics and alarms) vs **CTS** (operation audit)
- **LTS** (logs) vs **SMN** (notifications)
- **Public image** (for everyone) vs **Private image** (only you)
- **HSS** (protects hosts) vs **WAF** (protects websites)

## Self-test

1. Who pays for resources an IAM user creates?
   - Answer: **The account**. IAM users cannot pay.
2. Which lets a cloud service access your other resources on your behalf?
   - Answer: **Agency**. Cloud service delegation.
3. Resources in an IAM project can be moved to another IAM project.
   - Answer: **False**. Delete and recreate; enterprise projects allow moves.
4. Connect two VPCs in different regions:
   - Answer: **Cloud Connect**. Peering is same-region only.
5. Default security group rules:
   - Answer: **All out, no in**. Members can still talk to each other.
6. Can a subnet’s CIDR be changed after creation?
   - Answer: **No**. Plan subnets up front.
7. Many private ECSs need to reach the internet with one public IP:
   - Answer: **SNAT**. Source NAT.
8. Which EIP type has 99% availability?
   - Answer: **Static BGP**. Dynamic and Premium: 99.95%.
9. Which storage suits a shared folder mounted by many ECSs over NFS?
   - Answer: **SFS**. File storage.
10. Data accessed about once a year:
   - Answer: **Archive**. Deep Archive is once every few years.
11. EVS snapshots support cross-region replication.
   - Answer: **False**. CBR backups do.
12. Where does CBR keep backups?
   - Answer: **In vaults**. Vaults with backup and replication policies.
13. Core database needs physical performance with cloud provisioning:
   - Answer: **BMS**. Exclusive resources, no virtualization overhead.
14. Which records who deleted an ECS?
   - Answer: **CTS**. Cloud Trace Service.
15. Cloud Eye alarms are sent through:
   - Answer: **SMN**. Create a topic and subscriptions.
16. How many read replicas can RDS for MySQL have?
   - Answer: **5**. Read replicas need a primary.
17. Which protects websites from SQL injection?
   - Answer: **WAF**. Web Application Firewall.
18. Which is Huawei’s one-stop AI development platform?
   - Answer: **ModelArts**. MRS is big data; DWS is a data warehouse.
19. Which ELB algorithm keeps one client on the same server?
   - Answer: **Source IP hash**. Hash on client IP.
20. ECS billing that follows supply and demand:
   - Answer: **Spot price**. Cheaper, can be reclaimed.
