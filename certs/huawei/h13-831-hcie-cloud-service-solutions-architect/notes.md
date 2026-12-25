# HCIE Cloud Service Solutions Architect written exam (H13-831) notes

Text version of the visual notes in `index.html`, for searching on GitHub. Open the visual page for diagrams.

## Foundations: why go to cloud, and what it runs on

Enterprise design (1%) and underlying technologies (10%). Short, but they feed every later answer.

### 5W1H: six questions before any design

- Why
- Problems and business goals
- Who
- Stakeholders inside and out
- What
- Requirements, rules, risks
- Where
- Region, tax, language, onsite
- When
- Timeline, budget, linked projects
- How
- Delivery, readiness, architecture
- Then choose a service model by five lenses: strategy, organization, finance (TCO), risk and technology. No one model fits all; combine them.

### Who manages each layer

- IaaS
- PaaS
- SaaS
- Data
- You
- You
- Cloud
- Application
- You
- You
- Cloud
- Runtime
- You
- Cloud
- Cloud
- Middleware
- You
- Cloud
- Cloud
- OS
- You
- Cloud
- Cloud
- Virtualization
- Cloud
- Cloud
- Cloud
- Servers, storage, network
- Cloud
- Cloud
- Cloud
- Red = you manage it. Rule of thumb: outsource non-core work as SaaS; use PaaS to focus on code; choose IaaS when you need control of OS, memory, disks or cross-region recovery.

### QingTian offloads the work to a card

- VM
- Bare metal (BMS)
- Container
- x86 or Kunpeng server: all its compute goes to your workload
- QingTian card
- Storage, network and security offloaded to dedicated chips
- Cloud storage
- Lightweight virtualization
- Cloud network
- Three parts: smart card, lightweight virtualization, acceleration plane. Result: near-zero virtualization overhead, one resource pool for VMs, BMS and containers.

### OBS durability comes from erasure coding

- 3 copies
- 33%
- Erasure code
- 80%+
- Storage used for real data. Multi-AZ: 99.995% availability, 12 nines durability, RPO 0. Cross-region replication covers 1,000+ km disasters. Bucket names are global; a bucket's region never changes.

### KYON: keep your own network while you move

- Private NAT gateway
- Two departments both use 192.168.0.0/24. Map them through a transit VPC; no re-planning.
- L2CG
- Move the standby server first, keeping its IP. A Layer 2 tunnel over Direct Connect or VPN joins both sides.
- Hybrid ELB
- One dedicated load balancer sends traffic to cloud and on-premises servers; Auto Scaling adds cloud ones.
- VPC Endpoint
- On-premises apps reach cloud services such as databases and AI privately.

### Bare metal series by workload

- S · general
- Shared storage: Oracle RAC, ERP
- D · disk
- Big data storage
- I/O · local SSD
- High IOPS core databases
- H · compute
- HPC, with InfiniBand
- G · GPU
- Graphics and AI
- BMS: physical isolation, provisioned in minutes, still uses EVS, VPC, ELB and EIP.

### The cloud moves closer to users

- RegionFull set of services
- IECMetro-area edge: low latency, live streaming
- IESPre-integrated racks on customer premises: an edge AZ, managed by Huawei
- IEFEdge devices and IoT hardware

#### Application vs instance

- Application
- 1 vendor · 1 owner
- 1 : N
- Production instance
- Test instance
- Dev instance
- You migrate instances, one at a time. Each has its own account, address and settings.

#### When an instance counts as migrated

- Cloud
- Access layer
- Service layer
- Data center
- (empty)
- Data layer
- Access and service layers in the cloud = migrated. Data can follow later. Move call relationships, not just hosts.

#### Three architecture generations

- Monolith
- One block; one change hits all; scale whole; release in months
- SOA
- Services on an ESB; teams of 100–200
- Microservices
- Small independent parts; 2-pizza teams; CI/CD; release in days

#### Layering

- Three-layer
- UI (web)
- Business logic
- Data access (DAO)
- Four-layer
- Web
- Service
- Manager: shared cache, wrappers
- DAO

#### Myths about cloud migration

- Cloud is always cheaper
- Move everything
- Only server cost matters
- Config stays identical
- Copy and paste
- All false.

#### 3-year TCO, course example

- On-premises
- CNY 3.68M
- Public cloud
- CNY 2.91M
- About 21% saved.

#### QingTian in numbers

- 20%+
- cores lost without offload
- 100%
- compute to tenant with SDI
- 100 μs
- storage latency
- 10 μs
- network latency
- 1,000
- containers in seconds

#### Bare metal in numbers

- 5 min
- to provision
- 320 TB
- shared disks for Oracle RAC
- 100 Gbit/s
- InfiniBand for HPC
- <2 μs
- IB latency
- 16 TB
- memory, SAP HANA

#### OBS storage efficiency

- 3 copies
- 33%
- EC multi-AZ
- 55%
- EC single AZ
- 80%+
- Share of raw disk that holds real data. Multi-AZ EC survives losing a whole AZ.

#### OBS in numbers

- 99.995%
- availability
- 12 nines
- durability
- 2.4 Gbit/s
- single stream
- 100
- buckets per account
- RPO 0
- multi-AZ

#### L2CG: same subnet on both sides

- Data center
- 10.0.0.0/24
- VXLAN switch
- ⇄ Layer 2 tunnel
- over DC or VPN
- VPC
- 10.0.0.0/24
- L2CG
- Move servers one by one; IPs never change.

#### Private NAT: overlapping networks

- Dept A
- 192.168.0.0/24
- Dept B
- 192.168.0.0/24
- ▼ each maps through a private NAT gateway ▼
- Transit VPC with unique addresses

#### Edge in numbers

- <20 ms
- IEC metro edge
- 2 days
- to deploy IES racks
- Edge AZ
- IES on your site
- Huawei
- manages IES O&M

#### 5W1H filled in: Vmall

- Why
- Reach No. 3 in mobile e-commerce
- Who
- Consumer BG, cloud team, users, developers
- What
- Flash sales; 3–5 s order cycle
- Where
- Local laws decide data location
- When
- Ready before the shopping peak
- How
- Skills, OPEX model, culture

#### Two kinds of requirement

- Functional
- Non-functional
- Describes
- What the system does
- How well it works
- Vmall example
- Login, order, pay, ship
- Users, logins, order latency, page views


### From the practice bank: compute picks, QingTian, edge, network basics

What the practice questions test in this area, written as facts.

#### Pick the compute by the need

- **Dedicated Host (DeH)**: Reuse BYOL licences tied to physical sockets or cores; physical isolation. ECSs on a DeH cost nothing extra.
- **Bare Metal Server (BMS)**: Oracle RAC, critical custom databases from physical servers, nested virtualisation (ECS cannot run VMs inside).
- **Compute-plus C6/C7**: High packet rate (millions of PPS) for game front ends and latency-sensitive traffic.
- **GPU G-series**: Rendering and graphics; GPU P-series for AI training.
- **FPGA FP1**: Gene sequencing, low-latency ML, finance, compression and video codecs. Not for 3D rendering.
- **Burstable T6**: Cheap dev and test boxes; never Redis or production databases.

#### QingTian facts the exam checks

- **Offloads**: Storage, network and security move to the QingTian card. Orchestration is not offloaded.
- **Two parts**: Smart Cloud Brain = control plane (scheduling). Offload and acceleration happen in the data plane, not the brain.
- **Moving instances**: KVM instances can change to QingTian; XEN cannot convert directly. Install the right drivers first.
- **One pool**: VMs, bare metal and containers share one resource pool; x86, Kunpeng and Ascend choices.

#### Edge options

| | Who runs it | Best for |
| --- | --- | --- |
| **IEC (Intelligent EdgeCloud)** | Huawei: a remote AZ in metro hotspots | High traffic plus low latency: live video, cloud gaming |
| **IES (Intelligent EdgeSite)** | Huawei delivers, installs, runs and upgrades it on your premises | Same services as the region, data stays local |
| **IEF (EdgeFabric)** | You, managed from the cloud | Apps on edge devices and IoT boxes |

#### Why edge computing grows

- **Low latency**: Process next to the business.
- **Massive data**: Filter locally, save bandwidth.
- **Local autonomy**: Keeps working offline.
- **Privacy**: Sensitive data stays on site.

#### Network basics that trip people up

- **A VPC is**: A private CIDR + at least one subnet + a route table. No "switch" object.
- **EIP binds to**: ECS, BMS, NAT gateway and ELB.
- **Peering rules**: Same region only, not transitive, no overlapping CIDRs. Same-account peering needs no acceptance; cross-account does.
- **Two VPCs, same region**: Cheapest link is VPC peering (free), not VPN, Cloud Connect or EIPs.

#### Numbers to remember

- **99.975%**: single ECS SLA
- **9 nines**: RDS data reliability (three replicas)
- **30 days**: default LTS log retention
- **CNCF**: Huawei: founding member, China's first platinum

## Architecture design: five qualities, one decision each

The largest share: 25% of the written exam. Questions test which service and pattern fits each quality.

### 6R: how far to change the app when it moves

- Retire
- Switch it off
- Retain
- Keep on premises
- Rehost
- Lift and shift, P2V or V2V
- Replatform
- New platform, e.g. managed DB
- Re-architect
- Rebuild, e.g. microservices
- Replace
- Buy new software or SaaS
- Stay on premises
- Cloud-enabled
- Cloud-native
- Rehost is the mainstream path: fast and cheap, but it gains none of the cloud's elasticity. The unit you migrate is an application instance, not an application.
- Trap “Everything must move to the cloud” is false. Some systems are retained or retired.

