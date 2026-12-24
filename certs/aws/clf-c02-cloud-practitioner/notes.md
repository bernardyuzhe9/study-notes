# CLF-C02 AWS Certified Cloud Practitioner

Status: passed (Jul 2026). Visual page: index.html in this folder.

The broadest AWS exam: what the cloud is, which service does which job, who is responsible for what, and how you pay. Most questions are “which service?”, so these notes are built around **pickers**: if the question says X, the answer is Y.

## Cloud concepts

Why cloud at all: rent instead of buy, scale on demand, and go global in minutes.

### Six advantages of cloud computing

- **CAPEX → OPEX**: Pay on demand, don’t own hardware; lower TCO
- **Economies of scale**: AWS buys at scale, prices fall
- **Stop guessing capacity**: Scale on measured usage
- **Speed and agility**: Resources in minutes, not weeks
- **No data-center spend**: Stop racking and powering servers
- **Go global in minutes**: Use AWS Regions worldwide

### Five characteristics of cloud computing

**On-demand self service** (no human at the provider) → **Broad network access** (any client, over the network) → **Multi-tenancy, pooling** (shared hardware, isolated tenants) → **Rapid elasticity** (acquire and release fast) → **Measured service** (pay for what you use)

### Service models: who manages what

| Layer | On-premises | IaaS (EC2) | PaaS (Elastic Beanstalk) | SaaS (Rekognition, Gmail) |
|---|---|---|---|---|
| Applications | You | You | You | AWS |
| Data | You | You | You | AWS |
| Runtime, middleware | You | You | AWS | AWS |
| OS | You | You | AWS | AWS |
| Virtualization, servers, storage, network | You | AWS | AWS | AWS |

### Deployment models

- **Private cloud**: One organization; full control and security for sensitive apps
- **Public cloud**: Owned and run by AWS, delivered over the internet
- **Hybrid cloud**: Keep some servers on premises, extend to the cloud

### Four pricing models

1. **Pay as you go**: pay for what you use, stay agile
2. **Save when you reserve**: RIs, Savings Plans, reserved DB capacity
3. **Pay less by using more**: volume discounts, e.g. S3 tiers
4. **Pay less as AWS grows**: AWS passes savings on

### Deeper detail

**Pricing basics**

- You pay for **compute** (time), **storage** (data stored) and **data transfer OUT** of the cloud.
- Data transfer **into** AWS is free.
- New accounts: up to $200 credits; Free Plan ends after 6 months or when credits run out; Always Free services (Lambda 1M requests/month, DynamoDB 25 GB).

**Scalability words**

- **Vertical** = bigger instance (databases). **Horizontal** = more instances (web tiers).
- **Elasticity** = scale automatically with load and pay per use.
- **Agility** = new resources in minutes (not a scalability word).
- **High availability** = run in at least 2 AZs.

## Global infrastructure

Regions hold AZs; AZs hold data centers; edge locations bring content close to users.

### From biggest to smallest

1. **Region**: a cluster of data centers, e.g. us-east-1; most services are Region-scoped
2. **Availability Zone**: usually 3 per Region (min 3, max 6); one or more discrete data centers with separate power and networking
3. **Data center**: inside an AZ
4. **Edge location / PoP**: 400+ points of presence for CloudFront and Route 53

### How to choose a Region

- **Compliance**: Data governance and legal rules come first
- **Proximity**: Lower latency to users
- **Service availability**: Not every service is in every Region
- **Pricing**: Varies by Region

### Global services vs Region services

| Global | Region-scoped |
|---|---|
| IAM | EC2 (IaaS) |
| Route 53 (DNS) | Elastic Beanstalk (PaaS) |
| CloudFront (CDN) | Lambda (FaaS) |
| WAF | Rekognition (SaaS) |

### Going global: which service?

- Cache content at the edge, faster downloads worldwide → **CloudFront**
- Speed up uploads into one S3 bucket → **S3 Transfer Acceleration**
- Improve global app availability with anycast IPs, no caching → **Global Accelerator**
- AWS racks in your own data center → **Outposts**
- Ultra-low latency inside 5G networks → **Wavelength**
- Compute close to users in a metro area → **Local Zones**
- DNS and routing policies → **Route 53**