#### Each R: effort vs cloud benefit

- Retire
- Effort
- Benefit
- Retain
- Effort
- Benefit
- Rehost
- Effort
- Benefit
- Replatform
- Effort
- Benefit
- Re-architect
- Effort
- Benefit
- Replace
- Effort
- Benefit
- Replace can take 3–5 years for big systems because of data conversion.

#### What each R changes

- Rehost
- Server specs only: P2V or V2V
- Replatform
- Platform, e.g. own DB → RDS
- Re-architect
- Code: microservices
- Replace
- New software or SaaS

#### Design checklist per quality

- Security
- Network, data, host, application
- Availability
- Single AZ → cross-AZ → two sites, three centers
- Scalability
- Horizontal and vertical
- Performance
- Solution, checks, monitoring
- Cost
- Design, reduction, sensible bandwidth


### From the practice bank: 5W1H, styles, service models, 6R, grey release

What the practice questions test in this area, written as facts.

#### 5W1H done right

- **Why**: The business goal: stability, security, cost.
- **Who**: Users, staff, partners.
- **What**: The systems and data in scope. 5W1H has WHAT, never WHICH.
- **Where**: The target platform, not the old data centre.
- **When**: Deadline.
- **How**: Approach and tools.

#### Monolith, SOA, microservices

| | Integration | Watch for |
| --- | --- | --- |
| **Monolith** | Everything in one deployable | Tightly coupled; one change redeploys all; hard to scale one module |
| **SOA** | ESB: protocol conversion, data mapping, message monitoring | ESB does not monitor microservice state |
| **Microservices** | Lightweight HTTP, registry and discovery | Two-pizza teams; not a silver bullet |
| **Service mesh** | Sidecar proxies, language-neutral | The way to bring PHP or other non-Java apps into governance |

#### Pick the service model

- **IaaS**: You must control memory, databases, app servers and your own recovery design; strict regulators.
- **PaaS / SaaS**: Small team, tight budget, need to launch fast.
- **Feasibility checks**: Technology, strategy, TCO, risk.

#### 6R in one line each

- **Rehost**: Same architecture and code; only server specs change.
- **Replatform**: Small code changes to fit a new platform.
- **Rearchitect**: Rebuild as cloud-native microservices.
- **Repurchase**: Swap the software for another product.
- **Retire**: Switch it off; keep data backups only.
- **Retain**: Leave it where it is for now. Not "migrate with tools".

#### Grey release with ASM

**Add** grey version → **Check** it is online (instances) → **Set** canary policy → **Confirm** grey version is healthy → **Switch** to the grey version → **Retire** old version

#### Design methods

- **Event storming**: Add commands and past events to domain events to find bounded contexts (DDD).
- **UML class diagram**: Static structure only; sequence or activity diagrams show behaviour.

## Scalability: grow by adding, not by rebuilding

### Scale up, or scale out

- Scale up
- Bigger node: more vCPU, memory, faster disk. Has a ceiling.
- Scale out
- More nodes behind ELB. Raises throughput with near-flat latency.
- Scale-out needs stateless apps: sessions go to DCS (Redis), files to OBS or SFS.

### AKF cube: three ways to split

- X
- Clone identical instances behind a load balancer
- Y
- Split by function: microservices, data types
- Z
- Split by customer or region: sharding
- Monolith scales only as a whole; microservices scale the busy part alone.

### Reference architecture for a traffic spike

- Users
- ▼
- Anti-DDoS
- WAF
- CDN for static files
- ▼
- ELB across AZs
- ▼
- AZ 1
- ECS · ECS · ECS
- AZ 2
- ECS · ECS · ECS
- Auto Scaling group (Cloud Eye alarms or schedule)
- ▼
- DCS cache and sessions
- DMS queue to smooth peaks
- DDM sharding
- ▼
- RDS primary ⇄ standby (cross-AZ)
- Up to 5 read replicas

### Containers scale in two layers

- HPA
- Adds pods when CPU or memory crosses the target
- CA
- Adds nodes when pods are stuck Pending; removes idle ones
- They work together: HPA needs room, CA makes room.
- Spike type Predictable promotion: scale CCE nodes out in advance. Sudden spike: burst into CCI serverless containers.

### Scaling each layer

- ECS
- Change specs (scale up) or Auto Scaling (out)
- EIP
- Auto Scaling can adjust bandwidth too
- EVS
- Expand online, no downtime
- OBS · SFS
- Capacity grows on its own
- RDS
- One-click specs; 5 read replicas
- DDM
- Rebalance keeps shard count; reshard doubles it

#### Auto Scaling loop

- Cloud Eye
- metric crosses threshold
- Policy
- alarm, scheduled or periodic
- AS group
- adds ECS or EIP bandwidth
- ELB
- registers it; health checks

#### Scaling blockers

- Network
- Too few subnets, IPs or ports
- App design
- Scale only the busy layer
- Host ceiling
- A VM cannot exceed its host

#### CCE autoscaler timing

- 15 s
- CA checks pending pods
- 10 s
- CA scans for idle nodes
- Cooldown
- stops HPA flapping
- HPA
- more pods
- Pending pods
- no room
- CA
- more nodes

#### Storage growth

- 10 GB
- EVS minimum; grow online
- NFS v3
- SFS; bandwidth grows with size
- 100 billion
- OBS objects
- 10 million
- OBS TPS

#### Database map

- Relational
- Non-relational
- Analytics
- Open-source engines
- RDS: MySQL, PostgreSQL, SQL Server
- DDS (MongoDB)
- Huawei-built
- GaussDB · TaurusDB
- GeminiDB: Mongo, Cassandra, Redis, Influx
- GaussDB(DWS)
- Tools
- DDM sharding
- DRS data
- UGO schema

#### Database scaling in numbers

- 5
- RDS read replicas
- 10 TB
- RDS storage
- seconds
- RDS AZ switchover
- 1,000+
- GaussDB nodes
- Open-source MongoDB
- 30 hours
- Huawei DDS
- 2 minutes
- Time to grow from 2 to 4 shards.

#### DDM: rebalance vs reshard

- Rebalance: shard count stays 4
- S
- S
- S
- S
- Reshard: 4 become 8
- S
- S
- S
- S
- S
- S
- S
- S


### From the practice bank: AKF, Auto Scaling, ELB, Kubernetes scaling, storage limits

What the practice questions test in this area, written as facts.

#### AKF cube as the bank uses it

| | Means | Example |
| --- | --- | --- |
| **X axis** | Clone identical copies | More instances behind ELB; read replicas |
| **Y axis** | Split by function | Pull the passenger service out of a ride-hailing app |
| **Z axis** | Split data by key or region | Shards per region; the bank also files table splitting here |

#### Auto Scaling build order

**Image** IMS image of the app → **ELB** listener + backend group → **AS configuration** image + flavor → **AS group** ELB health checks → **Policy** add, then set parameters

#### AS policy types

| | Use when | Trap |
| --- | --- | --- |
| **Alarm (metric)** | Unpredictable spikes: new game launch, trending news | Scheduled policies cannot catch surprises |
| **Scheduled / periodic** | Known peaks: 8 pm shows, monthly events | A CPU condition is not periodic |
| **Manual flavor change** | Rarely | Needs a stop; too slow for spikes |

#### ELB facts

- **Long connections**: Use weighted least connections.
- **Sticky sessions**: Source IP, load-balancer cookie, application cookie. Never MAC address.
- **Uneven load, equal weights**: Usually sticky sessions.
- **On-premises backends**: Dedicated ELB with cross-VPC (IP) backends over Direct Connect.
- **Cannot reach backend**: Backend config, listener access control, security group rules. Not the algorithm.
- **With AS**: AS can only attach an existing ELB in the same VPC.

#### Containers scale in two layers

- **HPA**: Adds Pods by metrics.
- **Cluster Autoscaler**: Adds nodes when new Pods are Pending (not Running), removes idle ones.
- **Big daily swings**: LoadBalancer Service + autoscaler, not ClusterIP or NodePort.
- **CCE Turbo**: ELB ingress passes straight to containers.

#### Storage growth

| | Grow | Shrink |
| --- | --- | --- |
| **OBS** | Unlimited, add buckets any time | n/a |
| **SFS** | Online | Online |
| **EVS** | Online | Never |
| **GaussDB(for MySQL)** | Up to 128 TB, 1 primary + up to 15 replicas | n/a |

#### Governance under load

- **Degradation**: Switch off non-core features to keep ordering and payment alive.
- **Circuit breaking**: Stop calling a failing dependency.
- **Rate limiting**: Cap incoming requests.
- **Fault tolerance**: Retries and fallbacks.

## Availability: decide how much loss and downtime is acceptable

### RPO looks back. RTO looks forward.

- Trap A DR design does not aim for the minimum RPO and RTO. It balances them against cost.

### Each extra nine cuts yearly downtime tenfold

- 99%
- 3.65 days
- 99.9%
- 8.76 hours
- 99.95%
- 4.38 hours
- 99.99%
- 52.6 min
- 99.999%
- 5.26 min
- Availability = MTBF ÷ (MTBF + MTTR). High reliability (rare faults) is not high availability if repairs are slow.

### Backup, HA and DR solve different problems

- Backup
- Recovers lost, damaged or historical data. Cannot take over service. The basis of DR.
- HA
- Local or same-city redundancy, active/passive or active/active. RPO ≈ 0, short switchover.
- DR
- A remote site, often 800+ km away, takes over after a disaster. Usually RPO > 0.

### Climb the deployment levels as stakes rise

- Single AZ
- ECS group anti-affinity, auto recovery, CBR backups
- Cross-AZ
- Same-city DR. SDRS sync replication: RPO 0
- Cross-region
- Remote DR over Cloud Connect; OBS cross-region replication
- Two sites, three centers
- Two AZs in one region plus a remote region, 1:1:1 data
- DR levels by what you recover: data-level (RTO in days, cheapest), application-level (hours), service-level (minutes, most expensive). GSLB or DNS steers users to a healthy AZ.

### KRE: keep redundancy effective

- Redundancy
- Two or more protection mechanisms?
- Warning
- Will a failed mechanism be detected?
- Recovery
- Tools to restore fast?
- Huawei's method for removing single points of failure.

### Backup to cloud, three shapes

- D2C
- Back up straight to OBS from your data center
- D2D2C
- Local copy first for fast restore, then tier to OBS
- Cross-cloud
- DR from your data center to a dedicated cloud (DeC)

#### Availability = up ÷ (up + repair)

- Shorter repairs raise availability as much as fewer failures.

#### Downtime allowed per month

- 99%
- 7.2 h
- 99.9%
- 43.2 min
- 99.95%
- 21.6 min
- 99.99%
- 4.32 min

#### HA vs DR

- HA
- DR
- Distance
- Local or same city
- 800+ km away
- Data
- Shared; RPO ≈ 0
- Replicated; RPO > 0
- Switch
- Seconds
- Hours or more
- Covers
- One part failing
- Whole site lost

#### Backup vs DR

- Backup
- DR
- Lost or damaged data
- Recovers it
- Cannot
- Old versions
- Recovers them
- Cannot
- Takes over service
- Cannot
- Yes
- Fault tolerance (vLockStep) mirrors a VM instruction by instruction: zero downtime, zero loss.

#### DR levels: speed costs money

- Data-level
- RTO: days
- Cost
- Application-level
- RTO: hours
- Cost
- Service-level
- RTO: minutes
- Cost

#### Hybrid DR patterns: what runs at the DR site

- DR database
- DR apps
- Normal DNS
- Database DR
- Standby
- None
- 100% prod
- Cold standby
- Standby
- Deployed, stopped
- 100% prod
- Hot standby
- Standby
- Running, idle
- 100% prod
- Active-active apps
- Standby
- Running, serving
- Split

#### Cross-AZ DR with SDRS

- AZ 1 · production
- ECS running
- RDS primary
- sync
- replication ⇄
- AZ 2 · DR
- ECS stopped, not billed
- RDS standby
- RPO 0
- SDRS
- <15 min
- RTO

#### Two sites, three centers

- Region 1 · production
- AZ 1
- AZ 2
- 100% DNS
- Region 2 · DR
- AZ 1, running
- 0%
- RDS 1:1:1 replication. OBS copies configs, logs and backups across regions. RTO ≈ 0; switch time = DNS cache refresh.

#### Backup to cloud

- Your data center
- backup agents
- Local copy
- D2D2C only: fast restore
- OBS
- HTTPS, encrypted
- Lifecycle
- Infrequent → Archive

#### Real case: active-active payments

- F5 GSLB
- splits traffic
- Stateless apps
- both sites
- MySQL
- semi-sync replication
- Beijing transit card QR payments, data center + Huawei Cloud.

#### HA tiers by distance

- Local HA
- one AZ
- Same city
- ≤100 km · two AZs
- Remote
- >300 km · another region
- Same city: active-active or active-passive. Remote: active-passive DR or two sites, three centers. The HA vs DR slide quotes 800+ km for remote DR.

#### Design rules by scope

- Single AZ
- Split components across ECSs; ECS group anti-affinity; auto recovery; CSBS/VBS backups; RDS and DCS primary/standby
- Multi-AZ
- Clusters across 2 AZs behind ELB; SDRS for single-node ECS; RDS and DCS standby in the other AZ
- Geo-redundant
- DNS failover; pre-deploy compute and databases in the DR region; OBS cross-region replication for data


### From the practice bank: RPO/RTO maths, SDRS rules, DR modes, two-site three-centre

What the practice questions test in this area, written as facts.

#### Worked example

- **00:00**: outage starts
- **03:00**: service back → RTO 3 h
- **09:00 day before**: last backup → RPO 15 h
- **4 h**: allowed downtime is a target, not the RTO

#### Capacity for RTO 0

- **Need 6 servers**: Use 3 AZs × 3. Lose one AZ and 6 remain, with only 50% overhead.
- **2 AZs × 3**: Fails: one AZ loss leaves 3.
- **2 AZs × 6**: Works but 100% overhead.

#### SDRS rules

- **Scope**: Cross-AZ only, synchronous, RPO 0. Not cross-region.
- **Protects**: ECS with EVS, DeH, DeC, full-stack dedicated cloud dual-AZ. Some flavors are not supported.
- **Drills**: Wait for 100% sync; drill VPC ACLs, custom routes and enterprise projects are not copied.
- **Cost**: DR servers stay stopped until failover.

#### Backup vs DR

| | Backup (CBR) | DR (SDRS, DRS) |
| --- | --- | --- |
| **Purpose** | Restore old versions after mistakes, viruses, bad updates | Keep the business running |
| **Speed** | Hours | Minutes |
| **Distance** | Usually same data centre | Far apart |
| **Survives deleting the server** | Backups yes; snapshots no | Yes |

#### DR modes, cheapest to strongest

**Database DR** DB replicated, no apps at DR → **Cold standby** apps installed, servers off → **Hot standby** servers on, no traffic → **App active-active** both serve, DB writes one side → **Full active-active** two-way DB sync

#### HA vs DR

| | HA | DR |
| --- | --- | --- |
| **Where** | Local or same city | Remote, often 800 km+ |
| **How** | Clusters, shared storage | Replication |
| **RPO / RTO** | ≈0 / seconds | >0 / hours |

#### Two-site, three-centre recipe

- **Same city**: RDS primary/standby across AZs.
- **Other region**: DRS replicates the database.
- **Files, logs, backups**: OBS cross-region replication (not CBR, not VBS).
- **Traffic**: DNS 100% production; on disaster promote the DR database, then DNS 0/100. DR site can serve read-only and analytics.
- **Single pair**: A virtual IP floats between active and standby.
- **Physical-host HA**: ECS group with anti-affinity.

## Performance: raise throughput, cut latency, layer by layer

### Fix the request path from the front

- Network access
- CDN, intelligent DNS and GSLB, nearest region, IEF edge
- Access control
- ELB plus Auto Scaling or CCE; rate limiting
- Service logic
- DMS for async; circuit breaker, degradation; APM
- Data access
- DCS cache; DDM sharding, read/write split
- Database
- Read replicas; right DB type; DAS slow SQL
- Infrastructure
- Bigger specs, BMS, ultra-high I/O, GPU
- Measure first: stress-test to find maximum TPS or QPS within a response-time limit, then fix the narrowest layer.

### Two different goals

- High throughput
- More requests per second: scale out, cache, queue, shard
- Low latency
- Faster each request: nearest region or edge, cache in memory, tune slow SQL, bigger specs
- Quiz fact DCS, DMS and DDM raise throughput and cut latency. ELB spreads load but is not the answer to that question.

### When a cache helps

- App asks DCS
- hit: answer in ms
- Miss
- read the database
- Write to cache
- next read is fast
- Pair with read/write splitting: writes to the primary, reads to replicas.

#### Find the inflection point

- Shape illustrative; peak values from the course example.

#### Stress test steps

- Pick flows
- used by most users, or 80%+ of traffic
- Tool
- CodeArts PerfTest or JMeter
- Ramp
- 500 users in 60 s, then 1,000 in 120 s
- Analyze
- find the peak, fix, retest

#### High concurrency: where it breaks, what fixes it

- Layer
- Problem
- Fix
- Network
- Bandwidth jams
- CDN; intelligent DNS, GSLB
- Access
- Connection limits
- ELB + Auto Scaling or CCE
- Logic
- CPU spikes
- DMS async; rate limit, circuit breaker
- Data access
- Repeat queries
- DCS cache; DDM split
- Database
- Read surge
- Read replicas; NoSQL

#### Low latency: where it waits, what fixes it

- Layer
- Problem
- Fix
- Network
- Long path
- Nearest node; IEF edge
- Logic
- Chatty calls
- Decouple; trace with APM
- Data access
- Slow reads
- DCS in memory; sharding
- Database
- Slow SQL
- DAS; indexes, caches
- Infra
- Small specs
- Bigger ECS; BMS; GPU

#### Real tuning case: vehicle services

- Latency before
- >5 s
- Success rate before
- <90%
- 40+ problems found; 20+ optimization points applied.
- Single Nginx
- → ELB
- Sync calls
- → DMS queue
- Hot data
- → DCS Redis
- One DB
- → RDS + replicas + proxy + sharding


### From the practice bank: caching, slow databases, CDN, DWS, load testing

What the practice questions test in this area, written as facts.

#### Slow database, mostly reads

- **Works**: Read replicas, DCS cache, bigger instance, tune slow SQL in DAS, add indexes.
- **Does not help**: Primary/standby: the standby does not serve reads.
- **Isolate analytics**: Proxy with read weights: primary 0, replicas >0.