### Deeper detail

**Route 53 routing policies**

- **Simple**: no health checks.
- **Weighted**: split traffic by %.
- **Latency**: lowest-latency Region.
- **Failover**: primary and DR with health checks.

**CloudFront vs Cross-Region Replication**

- CloudFront: global edge cache, TTL-based, for **static** content everywhere.
- S3 CRR: full copy in another Region, near real-time, read-only, for **dynamic** content needing low latency in a few Regions.

## IAM and identity

IAM is global. Users go in groups, policies are JSON, and you grant least privilege.

### IAM building blocks

- **Root user**: Created with the account; lock it away, don’t use it daily
- **Users**: One per person; can be in many groups
- **Groups**: Contain users only, not other groups
- **Policies**: JSON documents: Effect, Action, Resource, Principal
- **Roles**: Permissions for AWS services (e.g. EC2 role) or federated users

### Three ways to reach AWS

| Method | Protected by |
|---|---|
| Management Console | Password + MFA |
| CLI | Access keys |
| SDK (code) | Access keys |
| CloudShell | Your console login |

### Advanced identity: which service?

- Temporary credentials → **STS**
- Sign-in for users of your web or mobile app → **Cognito**
- Microsoft Active Directory on AWS → **Directory Service**
- One login for many accounts and business apps → **IAM Identity Center**
- Who has access to my resources from outside? → **IAM Access Analyzer**
- List every user and credential status → **IAM Credentials Report**
- Which services a user actually used → **IAM Access Advisor**

### Deeper detail

**Best practices**

- Don’t use root except for account setup.
- One physical user = one IAM user; never share.
- Assign users to groups, permissions to groups.
- Strong password policy and MFA.
- Roles for AWS services; access keys only for CLI/SDK.
- Audit with Credentials Report and Access Advisor.

**Root-only tasks**

- Change account settings (name, email, root password).
- Close the AWS account.
- Change or cancel the support plan.
- Register as a Reserved Instance Marketplace seller.

**MFA devices**

- Virtual MFA app.
- U2F security key (YubiKey).
- Hardware key fob.

## Compute

EC2 is rented virtual servers. How you buy them is the most tested cost topic.

### EC2 purchasing options: discount vs On-Demand

- **Spot**: up to 90% (can be interrupted; batch, analysis)
- **Reserved Instances**: up to 72% (1 or 3 years, fixed attributes)
- **Savings Plans**: up to 72% (commit $/hour for 1 or 3 years)
- **Convertible RI**: up to 66% (can change family, OS)
- **On-Demand**: list price (no commitment, per second)

### Pick the purchasing option

- Short, unpredictable, can’t be interrupted → **On-Demand**
- Steady database for 3 years → **Reserved Instance**
- Flexible across size and OS, commit to spend → **Savings Plan**
- Batch job that tolerates interruption → **Spot**
- BYOL per-socket licence or strict compliance → **Dedicated Host**
- Hardware not shared with other customers → **Dedicated Instance**
- Guarantee capacity in one AZ, no discount → **Capacity Reservation**

### EC2 instance families

- **General purpose (t, m)**: Balanced: web servers, code repos
- **Compute optimized (c)**: Batch, HPC, gaming, ML inference
- **Memory optimized (r, x)**: In-memory databases, real-time big data
- **Storage optimized (i, d)**: OLTP, data warehouses, high local IOPS

### Other compute: which service?

- Run Docker containers, you manage EC2 → **ECS**
- Containers with no servers to manage → **Fargate**
- Store Docker images → **ECR**
- Managed Kubernetes → **EKS**
- Event-driven functions, up to 15 min → **Lambda**
- Turn Lambda into a REST API → **API Gateway**
- Long batch jobs on EC2/Spot → **AWS Batch**
- Simple VPS with fixed monthly price, no AWS skills → **Lightsail**

### Deeper detail

**EC2 basics**

- Configure: OS, CPU, RAM, storage (EBS, instance store), network, security group, **user data** (bootstrap script, runs once as root).
- Linux/Windows billed per second after the first minute.
- Classic ports: 22 SSH/SFTP, 21 FTP, 80 HTTP, 443 HTTPS, 3389 RDP.