#### DCS instance types

| | Pick when | Note |
| --- | --- | --- |
| **Single-node** | Dev/test | No HA |
| **Master/standby** | Small cache that must be highly available | Default choice |
| **Cluster** | Large capacity and throughput | More cost |

#### CDN request path

**1** browser asks local DNS → **2** local DNS asks authoritative DNS → **4** CNAME to CDN returned → **3** request goes to CDN → **7** CDN picks fastest node → **5** user gets its IP → **6** browser fetches from node

#### CDN facts

- **Must configure**: Add the acceleration domain and its CNAME.
- **URL signing checks**: Parameters present, time window, MD5 hash. Referer checks are a separate feature.
- **Whole-site acceleration**: Static from edge; dynamic back to origin on the best route.
- **Origins**: OBS for downloads and game updates; CDN traffic is cheaper than OBS egress.

#### GaussDB(DWS)

- **Architecture**: MPP, shared-nothing.
- **CN**: Takes requests, splits and schedules work, returns results.
- **DN**: Stores data (row and column) and runs pieces.
- **Drivers**: JDBC and ODBC.

#### Load-test thresholds

- **< 85%**: peak CPU
- **< 85%**: peak memory
- **< 80%**: peak disk I/O
- **TP99**: slowest time for 99% of requests

#### Test types

- **Ramp-up**: One transaction, rising load.
- **Mixed**: Many transactions together.
- **Full-link**: End-to-end path.
- **Long run**: Bank calls watching metrics over a long run "stress testing".

## Security: shared duties, eleven areas, many layers

### Who secures what

- You
- Data, identities, configuration, OS and apps you run: using the cloud securely
- Huawei Cloud
- Infrastructure and the services themselves: providing a secure cloud
- Security covers 11 areas, from organization, IAM, network and data security to logging, monitoring and incident response. Least privilege for every IAM user.

### Defence from the edge inward

- Edge
- Anti-DDoS (free, per EIP) · AAD high-defence IP · WAF · CDN
- Network
- VPC isolation · network ACL · security group · flow logs
- Host
- HSS · CBH bastion · CodeArts Inspector scans
- Data
- DSC classification and masking · encryption · CBR backup
- Watch
- CTS audit · Cloud Eye · MTD · SecMaster

### Security group vs network ACL

- Item	Security group	Network ACL
- Protects	Each ECS	A whole subnet
- Rule conflict	Rules combine	Highest priority wins
- Matches on	3-tuple: protocol, port, destination IP	5-tuple: protocol, source and destination port and IP
- Required?	Yes, chosen when creating the ECS	Optional, created then associated
- Both allow and deny rules. Put WAF in front of every HTTP service, and let only WAF's addresses reach the origin.

#### Plan before you build

- Policies
- from business and risk
- Plans
- roles, architecture, baselines
- Organization
- a cloud security team

#### Cloud security team

- Leadership
- Architecture
- Risk
- Compliance
- Operations

#### Security areas the course names

- Security organization
- IAM
- Network
- Data
- Threats and vulnerabilities
- Logging and monitoring
- Incident response
- Development
- Certificates and keys
- Privacy and compliance
- The course says 11 areas but lists these ten.

#### Network layout per department

- VPC · Finance
- Subnet: ERP
- Subnet: HR
- VPC · Sales
- Subnet: CRM
- Subnet: Web
- isolated by default · peering only where needed · flow logs on

#### How AAD stops a big DDoS

- DNS
- points to high-defence CNAME
- AAD
- scrubs layer 4 and 7
- Origin
- gets clean traffic; IP hidden
- Small attacks: free Anti-DDoS on each EIP is enough.

#### Data lifecycle protection (DSC)

- Collect
- classify
- Transmit
- encrypt
- Store
- encrypt
- Use
- audit, mask
- Share
- watermark
- Destroy
- wipe

#### Database exposure rules

- Allowed
- Never
- Access
- App servers via security group
- EIP, public ELB or NAT on the DB
- Audit
- DBSS alerts on DROP etc.
- Unmonitored root access

#### Operations services

- WAF
- All HTTP; origin accepts only WAF IPs
- CBH
- Only O&M path; MFA; session video
- HSS
- Host vulns, weak passwords
- MTD
- AI threats from CTS, IAM, DNS, OBS logs
- SecMaster
- Posture, incidents, playbooks
- CodeArts Inspector
- 30+ web vuln types

#### Eight basic protections in one design

- Principles: few public IPs
- AAD + Anti-DDoS
- WAF
- VPC + SG + ACL
- HSS
- DBSS
- Direct Connect or VPN
- CBH

#### Minimize public IPs

- Use
- Why
- Inbound
- ELB
- single service entry
- Outbound
- NAT gateway
- no public IP on servers
- Admin
- EIP
- only on the CBH bastion
- Three core protections: Anti-DDoS, WAF, HSS.

#### Top cloud threats (CSA)

- Data breaches
- Weak identity and access
- Insecure APIs
- System vulnerabilities
- Account hijacking
- Insider threats
- APTs
- Data loss
- DoS

#### 3CS fits existing standards

- ISO/IEC 27001
- ISO/IEC 27701
- ISO/IEC 29151
- NIST CSF
- Huawei's cloud security governance framework maps to these, so certified firms adapt easily.

#### Security cases

- VMALL
- Cloud WAF absorbs promotion surges hardware WAF could not
- City transit card
- Encryption with dedicated HSM for issuing and top-ups
- Game company
- AAD, WAF, scans, KMS, bastion, DBSS


### From the practice bank: which service for which threat, DEW, leaked keys

What the practice questions test in this area, written as facts.

#### Threat → service

| | Use | Not |
| --- | --- | --- |
| **SYN/UDP/ACK floods, bandwidth spikes** | Anti-DDoS / Advanced Anti-DDoS (TOA module shows real client IPs) | CFW |
| **CC attacks, crawlers, 0-day virtual patch, minimum TLS** | WAF | HSS |
| **Ransomware, intrusion on servers** | HSS | WAF |
| **Find vulnerabilities** | VSS (plus HSS for hosts) | WAF |
| **Unified posture and alarms** | SA / SecMaster | CTS |
| **No in-house experts** | MDR (managed detection and response) | MTD |
| **Physical isolation** | DeH, DCC, DSS | IAM |

#### DEW: three scenarios

**Storage encryption** KMS (OBS, EVS, IMS) → **App encryption by API** Dedicated HSM → **Key login to hosts** KPS key pairs

#### Leaked access key

**Delete or rotate** the key now → **Check CTS** in every region → **Remove** unknown resources

#### Compliance and access

- **Level 3 helpers**: HSS, DBSS audit, CBH.
- **Remote admins**: VPN + CBH; one security group per subsystem.
- **Least privilege**: Never give everyone admin; rotate passwords when staff change.
- **Shared duty**: You own security groups, apps and data; Huawei owns hardware.
- **Rules apply**: Security group changes take effect immediately, no reboot.

#### XSS types

- **Stored**: Payload saved on the site hits every visitor.
- **Reflected**: Bounced back from one request.
- **DOM-based**: Happens in client-side script.

#### OBS protection

- **Anti-leech**: Referer whitelist and blacklist.
- **No Internet path**: VPC endpoint to OBS.
- **Storage**: Erasure coding, MD5 checks, server-side encryption.

## Cost: pick type, size and billing mode, then keep watching

### Match the billing mode to how long you need it

- Pay-per-use
- <20 days
- Monthly
- 20 days to 10 months
- Yearly
- Over 10 months
- e.g. game launch tests
- e.g. company website
- Widths are roughly to scale: 20 days, 10 months, 12+ months. Short promotions and tests go pay-per-use.

### Six pricing modes

- Pay-per-use
- By duration, capacity or specs
- Pay-per-request
- By number of calls
- Yearly/monthly
- Reserved, cheaper, stable loads
- Package
- Prepaid resource bundle
- Tiered
- Unit price falls with volume
- Spot
- Cheapest; can be reclaimed at any time

### Network costs

- VPN
- Cheapest link: data center to VPC
- Direct Connect
- Private line: fast, stable, secure
- Cloud Connect
- Links VPCs across regions
- Shared bandwidth
- Many EIPs, peaks at different times
- Quiz fact ECS specs, EVS disk type and EIP bandwidth mode affect cost. VPC subnet size does not.

### Cost control loop

- Estimate
- Price Calculator
- Tag
- Owner, project, environment
- Analyze
- Cost Center by product or project
- Right-size
- Instance type and specs
- Optimize
- Auto Scaling, billing mode, OBS lifecycle to Infrequent and Archive

#### EVS disk speed (IOPS, log scale)

- High I/O
- 5,000
- General SSD
- 20,000
- Ultra-high I/O
- 33,000
- Extreme SSD
- 1,000,000
- Latency: 1–3 ms, 1 ms, 1 ms, 100 μs. Billed from purchase, not from attaching.

#### Compute cost by type

- ECS
- Low
- CCE
- Medium
- GPU (GACS)
- Medium
- BMS
- High

#### Pick bandwidth billing by traffic shape

- By bandwidth
- High, steady: video
- By traffic
- Low: company site
- 95th percentile
- Bursty: big shop

#### Dedicated vs shared bandwidth

- Dedicated
- Shared
- Owned by
- Each EIP
- Many EIPs
- Pick when
- One must not affect another
- Peaks at different times

#### Database cost drivers

- Single node
- Low
- Primary/standby
- Highest
- SQL Server is the most expensive engine.

#### Cost tools in order

- Price Calculator
- estimate
- Tags
- owner, project
- Billing Center
- bills
- Cost Center
- analyze, budget

#### DR on cloud costs half

- Self-built DR
- 100%
- Huawei Cloud DR
- ~50%
- 3 years, 50 devices. SDRS DR compute is not billed while stopped.

#### E-commerce sizing by page views

- <100k
- <500k
- 500k+
- Anti-DDoS, WAF, scan
- ✓
- ✓
- ✓
- ECS, RDS, ELB, VPC
- ✓
- ✓
- ✓
- OBS, CDN, Auto Scaling
- ✓
- ✓
- DCS, DMS
- ✓

#### Right-size disks monthly

- Buy a year's maximum
- <50% used
- Buy this month, grow
- ~80% used
- Monthly billing with growth saves about 20–30%.

#### Cost design principles

- Cost-effective resources
- Right type, specs, serverless
- Match supply to demand
- No over-provisioning; scaling
- Spending awareness
- Track by team and product
- Optimize over time
- Review billing modes


### From the practice bank: spot, bandwidth, OBS, EVS, CAPEX/OPEX

What the practice questions test in this area, written as facts.

#### Spot instances

| | Good for | Bad for |
| --- | --- | --- |
| **Workload** | Batch, rendering, offline jobs, stateless web | Enterprise apps, core databases, steady portals |
| **Limits** | Big discount | Can be reclaimed; no flavor change, no billing conversion, no image at reclaim |

#### Bandwidth

- **Short spike on yearly bandwidth**: Buy a bandwidth add-on package.
- **Low average, rare bursts**: Bill by traffic.
- **Many ECSs going out**: NAT gateway SNAT shares one EIP.
- **NAT sizes (SNAT connections)**: Small 10k, medium 50k, large 200k, extra-large 1M.

#### OBS and disks

- **Free**: Inbound upload traffic.
- **Old data**: Lifecycle rule to Archive after a year.
- **Downloads**: Put CDN in front; cheaper and faster than OBS egress.
- **EVS at lowest cost**: General Purpose SSD usually meets mid-range IOPS and throughput targets.

#### CAPEX vs OPEX

| | CAPEX | OPEX |
| --- | --- | --- |
| **Is** | Capital spending up front | Ongoing running cost |
| **Examples** | Design, construction, hardware | Maintenance contracts, pay-per-use, power |

#### Cost tools

- **Cost Center**: Cost analysis, optimisation, reports, forecasts.
- **Cost tags**: Allocate cost per project.
- **DLI**: Pay per job ends idle-cluster cost.
- **DeH**: Fixed cost; ECSs on it free.

## Migration: four phases, seventeen steps, one tool per data type

23% of the written exam. Expect tool-choice, constraint and process-order questions.

### The 4-phase, 17-step process

- 1 · Survey and evaluate
- Service information collection
- Resource list review
- Risk assessment
- Migration policy evaluation
- 2 · Plan and design
- Cloud solution design
- Migration solution design
- Function and performance check
- Operation manual
- Implementation plan
- 3 · Implement
- Implementation discussion
- Cloud resource provisioning
- Data synchronization
- Service cutover
- 4 · Accept
- Monitoring
- Optimization
- Handover
- Acceptance
- Analyze each application three ways: by scenario (core or edge, max downtime), by association (dependencies, ports) and by layer (physical and logical topology). Every plan needs an emergency rollback.

#### 1 · Survey and evaluate

- Service information collection
- Resource list review
- Risk assessment
- Migration policy evaluation

#### 2 · Plan and design

- Cloud solution design
- Migration solution design
- Function and performance check
- Operation manual
- Implementation plan

#### 3 · Implement

- Implementation discussion
- Cloud resource provisioning
- Data synchronization
- Service cutover

#### 4 · Accept

- Monitoring
- Optimization
- Handover
- Acceptance

### Pick the tool by what you are moving

- Discover and assess
- MgC
- Collects resources, recommends sizes, TCO, migration workflows
- Whole servers
- SMS
- x86 physical or virtual to ECS; block-level, incremental sync
- Relational databases
- DRS
- Online migration with minimal downtime
- Database schema, heterogeneous
- UGO
- Converts schema and SQL to the target engine
- Object storage
- OMS
- From other clouds, or across regions or accounts; resumable
- Bulk data between many sources
- CDM
- Databases, Hadoop, files, warehouses, in batches
- Tens of terabytes, slow link
- DES
- Ship disks or a Teleport device to OBS
- Containers
- SWR + CCE
- Push images, deploy to Kubernetes

### Online or ship the disks?

- DES moves 10–100 TB on disks, or more on Teleport devices (60 or 120 TB). Real links rarely run at full speed, so the gap is wider.

### Keep the same IP addresses

- L2CG
- Layer 2 tunnel over Direct Connect or VPN: cloud and on-premises share a subnet
- Private NAT
- Maps overlapping CIDRs through a transit VPC
- Swap later
- Migrate on new IPs, then take over the old ones
- Migrate off-peak; use tools with resumable transfer. Network process: collect, design, build the migration network, cut over.

### Servers: SMS over IMS

- SMS
- Agent copies the running server; full copy then incremental sync; short cutover
- IMS
- Import an image; long service stop
- Quiz fact SMS is x86 to x86 only. It cannot move an x86 VM to a Kunpeng ECS.

### Databases: DRS for data, UGO for schema

- DRS
- Real-time migration, backup migration, real-time sync, data subscription, real-time DR
- UGO
- Heterogeneous moves, e.g. Oracle to GaussDB: profiles the source, converts schema and SQL
- Process: survey, implement, verify data, cut over.

### Containerize only what benefits

- Survey and evaluate
- Value vs difficulty
- Plan and design
- Model, image, storage, network
- Build and deploy
- Dockerfile, SWR, CCE
- Test and accept
- Function and scaling
- Trap Not every service must be containerized, and never store data locally in a container. Keep apps stateless: sessions to Redis, files to OBS.

#### Migrate in order of risk

- Dev and test
- first
- Common systems
- next
- Critical systems
- last

#### Downtime: offline vs online

- Offline
- downtime: copy everything
- switch
- Online (SMS, DRS)
- sync while running
- down
- Downtime = last incremental sync + cutover.

#### Gray cutover and rollback by DNS weight

- Start
- source 90%
- cloud 10%
- Ramp
- source 50%
- cloud 50%
- Done
- source 10%
- cloud 90%
- Roll back by moving the weights back; reverse-sync changed data with DRS.

#### Network migration, 4 steps

- Collect
- topology, security
- Design
- cloud network
- Build link
- whitelist, test with iperf
- Cut over
- test, then remove link

#### Which link for which source

- Your data center
- Direct Connect · VPN · EIP · L2CG
- Another cloud
- VPN · EIP
- Within Huawei Cloud
- VPC Peering · Cloud Connect; <2 ms in a region
- SMS Windows ports: 8899 · 8900 · 22
- SMS Linux ports: 8900 · 22

#### SMS: you do steps 1, 3 and 7

- 1 Install Agent
- you
- 2 Check
- SMS
- 3 Configure
- you
- 4 Commands
- SMS
- 5 System disk
- SMS
- 6 Data disks
- SMS
- 7 Launch
- you

#### SMS limits

- 320 MB
- Windows free space, partitions ≥600 MB
- 200 MB
- Linux root free space
- 40 GB
- temporary EVS disk; don't delete
- x86 only
- no Kunpeng target
- NTFS
- Ext2/3/4
- XFS
- VFAT
- Btrfs
- NFS or CIFS shares
- Back out of Huawei Cloud

#### SMS copy method

- Windows
- Linux
- Copies
- Valid blocks
- Files and folders
- Then
- Continuous incremental sync
- Continuous incremental sync

#### OMS never touches the source

- Not modified
- Not locked
- Not deleted
- Objects added after listing are skipped. Target is overwritten when size, encryption or newer time differ.

#### DES order lifecycle

- Order
- Ship disk
- 30-day limit
- Upload
- to OBS
- Verify
- Return
- 10–100 TB
- disks
- 60 / 120 TB
- Teleport
- AES-256
- plus GPS, lock

#### DRS: one hub, five jobs

- Real-time migration
- Backup migration (via OBS)
- Real-time sync
- Data subscription (e.g. Kafka)
- Real-time DR
- ▲ ▲ ▲ ▲ ▲
- DRS · full or full + incremental · MyISAM → InnoDB

#### UGO: heterogeneous schema

- Oracle 10g–12c
- source
- UGO
- profile, check, convert schema and SQL
- Target
- RDS MySQL/PostgreSQL, TaurusDB, GaussDB

#### CDM limits

- Can
- Cannot
- Speed
- Batch, limited incremental
- Real-time incremental (use DRS)
- Objects
- Tables
- Procedures, triggers, views

#### Three ways to containerize

- Whole monolith
- Effort
- Benefit
- Hot parts only
- Effort
- Benefit
- Microservices first
- Effort
- Benefit

#### Rebuild four things

- Model
- How parts connect
- Image
- Layered base images
- Storage
- Stateless: Redis, OBS, volumes
- Network
- Pod IPs, Services
- One process per container
- Merge similar commands
- Delete what you don't need
- Least-changed layers first

#### Network migration challenges

- Keep IPs
- unchanged after the move
- Performance
- stable, no loss, low latency
- Security
- encrypt in transit
- Smooth switch
- no service gap