**Security groups**

- Firewall around EC2: **allow rules only**, stateful.
- Inbound blocked and outbound allowed by default.
- Can reference other security groups; a timeout usually means a security group issue.

**Lambda**

- Pay per request and duration; 1M requests and 400,000 GB-seconds free per month.
- Up to 10 GB RAM; more RAM also gives more CPU and network.
- Triggered by events or on a schedule (EventBridge).

## Storage

Block for one instance, file for many, object for everything else.

### Block, file or object?

| Service | Type | Scope | Use when |
|---|---|---|---|
| EBS | Block | One AZ, usually one instance | Boot and data disk for EC2; snapshots to move across AZ |
| Instance store | Block (ephemeral) | The host | Very high IOPS cache; lost on stop |
| EFS | File (NFS, Linux) | Multi-AZ, many instances | Shared files; EFS-IA cuts cost |
| FSx for Windows / Lustre | File | Managed | SMB and AD / HPC |
| S3 | Object | Region, global namespace | Backups, data lakes, static websites |

### S3 storage classes (all 11 nines durability)

| Class | Availability | Min duration | Use |
|---|---|---|---|
| Standard | 99.99% | None | Frequently accessed |
| Intelligent-Tiering | 99.9% | None | Unknown patterns, no retrieval fee |
| Standard-IA | 99.9% | 30 days | Backups, DR |
| One Zone-IA | 99.5% | 30 days | Re-creatable copies; lost if AZ lost |
| Glacier Instant | 99.9% | 90 days | Once a quarter, ms access |
| Glacier Flexible | 99.99% | 90 days | Expedited 1–5 min, Standard 3–5 h, Bulk 5–12 h |
| Glacier Deep Archive | 99.99% | 180 days | Standard 12 h, Bulk 48 h |

### Hybrid and storage: which service?

- On-premises apps use cloud storage → **Storage Gateway**
- Ship TBs offline → **Snowball (Snow Family)**
- Single-digit-ms S3 in one AZ → **S3 Express One Zone**
- Copy a bucket to another Region → **S3 Cross-Region Replication**
- Move objects to cheaper classes over time → **S3 Lifecycle rules**
- Who can reach my buckets from outside? → **IAM Access Analyzer for S3**

### Deeper detail

**S3 security**

- User-based: IAM policies. Resource-based: **bucket policies** (most common), ACLs.
- Block Public Access is on by default.
- Encryption: server-side is default; client-side means you encrypt before upload.
- Versioning protects against deletes and overwrites; needed for replication.

**EBS and AMI**

- EBS is a network drive locked to one AZ; snapshot it to copy across AZs or Regions.
- Delete on Termination: on for root volume by default.
- AMI = image to launch instances; EC2 Image Builder automates AMI creation and testing.

**Shared responsibility for storage**

- AWS: infrastructure, replication, hardware.
- You: encryption, bucket policies, versioning, backups, data in the instance store.

## Databases and analytics

Choose by data shape and access pattern. Managed means AWS patches and backs up.

### Which database?

- Relational, MySQL/PostgreSQL/Oracle/SQL Server → **RDS**
- Cloud-native relational, 5x MySQL speed → **Aurora**
- Key-value, single-digit ms, serverless → **DynamoDB**
- Microsecond cache in front of DynamoDB → **DAX**
- In-memory cache (Redis, Memcached) → **ElastiCache**
- Data warehouse, OLAP, columnar → **Redshift**
- Hadoop / Spark big data clusters → **EMR**
- SQL on files in S3, serverless → **Athena**
- Dashboards and BI → **QuickSight**
- MongoDB-compatible documents → **DocumentDB**
- Graph: social networks → **Neptune**
- Time series → **Timestream**
- ETL and data catalog → **Glue**
- Migrate a database with little downtime → **DMS**

### RDS resilience options

- **Read replicas**: Scale reads; up to 15; writes go to the primary
- **Multi-AZ**: Standby in another AZ for failover; not for reads
- **Multi-Region read replicas**: DR and local reads in other Regions

### Deeper detail

**Shared responsibility for RDS**