#### DRS: homogeneous vs heterogeneous

- Homogeneous
- Heterogeneous
- Engines
- Same, e.g. MySQL → RDS for MySQL
- Different, e.g. Oracle → GaussDB
- Converts
- Little
- Data types, procedures, triggers
- Add
- —
- UGO for schema and SQL

#### CDM vs DRS scope

- CDM
- DRS
- Moves
- Tables
- Entire databases
- Skips
- Indexes, views
- —
- Bonus
- Loads DWS 10× faster than JDBC insert
- Real-time incremental

#### When SMS can't: use IMS

- VMDK
- VHD
- VHDX
- QCOW2
- RAW
- QED
- Import an image file of the server, or deploy apps on a public image. IMS images: public, private, shared, Marketplace.

#### UGO in six steps

- Profile
- source DB
- Recommend
- target + specs
- Check
- compatibility
- Estimate
- workload
- Convert
- schema
- Convert
- app SQL

#### Cloud databases are the default

- Cloud
- 75%
- On premises
- 25%
- Gartner forecast quoted in the course.

#### Path to cloud native

- Virtualization
- pool hardware
- Cloud
- self-service, elastic
- Cloud native
- containers, microservices

#### Migration cases

- Insurer IDC → DeC
- Survey, POC, decide, migrate: about 3 months
- Retailer from another cloud
- Prepare 2 weeks ahead; resources 2 days ahead; cut over in a window
- Private cloud → Huawei Cloud
- SMS for servers; overloaded OA and HR systems fixed


### From the practice bank: SMS, DRS, UGO, CDM, OMS, DES details and traps

What the practice questions test in this area, written as facts.

#### SMS ports on the target

| | Windows | Linux |
| --- | --- | --- |
| **Open** | 8899, 8900, 22 | 8900, 22 |

#### SMS facts

- **Agent**: Runs on the source server, not the target.
- **Level**: Windows: block level, used blocks only. Linux: block or file (file is more compatible).
- **Sources**: Physical x86, VMware, private clouds, AWS, even ECS to ECS. Not MIPS.
- **Changes**: Drivers and startup items. Keeps login method and password (key stays key).
- **Errors**: SMS.3205 = source file system not supported. NFS shares are not migrated.
- **Network breaks**: Resumes from the breakpoint; tasks can be paused.

#### Time estimate

- **500 GB**: at 20 Mbit/s
- **≈ 55 h**: raw transfer
- **≈ 27 h**: with ~50% compression (bank answer)

#### DRS vs UGO

| | DRS | UGO |
| --- | --- | --- |
| **Does** | Moves data online: full, incremental, full + incremental; sync; DR | Assesses and converts schemas and SQL |
| **Granularity** | Down to tables | Objects |
| **Heterogeneous** | Oracle → RDS MySQL or PostgreSQL | Uses a VPC endpoint to reach the source |
| **Tip** | Use a dedicated migration account; end the task after cutover | Run the assessment before the migration task |

#### Fallback after cutover

- **Reverse sync**: B → A incremental, or B → C full + incremental.
- **DR task**: Switch a DRS DR task to the reverse direction.
- **Do not**: Run full B → A over a database that already has the data.

#### CDM

- **For**: Batch big-data moves: Hadoop to DWS or MRS.
- **Hidden sources**: Agent in the source network pulls data.
- **Safety**: Transaction mode rolls back; dirty data archived; isolated instances; no data stored.
- **Not**: Stored procedures, triggers, views.

#### OMS

- **Sources**: Other clouds' object storage, or a list of public HTTP/HTTPS URLs.
- **Copies**: Latest object versions only; never deletes or locks the source; does not sync deletions.
- **Overwrites when**: Size or encryption differs.
- **Keep service up**: OBS back-to-source while migrating.

#### Offline and NAS paths

| | Use | When |
| --- | --- | --- |
| **DES disks** | Your own disks shipped | Tens of TB |
| **DES Teleport** | Huawei appliance | Hundreds of TB to PB |
| **CSG / obsutil / rclone** | Copy NAS or folders into OBS | Regular archiving |

#### Project flow

**Survey** sources, versions, data → **Assess** risks, dependencies → **Design** solution, runbook → **Migrate** resources → **Cut over** off-peak, rollback ready

#### Other migrations

- **Containers**: Harbor replicates to SWR; Velero backs up objects and volumes; image-sync tools for many images.
- **Overlapping IPs**: Private NAT or KYON, not re-addressing.
- **Oracle → PostgreSQL**: Each Oracle user schema becomes a schema in one database; split packages.

## O&M: five services, five questions

11% of the written exam. Ask which question you need answered, then pick the service.

### Optimizing a live system

- Collect
- Cloud Eye, configs, history
- Analyze
- Access, app and data layers
- Find risks
- Single points, hot spots, gaps in alarms
- Optimize
- Throttle, cache, split static content, HA, cost

#### Reading an APM topology

- Circle = service, segment = instance, colour = health. Arrows are calls.

#### Apdex score

- satisfied ×1
- tolerable ×0.5
- ×0
- Apdex = (satisfied + tolerable × 0.5) ÷ total. Here 0.80.

#### Log path

- Sources
- servers, services, APIs
- ICAgent
- shared with AOM
- LTS
- search, SQL, alarms
- OBS
- long-term dump

#### Cloud Eye keeps less detail for longer

- 1 minute
- 2 days
- 5 minutes
- 10 days
- 1 hour
- 155 days
- 1 day
- 5 years

#### CTS

- Console, API, services
- every action
- CTS
- 7 days free
- OBS
- keep forever
- SMN, FunctionGraph
- alert on key events

#### Alarm thresholds from the course

- RDS CPU
- 90% ×3 → major
- CCE node CPU
- 80% → critical

#### Monitoring optimization

- Analyze
- scenarios, past faults
- Collate
- existing rules
- Find gaps
- missing metrics
- Tune
- thresholds by load


### From the practice bank: Cloud Eye, AOM, APM, LTS, CTS facts

What the practice questions test in this area, written as facts.

#### Cloud Eye

- **No Agent**: Out-of-band metrics only (e.g. network in/out).
- **Agent faulty**: No heartbeat for about 3 minutes.
- **Agent shows not installed**: Fix the clock: point NTP at Huawei Cloud.
- **Website probes**: HTTP/HTTPS, TCP, PING. Not SSH.
- **Aggregation**: Max, min, average, sum, variance.
- **Alerts**: Cloud Eye + SMN for email and SMS.

#### AOM

- **ICAgent**: Automatic on CCE nodes, manual on ECS/BMS; works on other clouds too.
- **Logs**: Provided by LTS.
- **Workload looks abnormal**: Old ICAgent or node clock skew.
- **Model mapping**: ECS = host.

#### APM

- **Probes**: Java bytecode, non-intrusive. Does not support C.
- **Counts instances**: Not databases or external HTTP calls it observes.
- **Apdex**: Close to 1 = healthy; grey = not called.
- **Topology**: Click a faulty node to see failed traces and parameters.

#### APM latency maths (A → B → C)

- **Ta**: A overall
- **Ta − Tb1 − Tb2 − Tc**: A own time
- **Tb1 + Tb2 + Tc**: B overall
- **Tb1 + Tb2**: B own time

#### LTS

- **Units**: Log group holds log streams; transfer is set per stream.
- **Transfer**: To OBS or DIS; needs OBS permissions; does not delete logs.
- **Transfer fails**: Bucket policy wrong or bucket deleted.
- **No logs**: ICAgent missing, wrong path, path already used by AOM.

#### CTS

- **Who created the ECS**: Find the createServer event.
- **Console history**: Recent 7 days; transfer to OBS to keep more.
- **Bucket class**: Standard, not Archive.
- **Key operations**: Notify through SMN.

## Enablement: cloud native, AI and data

14% of the written exam: AI, big data and cloud-native services.

### Cloud native means five things

- Containers
- Share the OS kernel; start in seconds. Not KVM-based.
- Microservices
- Small parts, upgraded and scaled alone
- Service mesh
- Traffic and governance outside the code
- Immutable infra
- Replace, don't patch
- Declarative API
- State the goal; Kubernetes reaches it

### Huawei Cloud container family

- CCE
- Managed Kubernetes clusters; you run nodes
- CCI
- Serverless containers: no nodes, pay per use, burst capacity
- SWR
- Image repository
- ServiceStage
- App hosting and microservice platform

### ROMA connects systems

- FDI
- Data integration
- APIC
- API integration
- MQS
- Message integration
- LINK
- Device integration (IoT)

### AI and big data

- ModelArts
- One-stop AI development; developers can publish models to its AI market
- DataArts Studio
- The core of data enablement: integrate, develop, govern
- MRS · DWS
- Hadoop-style big data · data warehouse
- CSS · GES
- Search · graph analytics

#### Kubernetes control plane

- kubectl / API
- API server
- etcd
- Controller manager
- Scheduler
- declare the goal ▼ Kubernetes reaches it
- Nodes · pods

#### CCE vs CCI

- CCE
- CCI
- Nodes
- You see and manage
- None
- Isolation
- Container
- VM-level
- Best for
- Steady services
- AI, genomics, bursts

#### Microservice stack

- CSE
- Microservice engine: Java, Go, Spring Cloud, Dubbo
- ASM
- Istio mesh: canary, blue-green, A/B
- MCP
- Clusters across clouds: share, DR, migrate

#### ROMA Connect hub

- LINK
- devices
- FDI
- data
- APIC
- APIs
- MQS
- messages
- ▼
- ROMA: Relationship, Open, Multi-cloud, Any-connect
- Factory: build
- Connect: integrate
- Exchange: share

#### ModelArts pipeline

- Data
- label, manage
- Train
- GPU or Ascend
- Manage
- versions
- Deploy
- cloud, edge, HiLens
- Traditional AI project
- 1–3 months
- ModelArts Pro suite
- 1–7 days

#### Big data stack

- DataArts Studio: integrate · develop · govern
- MRS
- Hadoop, Spark
- DLI
- serverless SQL
- DWS
- warehouse
- CSS
- search
- GES
- graph
- OBS data lake (HDFS-compatible)
- 400 TB
- moved in 1 week, no downtime

#### AI service map

- ModelArts
- build models
- HiLens
- device AI; skill in 10 min
- VIAS
- video analysis
- GES · KG
- graphs, knowledge
- OCR
- Image recognition, search, moderation
- NLP
- Speech (SIS) · bots (CBS)

#### Voice service chain

- CEC
- takes the call
- SIS
- speech → text
- NLP
- intent
- GES / KG
- find answer
- TTS
- reply by voice

#### Graph vs knowledge graph

- GES
- Knowledge Graph
- Stores
- Vertices and edges (EYWA engine)
- Entities and meanings
- Used for
- Social links, risk, logistics
- Q&A, search, inference
- Case
- Social app: billions of vertices
- Tax policy chatbot

#### Big data path

- Collect
- LTS, DIS, IoTDA, CDM, DRS
- Store and analyze
- MRS, DLI, DWS, CSS
- Show
- DLV dashboards
- Data zones: raw → standardized → theme → service.

#### Big data services in numbers

- Serverless
- DLI: Spark, Flink, openLooKeng
- ANSI SQL 2003
- DLI SQL
- 10 PB
- DWS scale
- +50%
- DWS on Kunpeng vs x86
- 200+
- CSS Elasticsearch nodes
- 14 years
- DataArts governance method

#### DWS architecture

- Applications
- CN: access nodes
- GTM: distributed transactions
- DN
- DN
- DN
- Fully parallel; compute and storage scale separately.

#### Cloud native milestones

- 2015
- CNCF, OCI
- 2017
- K8s standard
- 2018
- 80% use containers
- 2020
- 300M+ in production


### From the practice bank: Kubernetes objects, Docker, big data components, AI services

What the practice questions test in this area, written as facts.

#### Kubernetes objects

| | Does | Trap |
| --- | --- | --- |
| **Pod** | Smallest unit; can hold several containers | Short-lived; stays on its node until deleted |
| **Deployment** | Creates a ReplicaSet, which creates Pods | Not the Service definition |
| **StatefulSet** | Stable names and headless Service DNS | Use for databases |
| **DaemonSet** | One Pod per node: monitoring agents | Not recreated elsewhere |
| **Job / CronJob** | Run to completion / on schedule | Never Tomcat |
| **Service / Ingress** | Stable access / HTTP routing | Ingress needs a controller |

#### Probes and rollouts

- **Liveness**: Restarts a hung container (JVM alive, app dead).
- **Readiness**: Stops traffic only.
- **Rolling update**: maxSurge and maxUnavailable can't both be 0.
- **Recreate**: Faster when downtime is fine.

#### Docker and CCE

- **Isolation**: Namespaces isolate; cgroups limit. Set limits.
- **Images**: docker build makes them; docker save only exports.
- **Kernel**: Containers share the host kernel.
- **SWR pull secret**: default/default-secret.
- **Hibernation**: Stops master billing; stop nodes yourself.
- **CCI**: Serverless, Kata containers on a hypervisor.

#### Big data stack

**Collect** Flume, Kafka, DIS → **Store** HDFS, HBase, OBS → **Compute** MapReduce, Spark, Flink, Storm → **Analyse** Hive, MLlib, DLI → **Schedule** Yarn

#### Pick the data service

- **Full-text, fuzzy search**: CSS.
- **Millisecond lookups on PB**: HBase / CloudTable.
- **Relationships, fraud**: GES.
- **Serverless SQL/Spark/Flink**: DLI (not Storm).
- **Real-time streams**: DIS; parallel readers; keeps data 24 h–7 days.
- **HDFS**: One writer per file, blocks, bad for many small files.

#### AI services

- **ModelArts**: Team, intelligent and manual labelling; data in OBS; console, API or SDK.
- **ModelArts Pro**: Industry suites built on ModelArts.
- **HiLens**: Skills on edge devices; external IP cameras supported.
- **OCR**: One image per call: ID card front + back = 2 calls.
- **Knowledge graph**: Entities, relationships, attributes.
- **ROMA Connect**: FDI data, APIC APIs (needs EIP from outside), MQS messages, LINK devices.

## Industry practices: finance and gaming

16% of the written exam. Both scenarios reuse the five design qualities.

### Insurance and finance

- Need
- Continuity, compliance, data security
- FinTech Cloud
- Dedicated resources (DeC): own compute, storage, accounts
- DR
- SDRS cross-AZ, RPO 0; cross-cloud DR from your data center; two sites, three centers
- Hybrid hosting
- Servers that can't move are hosted and linked privately
- Database migration: evaluate, rebuild, rehearse, verify, migrate, switch over.

### Gaming

- Anti-DDoS · AAD
- WAF
- CDN for updates
- ▼
- Lobby servers
- Game servers, Auto Scaling, across AZs
- ▼
- Redis cluster
- DB primary/standby
- OBS logs, images
- Four needs: stability, scalability, security, performance. Latency-tolerant games can centralize; real-time battles need servers near players.

#### Find the DR balance point



#### Insurance availability levels

- Basic
- HA for key systems
- Enhanced
- Same-city DR center
- Advanced
- Remote DR, distributed active-active

#### FinTech Cloud

- Dedicated
- Own compute (DCC) and storage (DSS)
- Isolated
- Physical isolation, own accounts
- Hybrid hosting
- Servers that can't move, linked privately

#### Insurance results

- 40–60%
- lower running cost
- 2–3 weeks
- to migrate
- Millions
- QPS on TaurusDB
- RPO 0
- SDRS cross-AZ

#### Where to put game servers

- Latency-tolerant
- One central cluster
- ▲ ▲ ▲
- Players from many regions
- Real-time battles
- Zone near CN
- Zone near SEA
- ▲ ▲
- Local players
- Local players

#### Game data safety

- RPO 0
- RDS
- ≤30 s
- RDS RTO
- Minutes
- new TaurusDB read replica

#### DDoS escalation for games

- Small attack
- native Anti-DDoS
- Volumetric
- switch DNS
- AAD
- high-defence IP

#### Game analytics pipeline

- Clients, servers, stores
- events
- DIS
- ingest
- DLI
- analyze
- Results
- retention, revenue, player groups

#### Insurance process

- Develop
- product
- Acquire
- customers
- Underwrite
- and issue
- Service
- changes
- Claim
- report, assess, pay

#### TaurusDB for insurers

- 7×
- MySQL performance
- 1 + 15
- primary + read replicas
- 128 TB
- storage
- 10 s
- RTO
- 0
- RPO, cross-AZ

#### Insurance tech in each phase

- Cloud
- fast launch, channel links
- Big data
- pricing, marketing, anti-fraud
- AI
- auto underwriting, claims bots
- Blockchain
- credit checks, trust

#### Gaming quiz: all true

- Integrated hardware and software
- End-to-end protection
- DevCloud fast release
- Separate rendering for heavy apps

#### Game availability fix

- Before
- After
- Game zone
- One ECS: single point of failure
- ECS group anti-affinity behind ELB
- Scale
- 400+ servers merged over time
- Auto Scaling across AZs

#### Game data collection

- Clients
- iOS, Android, web, H5
- Agents
- Agent, Flume, Logstash
- DIS
- real-time pipeline
- DLI, DWS
- analyze


### From the practice bank: government cloud, insurance options, gaming patterns

What the practice questions test in this area, written as facts.

#### Government cloud models

| | Strength | Fits |
| --- | --- | --- |
| **Government builds** | Most control | Well-funded cities |
| **Rent carrier public cloud** | Cheapest | Portals, no sensitive data |
| **Rent carrier dedicated cloud** | Security, fast start, joint O&M | Limited budget, sensitive data |
| **Joint build, instalments** | Low upfront cost | Spread spending |

#### Government isolation

- **VLAN**: Layer 2.
- **VRF**: Layer 3 per tenant.
- **Firewall VSYS**: Per tenant control.
- **Logical platforms**: Data apps, sharing and exchange, basic shared, unified management.

#### Insurance cloud options

| | What is dedicated | Cost |
| --- | --- | --- |
| **Financial zone** | Shared within a compliant zone | Lowest |
| **Dedicated resources** | Compute (DCC/BMS) and storage (DSS, DESS) | Middle |
| **Full-stack dedicated** | Everything, control plane too | Highest |

#### Insurance must-knows

- **New insurer**: Financial zone + security consulting + full security products; never single AZ.
- **Hybrid hosting**: Old devices hosted, ManageOne manages all pools.
- **Marketing**: Big data for agents, precision and cross-selling.

#### Gaming patterns