- AWS: OS patching, hardware, automated backups, Multi-AZ failover.
- You: security groups, users and permissions, encryption choice, public access settings.
- You cannot SSH into RDS instances.

**Relational vs NoSQL**

- Relational: tables, joins, SQL, fixed schema.
- NoSQL: flexible schema, scale out, e.g. JSON documents, key-value, graph.

**DynamoDB**

- Fully managed, serverless, replicated across 3 AZs.
- Global Tables: active-active across Regions.
- Standard and Infrequent Access table classes.

## VPC and networking

A VPC is your private network in a Region. Subnets live in one AZ.

### Inside a VPC

**Internet Gateway** (public subnets reach the internet) → **Public subnet** (load balancers, bastions) → **NAT Gateway** (private subnets go out, nothing comes in) → **Private subnet** (app servers, databases)

### Security group vs network ACL

|  | Security group | Network ACL |
|---|---|---|
| Level | Instance (ENI) | Subnet |
| Rules | Allow only | Allow and deny |
| State | Stateful | Stateless |
| Evaluation | All rules | In number order, first match |
| Block one IP? | Can’t | Yes |

### Connecting things: which service?

- Connect two VPCs privately (not transitive) → **VPC Peering**
- Reach S3/DynamoDB privately → **Gateway VPC Endpoint**
- Reach other AWS services or a SaaS privately → **Interface Endpoint / PrivateLink**
- Encrypted tunnel over the internet to on-premises → **Site-to-Site VPN**
- Private physical line, takes a month+ → **Direct Connect**
- Laptop into a VPC → **Client VPN**
- Hub for thousands of VPCs and on-premises → **Transit Gateway**
- Capture IP traffic info for troubleshooting → **VPC Flow Logs**

### Deeper detail

**Elastic IP**

- A fixed public IPv4 you own until you release it.
- Charged for every public IPv4.

**Load balancing and scaling**

- **ALB**: HTTP/HTTPS, layer 7. **NLB**: TCP/UDP, millions of requests, layer 4. **GWLB**: layer 3, third-party appliances.
- Auto Scaling Group: min, desired, max; replaces unhealthy instances.
- Scaling: manual, simple/step, target tracking (e.g. CPU 40%), scheduled, predictive (ML).

## Security and compliance

AWS secures the cloud; you secure what you put in it. Then pick the right security service.

### Shared responsibility model

| AWS: security OF the cloud | You: security IN the cloud |
|---|---|
| Hardware, global infrastructure | Customer data |
| Managed service operations (S3, DynamoDB, RDS patching) | Guest OS patches on EC2 |
| Physical security of data centers | IAM users, roles, permissions |
| Hypervisor | Security groups, network ACL settings |
| Shared: patch management, configuration management, awareness and training | Encryption choices and client-side data |

### Security services: which one?

- DDoS protection, free and automatic → **Shield Standard**
- 24/7 DDoS response team, cost protection → **Shield Advanced**
- Block SQL injection, XSS, by IP or geo (layer 7) → **WAF**
- Manage WAF/Shield rules across accounts → **Firewall Manager**
- Protect the whole VPC → **Network Firewall**
- AWS-managed encryption keys → **KMS**
- Dedicated hardware you control the keys in → **CloudHSM**
- Free public SSL/TLS certificates → **ACM**
- Store and rotate database passwords → **Secrets Manager**
- Compliance reports (ISO, PCI, SOC) → **Artifact**
- Threat detection from logs with ML → **GuardDuty**
- Vulnerability scans of EC2, ECR, Lambda → **Inspector**
- Record and audit resource configuration changes → **Config**
- Find PII in S3 → **Macie**
- One dashboard of security findings across accounts → **Security Hub**
- Investigate the root cause of a finding → **Detective**
- Who called which API? → **CloudTrail**

### Deeper detail

**Encryption**

- Data **at rest** (stored) vs **in transit** (moving, TLS).
- KMS key types: customer managed, AWS managed (aws/service-name), AWS owned, CloudHSM keys.
- CloudHSM: AWS provides hardware, you manage keys (FIPS 140-2 Level 3).

**Penetration testing**