- **Updates**: OBS origin + CDN.
- **Data**: Redis leaderboards and chat; document DB for player data; MySQL-compatible for accounts.
- **Overseas players**: Cloud Connect to the game region.
- **Floods**: Advanced Anti-DDoS.
- **Client testing**: Cloud Phone instead of emulators.
- **Images**: SWR pipeline, not Docker Hub.

#### Game scaling triggers

| | Periodic | Metric |
| --- | --- | --- |
| **Use for** | Known events and daily peaks | Launch surges, unknown spikes |
| **Example** | Add instances 12:00 on event day | Add when CPU/memory > 70% |

## Short-answer drills

The written exam includes short-answer questions. These come from the course's own quizzes and discussions. Say the answer, then check it against the outline.

### What should a CIO prioritize when moving to the cloud?

- Strategy
- Organization
- Risk
- Finance (TCO)
- Technology
- Frame it with 5W1H: why, who, what, where, when, how.

### Name the application scenarios of KYON.

- Plan
- Move without changing the network: private NAT
- Migrate
- Keep server IPs: L2CG
- Integrate
- Load-balance cloud and on-premises: hybrid ELB
- Integrate
- On-premises apps use cloud services: VPC Endpoint

### What security worries do customers raise, and how do you answer them?

- Area
- Worry
- Answer
- Visibility
- Can't see it
- Shared responsibility; CTS, Cloud Eye, SecMaster
- Control
- Can't control it
- IAM least privilege; CBH as the only O&M path
- Attacks
- DDoS, web, hosts
- Anti-DDoS, WAF, HSS
- Data
- Leaks
- Encryption, DSC, DBSS masking
- Rules
- Compliance
- DJCP (MLPS), ISO 27001, 3CS

### Why and how do you optimize a cloud architecture?

- Collect
- events, Cloud Eye, configs
- Analyze
- access, app, data layers
- Optimize
- performance, HA, scale, security, cost

### How does a cloud database differ from a traditional one?

- Traditional
- Cloud
- Buy
- Servers, licences, room
- Pay only for instances
- HA
- Build primary/standby yourself
- Built in, cross-AZ
- Scale
- New hardware
- Minutes, one click
- People
- DBA-heavy
- Managed backups, patches

### How do you choose a DR design?

- Data-level
- RTO days
- Application-level
- RTO hours
- Service-level
- RTO minutes
- Pick the level where downtime loss and DR cost balance; never just the lowest RPO and RTO.

### Migrating a 10 TB core database with under 6 hours of downtime: what matters?

- Online sync with DRS
- Full + incremental
- Cut over off-peak
- Verify data before switch
- Rollback by reverse sync
- Downtime = last incremental sync + cutover, so the bulk copy happens while services run.

### Which steps make up a cloud migration?

- 4
- phases
- 17
- steps
- ~50%
- of effort is project management
- Survey and evaluate → plan and design → implement → accept.

## Services: read the need, name the service

- Run your own Kubernetes worker nodes, managed control plane → **CCE**

- Run containers with no nodes to manage → **CCI**

- Spread traffic across servers and AZs → **ELB**

- Add or remove ECSs by alarm or schedule → **Auto Scaling**

- Cache hot data and sessions → **DCS**

- Smooth peaks with an async queue → **DMS**

- Shard a MySQL database horizontally → **DDM**

- Zero-data-loss DR for ECS across AZs → **SDRS**

- Back up servers and disks → **CBR**

- Find which microservice call is slow → **APM**

- Search and store application logs → **LTS**

- Monitor CPU, memory and set alarm rules → **Cloud Eye**

- See who deleted a security group rule → **CTS**

- Block SQL injection on a website → **WAF**

- Protect cloud hosts from intrusion → **HSS**

- Audited operator access to servers → **CBH**

- Private line from data center to cloud → **Direct Connect**

- Connect VPCs across regions → **Cloud Connect**

- Keep IPs while migrating at Layer 2 → **L2CG**

- Assess and plan a whole migration → **MgC**

- Convert Oracle schema to GaussDB → **UGO**

- Move 80 TB with a slow link → **DES**

- Copy buckets from another cloud → **OMS**

- Batch-move Hadoop and DB tables → **CDM**

- Map overlapping CIDRs → **Private NAT gateway**

- Edge racks on customer premises → **IES**

- Audit and mask database SQL → **DBSS**

- Find sensitive data and mask it → **DSC**

- Hide origin behind a high-defence IP → **AAD**

- Security operations and playbooks → **SecMaster**

- Find slow SQL statements → **DAS**

- Serverless Spark or Flink SQL → **DLI**

- Integrate data across systems → **ROMA FDI**

- Canary and blue-green releases → **ASM**

## Pairs the exam likes to swap

- **RPO: data you can lose** vs **RTO: downtime you can take**

- **Backup: recovers data** vs **DR: takes over service**

- **Scale up: bigger node** vs **Scale out: more nodes**

- **HPA: adds pods** vs **CA: adds nodes**

- **Security group: per ECS, rules combine** vs **Network ACL: per subnet, priority wins**

- **SMS: copy a live server** vs **IMS: import an image, long stop**

- **DRS: moves data** vs **UGO: converts schema**

- **OMS: object storage only** vs **CDM: many source types**

- **CCE: you have nodes** vs **CCI: serverless**

- **Cloud Eye: resource metrics** vs **CTS: operation audit**

- **APM: call traces** vs **LTS: logs**

- **VPN: cheap, over internet** vs **Direct Connect: private line**

- **VPC Peering: VPCs in one region** vs **Cloud Connect: across regions**

- **HA: one component fails** vs **DR: a site fails**

- **Cold standby: DR apps stopped** vs **Hot standby: running, not serving**

- **Data-level DR: RTO days, cheapest** vs **Service-level DR: RTO minutes, dearest**

- **Throughput: requests per second** vs **Latency: time per request**

- **IEC: metro edge** vs **IES: racks on your site**

- **SMS Windows: block-level** vs **SMS Linux: file-level**

- **Dedicated bandwidth: one EIP each** vs **Shared bandwidth: many EIPs share**

- **Anti-DDoS: free, per EIP** vs **AAD: high-defence IP**

## Quiz: spot the trap

Full practice bank (private, only you can open it): [HCIE practice test](https://claude.ai/artifact/QTopkbAcurciK5TiCbbwBg). 738 questions in English, an explanation for every option, grouped by the sections above.

Practice questions written from the course content, several based on its chapter quizzes. 0 of 32 answered

- **1. Every server must move to the cloud for digital transformation. True?** True / False

- **2. Which tools are needed for a typical migration of servers, objects and bulk data?** SMS, OMS, CDM / DDM, DCS, ELB / APM, LTS, CTS

- **3. Can SMS move an x86 VM to a Kunpeng ECS?** Yes / No

- **4. When OMS syncs a bucket, are objects deleted at the source deleted at the target?** Yes / No

- **5. Which DRS functions exist?** Only real-time migration / Migration, backup migration, sync, subscription, DR / Schema conversion only

- **6. Should all services be containerized because containers start fast?** Yes / No

- **7. Which is wrong for containerized apps?** Build verified base images / Keep front ends stateless / Store data locally in the container

- **8. A DR design must reach the lowest possible RPO and RTO. True?** True / False

- **9. Which services raise throughput and cut latency?** DCS, DMS, DDM / ELB only / VPC and EIP

- **10. Which does NOT affect running cost?** ECS specs / EVS disk type / VPC subnet size

- **11. A test runs for 2 weeks. Best billing mode?** Pay-per-use / Monthly / Yearly

- **12. Is container technology based on KVM virtualization?** Yes / No

- **13. Can Auto Scaling adjust EIP bandwidth?** Yes / No, only ECS count

- **14. How many read replicas can one RDS instance have?** 2 / 5 / 10

- **15. ECS groups with anti-affinity plus auto recovery: what happens if a host fails?** ECSs restart with cold migration / Data is lost / Nothing until manual action

- **16. What can steer users to a specific healthy AZ?** GSLB or DNS / Security groups / CBR

- **17. Customer wants RPO 0 for ECS across two AZs at low cost. Which service?** CBR / SDRS / OMS

- **18. The minimum unit of application cloud migration is:** The application / The application instance / The physical server

- **19. Which ways can link an on-premises OA system to Huawei Cloud for migration?** VPN, EIP or L2CG / Only Direct Connect / Huawei staff upload your image

- **20. Which ROMA component integrates data?** LINK / FDI / APIC

- **21. Which is NOT part of the e-commerce precision-marketing solution in the course?** MRS / DWS / GES

- **22. Security group conflicting rules are:** Combined and applied together / Decided by highest priority

- **23. Can SMS migrate a Huawei Cloud ECS back to your data center?** Yes / No, export an image instead

- **24. After OMS finishes, what happens to the source bucket?** Objects are deleted / Objects are locked / Nothing: left unchanged

- **25. Which EIP should be the only one bound in a secure design?** On the CBH bastion / On every web server / On the database

- **26. Same-city HA/DR in the course is within:** ≤100 km / ≥800 km / 1,000+ km

- **27. Which is a serverless big data service?** MRS / DLI / DWS

- **28. Which service turns speech into text in the voice chain?** SIS / TTS / CEC

- **29. TaurusDB supports one primary and up to how many read replicas?** 5 / 15 / 32

- **30. CDM migrates:** Tables only / Entire databases with views / Real-time increments

- **31. Which image format can IMS import?** QCOW2 / DOCX / ISO 27001

- **32. The three core protections are:** Anti-DDoS, WAF, HSS / VPN, NAT, EIP / CTS, LTS, AOM