- Allowed without approval on 8 services, e.g. EC2, RDS, Aurora, CloudFront, API Gateway, Lambda, Lightsail, Elastic Beanstalk.
- Not allowed: DNS zone walking, DoS/DDoS, flooding.

**Abuse**

- Report suspected abuse of AWS resources (spam, port scans, DoS, malware) to the AWS Trust & Safety team.

## Deployment, integration and monitoring

Infrastructure as code, managed CI/CD, decoupled messaging, and a clear split between metrics and API logs.

### Deploy and manage: which service?

- Infrastructure as code (JSON/YAML) → **CloudFormation**
- Infrastructure as code in Python/TypeScript → **CDK**
- Upload code, AWS runs the 3-tier app (PaaS) → **Elastic Beanstalk**
- Deploy to EC2 and on-premises servers → **CodeDeploy**
- Compile and test code → **CodeBuild**
- Orchestrate the CI/CD pipeline → **CodePipeline**
- Store software packages → **CodeArtifact**
- Patch and run commands on a fleet, no SSH → **Systems Manager**

### Decouple apps

- **SQS**: Queue: producers send, consumers poll; FIFO keeps order
- **SNS**: Pub/sub: one message to many subscribers
- **Kinesis**: Real-time big data streaming
- **Amazon MQ**: Managed ActiveMQ/RabbitMQ for MQTT, AMQP when migrating

### Monitoring: which service?

- Metrics, alarms, dashboards → **CloudWatch**
- Collect application and EC2 logs → **CloudWatch Logs**
- React to events or run on a schedule → **EventBridge**
- History of API calls (who did what) → **CloudTrail**
- Trace requests across microservices → **X-Ray**
- AWS outages affecting your resources → **Health Dashboard**

### Deeper detail

**CloudWatch**

- Default EC2 metrics every 5 minutes (detailed: 1 minute).
- Billing metric only in us-east-1.
- Alarms can trigger Auto Scaling, EC2 actions or SNS.

**CloudTrail**

- Enabled by default; logs console, SDK, CLI and service API calls.
- Send to CloudWatch Logs or S3 for long-term retention.

## Accounts, billing and support

Organize accounts, see and forecast spend, and pick the right support plan.

### Billing tools: which one?

- Estimate cost before you build → **Pricing Calculator**
- Visualize and forecast spend (12 months) → **Cost Explorer**
- Alert when cost or usage passes a threshold → **Budgets**
- ML-detected unusual spend → **Cost Anomaly Detection**
- Most detailed line-by-line data → **Cost and Usage Report**
- Right-size instances with ML → **Compute Optimizer**
- Track cost by team or project → **Cost allocation tags**
- Check cost, security, performance, limits → **Trusted Advisor**
- Raise a limit before it bites → **Service Quotas**

### Support plans (low to high)

1. **Basic**: free; 7 core Trusted Advisor checks; Health Dashboard
2. **Business Support+**: production workloads; full Trusted Advisor + API; 24/7 phone, chat; ≤30 min for business-critical system down
3. **Enterprise**: business-critical; designated TAM; <15 min for production-critical; Security Incident Response; Countdown
4. **Unified Operations**: mission-critical; TAM plus domain, billing and incident specialists; architecture guidance; Countdown Premium

### Multi-account

- **Organizations**: Consolidated billing, volume discounts, one bill
- **SCPs**: Guardrails on OUs and accounts; never restrict the management account
- **Control Tower**: Set up a governed multi-account landing zone in a few clicks
- **RAM**: Share subnets and other resources across accounts
- **Service Catalog**: Self-service menu of approved products

### Deeper detail

**Pricing details**

- EC2: per second (Linux/Windows), instance, Region, OS, storage, data out.
- Lambda: requests and duration. ECS on EC2: free (pay EC2). Fargate: vCPU and memory.
- Networking: traffic in is free; same-AZ private IP is free; cross-AZ and cross-Region cost money.
- RIs exist for EC2, DynamoDB, ElastiCache, RDS and Redshift.

**Support plan names changed**

- These slides (v46) use Basic, Business Support+, Enterprise and Unified Operations.
- Older material says Developer, Business, Enterprise On-Ramp and Enterprise.

## Well-Architected, CAF, migration and DR

The frameworks AWS uses to judge an architecture and a cloud journey.

### Six Well-Architected pillars

- **Operational excellence**: Ops as code, small reversible changes, learn from failures
- **Security**: Identity foundation, traceability, protect data in transit and at rest
- **Reliability**: Recover automatically, test recovery, scale horizontally
- **Performance efficiency**: Use advanced tech, go global, serverless, experiment
- **Cost optimization**: Pay for consumption, measure, stop data-center spend
- **Sustainability**: Reduce footprint, maximize utilization, managed services

### DR strategies: cost and recovery time

1. **Backup and restore**: cheapest, slowest
2. **Pilot light**: core functions always running, minimal
3. **Warm standby**: full app at minimum size
4. **Multi-site / hot site**: full app at full size, fastest, most expensive

### The 7 Rs of migration

| Strategy | What it means | Example |
|---|---|---|
| Retire | Turn it off | Save 10–20% |
| Retain | Do nothing for now | Mainframe, compliance blocker |
| Relocate | Move to the cloud version | VMware to VMware Cloud on AWS |
| Rehost | Lift and shift | Application Migration Service (MGN) |
| Replatform | Lift and reshape | Database to RDS, app to Beanstalk |
| Repurchase | Drop and shop (SaaS) | CRM to Salesforce |
| Refactor | Re-architect cloud native | Monolith to serverless |

### Cloud Adoption Framework (CAF)

| Business capabilities | Technical capabilities |
|---|---|
| Business | Platform |
| People | Security |
| Governance | Operations |

### CAF transformation phases

**Envision** (find opportunities) → **Align** (gaps across 6 perspectives → action plan) → **Launch** (pilots in production) → **Scale** (expand pilots, realize benefits)

### Deeper detail

**Migration services**

- **Application Discovery Service**: inventory servers and dependencies.
- **Application Migration Service (MGN)**: lift and shift servers.
- **Migration Evaluator**: build a business case.
- **Migration Hub**: one place to track migrations.
- **Elastic Disaster Recovery (DRS)**: recover physical, virtual and cloud servers into AWS.

**Design principles**

- Stop guessing capacity, test at production scale, automate, evolve architectures, drive by data, game days.
- Scalability, disposable resources, automation, loose coupling, **services not servers**.

**Other services worth one question**

- WorkSpaces (VDI) vs AppStream 2.0 (stream one app).
- IoT Core, AppSync (GraphQL), Amplify (web/mobile), Device Farm (test on real phones).
- Step Functions (serverless workflows), Fault Injection Service (chaos), Ground Station (satellites), Pinpoint (marketing messages).
- Backup (central backups), Marketplace, re:Post, Professional Services, Partner Network, AWS Managed Services.

## Flashcards

- **CloudTrail vs CloudWatch**: CloudTrail = who called the API. CloudWatch = metrics, logs, alarms.
- **Shield Standard**: Free, automatic DDoS protection for every customer.
- **Trusted Advisor (Basic)**: 7 core checks; full set from Business Support+.
- **Spot max discount**: Up to 90%; can be interrupted.
- **RI and Savings Plan discount**: Up to 72% for 1 or 3 years.
- **S3 durability**: 11 nines for every storage class.
- **Glacier Deep Archive retrieval**: Standard 12 hours, Bulk 48 hours; min 180 days.
- **Lambda max run**: 15 minutes.
- **Data transfer into AWS**: Free.
- **Root user only**: Close account, change support plan, change root email/password.
- **Snowball**: Offline transfer of TBs to PBs.
- **Artifact**: Download AWS compliance reports and agreements.
- **Config**: Records configuration history; checks compliance rules.
- **GuardDuty**: ML threat detection from CloudTrail, VPC Flow Logs, DNS logs.
- **Macie**: Finds sensitive data (PII) in S3.
- **Inspector**: Vulnerability scanning of EC2, ECR images, Lambda.
- **Elastic Beanstalk**: PaaS: you upload code; free, pay for resources.
- **Systems Manager**: Patch and manage fleets of EC2 and on-premises servers.
- **Global Accelerator**: Anycast IPs over the AWS network, no caching.
- **Organizations**: Consolidated billing and SCPs.
- **Control Tower**: Governed multi-account landing zone.
- **Compute Optimizer**: ML right-sizing recommendations.
- **Pilot light**: Only core functions running in DR.
- **Rehost**: Lift and shift, no optimization, ~30% saving.

## Confused pairs

- **Security group** (instance, allow only, stateful) vs **Network ACL** (subnet, allow + deny, stateless)
- **CloudFront** (edge cache for downloads) vs **Global Accelerator** (anycast routing, no cache)
- **Reserved Instance** (fixed instance attributes) vs **Savings Plan** (commit $/hour, flexible size and OS)
- **Dedicated Host** (whole server, BYOL, see sockets) vs **Dedicated Instance** (your hardware, no placement control)
- **KMS** (AWS manages HSMs) vs **CloudHSM** (you manage keys in dedicated HSM)
- **EBS** (one AZ, one instance) vs **EFS** (multi-AZ, many Linux instances)
- **SQS** (queue, pull) vs **SNS** (pub/sub, push to many)
- **Multi-AZ** (failover standby) vs **Read replica** (scale reads)
- **Cost Explorer** (see and forecast past spend) vs **Pricing Calculator** (estimate before building)
- **Budgets** (alert on thresholds) vs **Cost Anomaly Detection** (ML spots unusual spend)
- **Inspector** (vulnerabilities in workloads) vs **GuardDuty** (threats from logs)
- **Site-to-Site VPN** (encrypted, over internet, fast to set up) vs **Direct Connect** (private line, weeks to set up)
- **WorkSpaces** (whole desktop) vs **AppStream 2.0** (one application in a browser)
- **Athena** (SQL on S3, serverless) vs **Redshift** (data warehouse)

## Self-test

1. Which is AWS’s responsibility under the shared responsibility model?
   - Answer: **Physical security of data centers**. AWS owns security OF the cloud: hardware and facilities.
2. A batch job can be stopped and restarted. Cheapest option?
   - Answer: **Spot Instances**. Up to 90% off; fine for interruptible work.
3. Which service shows who deleted an S3 bucket?
   - Answer: **CloudTrail**. CloudTrail records API calls and who made them.
4. Which support plan is the cheapest with a designated Technical Account Manager?
   - Answer: **Enterprise**. TAM starts at Enterprise in the v46 slides.
5. Which S3 class suits data you can re-create, accessed monthly?
   - Answer: **S3 One Zone-IA**. One AZ, cheaper, 99.5% availability.
6. Block a single malicious IP at the subnet level:
   - Answer: **Network ACL**. Security groups only allow; NACLs can deny.
7. Download a PCI DSS compliance report:
   - Answer: **AWS Artifact**. Artifact holds AWS compliance reports.
8. Which pillar says “use managed services to maximize utilization and reduce footprint”?
   - Answer: **Sustainability**. The sixth pillar.
9. Encrypted connection to on-premises, needed this week:
   - Answer: **Site-to-Site VPN**. Direct Connect takes a month or more.
10. Which DR strategy keeps a full-size copy running?
   - Answer: **Multi-site**. Warm standby is full app at minimum size.
11. Move a CRM to Salesforce during migration:
   - Answer: **Repurchase**. Drop and shop.
12. Find PII in S3 buckets:
   - Answer: **Macie**. Macie uses ML to find sensitive data.
13. Run containers without managing servers:
   - Answer: **Fargate**. Fargate is serverless containers.
14. Which is global, not Region-scoped?
   - Answer: **IAM**. IAM, Route 53, CloudFront and WAF are global.
15. Get a consolidated bill and volume discounts across accounts:
   - Answer: **Organizations**. Consolidated billing is an Organizations feature.
16. Infrastructure as code in TypeScript:
   - Answer: **CDK**. CDK compiles code into CloudFormation.
17. Which CAF perspective covers culture, leadership and workforce?
   - Answer: **People**. People bridges business and technology.
18. What is free in AWS networking?
   - Answer: **Data transfer into AWS**. Inbound is free.
19. Which can NOT be done by an IAM admin, only the root user?
   - Answer: **Change the support plan**. Root-only task.
20. Strictly ordered, exactly-once message queue:
   - Answer: **SQS FIFO**. FIFO keeps order.
