# AIB-C01 exam revision notes

Status: passed (Dec 2026). Visual page: index.html in this folder.

Dec 18, 2026 · study notes

## Exam facts and question method

The exam tests business judgment, not AWS configuration. Find the real problem, then choose the simplest option that fixes it.

| Item | Detail |
| --- | --- |
| Beta format | 85 questions, 170 minutes ([AWS exam page](https://aws.amazon.com/certification/certified-ai-business-strategist/)) |
| Standard format | 130 minutes ([AWS exam guide](https://docs.aws.amazon.com/pdfs/aws-certification/latest/ai-business-strategist-01/ai-business-strategist-01.pdf)) |
| Pass mark | 700 out of 1,000, on the overall score |
| Guessing | No penalty, so answer everything |
| Beta retake | None until the standard exam opens |
| Early Adopter badge | Earn the certification by 15 Feb 2027 |

| Domain | Weight | Core question |
| --- | --- | --- |
| 1. AI fundamentals | 24% | What kind of solution is this? |
| 2. Strategy and value | 28% | Is it worth funding, and can we prove it? |
| 3. Governance | 24% | Who decides, who is accountable, who watches? |
| 4. Readiness and change | 24% | Can the whole company do it? |

**For each question**

1. Read the last line: first step, best option or cause?
2. Name the problem: data, knowledge, behavior, people, ownership or cost.
3. Underline the constraint: deadline, skills, regulation or budget.
4. Remove options that fix a different problem.
5. Between two good options, prefer the earlier, owned and reversible one.

## Domain 1: AI fundamentals (24%)

Name the solution type first. Data, cost, risk and monitoring all follow from it.

### Core vocabulary

- **Nesting:** GenAI sits inside ML, and ML sits inside AI.
- **Sequence:** data → algorithm → training → model → inference → prediction.
- **Cost:** training is periodic; inference is paid on every use.
- **Limit:** a model only knows patterns in its history. For a new case, add data that covers it and retrain.

### Choose the solution

| Clue | Solution |
| --- | --- |
| The correct answer can be written in advance and stays true | Rule |
| Output is a score, label, forecast or ranking | ML |
| Output is new text, image or code | GenAI |
| Must act without a person at each step | Agent |

High volume, automation, scattered data or a plain-English interface do not justify AI. There must be a pattern to find. Chatting in natural language or using RAG does not make a system an agent.

### Data

- **Structured** (tables, time series) suits scoring and forecasting.
- **Unstructured** (documents, audio, images) suits GenAI assistants.
- More volume never makes up for the wrong type of data.

| Quality dimension | Typical symptom |
| --- | --- |
| Completeness | Fields are missing |
| Consistency | One customer has several IDs |
| Currency | The process changed since the data was recorded |
| Representativeness | A customer group is under-covered |

Bad data raises no error; it produces confident wrong answers. Fix the source, then retrain.

### Improve a GenAI answer

| Complaint | Problem | Fix |
| --- | --- | --- |
| Wrong tone or format | Instructions | Prompt engineering |
| Stale or missing facts | Knowledge | RAG |
| Fails only on long inputs | Capacity | Manage the context window |
| Facts right, behavior still wrong after prompting | Behavior | Fine-tuning |
| Harmful or off-topic content | Safety | Guardrails |

- Order by cost: prompt, then RAG, then fine-tuning.
- A good prompt has a task, context, examples (3 to 5) and the material.
- Input and output tokens share one context window, and both are billed.
- Guardrails filter. They do not add facts or fix format.

### Drift

| Type | What changed |
| --- | --- |
| Data drift | Live inputs differ from the training data |
| Quality-output drift | Predictions become less accurate |
| Bias drift | Performance diverges between groups |
| Factor-influence drift | Different inputs now drive the result |

Drift is silent. Monitoring needs a baseline, a threshold and a named owner.

### Shadow AI

Employees use unapproved tools mostly because nobody answered “can I use this?” Publish one list (approved, blocked, under evaluation) with a request route. A blanket ban pushes use underground.

### Standards

- **ISO/IEC 23053:** shared vocabulary for ML systems.
- **ISO/IEC 42001:** management system for governing AI, and certifiable.
- ISO 27001 and SOC 2 cover security, not AI governance. A vendor’s own claims are not evidence.

## Domain 2: strategy and business value (28%)

This is the heaviest domain. Decide in this order: outcome, feasibility, budget.

### A complete use case

It needs an AI capability, a mechanism that changes the work, and a measurable business outcome. “Add a chatbot” is a technology, not a use case.

### Build, buy or partner

| Path | Choose when |
| --- | --- |
| Build | The advantage is in your own data or logic, and you have skills and time |
| Buy | You need speed and the capability does not set you apart |
| Partner | You lack expertise you cannot acquire in time |

Budget, timeline, skills, vendor offers and regulation can override the default. Missing skills change the path; they are not a reason to delay or cancel. Decide per use case, not by company policy.

### Portfolio decisions

Rank on value, feasibility, sustainability and strategic alignment.

| Verdict | When |
| --- | --- |
| Scale | KPIs were met against the baseline and the foundation can carry more |
| Pause | A fixable gap blocks it; set a condition and a date |
| Terminate | It will not pay off whatever you add |

Ignore sunk cost. Changing platform does not rescue an unsound initiative.

### Moving a live process or platform

Check four things before switching: business continuity with a way back, full cost, data readiness, and proven performance parity. The hidden costs are data migration, integrations, prompts and retraining people.

### KPIs and proof

- **Tangible KPI:** converts to money, such as cost per ticket.
- **Intangible KPI:** measurable but not directly money, such as satisfaction. Include both.
- **Poor KPIs:** headcount, uptime, total revenue.
- **Baseline:** recorded before launch, same method, comparable period. It shows the number moved.
- **Attribution:** shows AI moved it. If the trend was already improving at the same pace, AI gets no credit.
- **CFO answer:** measured change + mechanism + why other causes do not explain it.

### ROI

```latex
\text{ROI} = \frac{\text{benefits} - \text{costs}}{\text{costs}}
```

Benefits of $930k and costs of $310k give 200%. Common errors are leaving out run costs, claiming all revenue growth, or dropping intangibles.

### Leading and lagging indicators

- **Leading (months 1 to 3):** adoption, quality trend, delivery milestones.
- **Lagging:** revenue and cost impact.
- Budget spent and tickets processed do not show that an initiative is on track.

### Advantage and initiative type

Durable advantage comes from proprietary data, a data flywheel or deep integration. Being first, spending more or building in-house is not enough.

| Type | Meaning |
| --- | --- |
| Scaling | Same capability, more of the business |
| Optimization | Better decision in an existing process |
| Process improvement | Internal process redesigned |
| Transformation | New customers, revenue stream or market position |

### Cost ownership

Fund experiments centrally. Move proven initiatives to the benefiting team’s budget. Aim for the spend the KPIs justify, not the lowest spend.

## Domain 3: governance and responsible AI (24%)

Governance starts at planning, when changes are cheap, and continues in production.

### Eight responsible AI dimensions

| Dimension | Ask |
| --- | --- |
| Fairness | Are results comparable across groups? |
| Explainability | Why this particular output? |
| Privacy and security | Is data used with consent and protected? |
| Safety | Can it cause harm? |
| Transparency | Do people know AI is involved? |
| Veracity and robustness | Does it cope with unusual or hostile input? |
| Controllability | Can a person override or stop it? |
| Governance | Does someone with authority own it? |

### Resolve a tradeoff

1. Name the two principles in tension.
2. Let the context decide which is non-negotiable: regulation, safety or a legal right.
3. Add something that keeps both, such as an explanation layer or review step.
4. Have the accountable owner decide, and write it down.

Example: where lending rules require a reason for each decline, a 92% explainable model beats a 94% model that cannot explain itself.

### Governance body

- Four functions: business, technical, legal and compliance, risk.
- One owner per system, with authority to approve or halt.
- Failures: a center that must approve everything, separate rules per unit, or deploying first and governing later.

### Human oversight

Require a person when the decision affects rights, health, safety, money or access, is hard to reverse, is regulated, or confidence is unreliable. Confidence-based routing keeps both speed and safety: AI decides clear cases and people take the rest.

The five safeguards are confidence threshold, hallucination detection, guardrails, written escalation criteria and audit trail.

### Risk class

- Class = severity × likelihood.
- Risk comes from the **use**, not the model. Reassess when the use or audience changes.
- A regulated use never sits below high.

### Compliance and security

- Obligations attach to the process. Replacing a person with AI removes none of them.
- Method: identify the rules, map controls, build evidence in as you go.
- Least privilege: an assistant must respect the asking user’s own permissions.
- Protect data with encryption, masking and access logs.
- AWS secures the cloud. You own your data, access, configuration and what goes into prompts.

### Where bias enters

| Stage | Fix |
| --- | --- |
| Framing | Choose a target that measures the outcome you want |
| Data | Represent every group and refresh the data |
| Evaluation | Measure by group, not only overall |
| Production use | Monitor how people act on the output |

Retraining alone does not fix bias drift, because the model learns from its own skewed decisions. Monitor by group with a threshold and an owner.

### Diagnose a wrong answer

| Pattern | Cause | Fix |
| --- | --- | --- |
| One confident, unsupported answer | Hallucination | Grounding check |
| Sudden drop after an upstream change | Data quality degradation | Fix the source; do not retrain on broken input |
| Slow decline over months | Model drift | Retrain on recent data |
| Gap between groups | Bias drift | Fairness monitoring and data fix |

### Controls and IP

- A control needs a measurement, a threshold and an owner. A dashboard nobody owns is not a control.
- Harmful content is controlled at inputs and outputs. Limiting a tool to employees is not a control.
- IP risk runs both ways: confidential data going in, protected text coming out.

## Domain 4: readiness and transformation (24%)

A successful pilot does not prove the company is ready. The weakest dimension sets readiness, not the average.

### Maturity stages

| Stage | What it produces |
| --- | --- |
| Envision | A shortlist of use cases tied to outcomes |
| Experiment | Evidence of what works here |
| Launch | A governed, supported production capability |
| Scale | Reusable patterns across teams |

Move one stage at a time. Maturity is where you are; readiness is whether you can move on.

### Readiness and gaps

- **Five readiness dimensions:** leadership alignment, data quality, culture, infrastructure, governance.
- **Four investment gaps:** people, process, technology, governance.
- Fix the gap that blocks the others first. People usually come before process.

### Data and infrastructure

- Ask about quality, accessibility and integration.
- Break silos with a data strategy: one owner per data domain and one sharing framework. One-off copies fail.
- Cloud-ready is not AI-ready. AI adds GPU compute, ML pipelines, experiment tracking and model monitoring.

### People

| Role | Contribution |
| --- | --- |
| Executive sponsor | Budget, authority, accountability |
| Aligned leaders | Consulted and agreed before the start |
| Champions | Peer advocacy and honest feedback |
| Cross-functional team | Business, technical, legal and compliance from day one |

| Reaction | Response |
| --- | --- |
| Risk aversion | Bounded pilot where learning counts as a result |
| Resistance to change | Involve people in design; use a local champion |
| Fear of failure | Leaders place accountability on the initiative, not the person |

Tell employees the timeline, outcomes and role changes. If something is undecided, say so and date the next update.

### Build skills

| Format | Best for |
| --- | --- |
| Proof of concept | Evidence before committing |
| Hackathon | Ideas and cross-team energy |
| Training program | A known skill gap across many people |
| Responsible AI training | Anyone who builds, approves or relies on AI |

If the workforce starts from zero and is afraid, run company-wide awareness first.

### Redesign work by activity

- **Human:** empathy, ethics, judgment, relationships.
- **Collaborative:** AI handles volume; a person adds context.
- **AI:** repetitive volume and pattern detection.

### Pilot to enterprise

- First win: small in scope, representative in kind, with normal governance.
- Production adds governance, operations, reliability at volume and run funding.
- Roll out in waves with a fallback. Reject “switch everyone at once” and “wait for a guarantee”.
- A center of excellence enables teams with patterns, standards and advice. It should not be the only place AI gets delivered.
- Pilots started and people trained are vanity metrics.

## AWS services cheat sheet

Recognition is enough: match the need to the name.

| Need in the question | Service |
| --- | --- |
| Build GenAI apps or agents on existing models | Amazon Bedrock |
| Ground answers in company documents | Bedrock Knowledge Bases |
| Filter content, mask data, check grounding | Bedrock Guardrails |
| Ready-made assistant on company data; KPI dashboards | Amazon Quick |
| Custom ML lifecycle on your own data | Amazon SageMaker AI |
| Bias reports and what drives a prediction | SageMaker Clarify |
| Detect drift in a live model | SageMaker Model Monitor |
| Acquire third-party tools, models or partners | AWS Marketplace |
| Estimate cost before building | AWS Pricing Calculator |
| See actual spend per initiative | AWS Cost Explorer with tags |
| Discount for steady 1- or 3-year usage | Savings Plans |
| Organization-wide readiness; who owns AI policy | AWS Cloud Adoption Framework (CAF) |
| Review one GenAI workload for production | Well-Architected Generative AI Lens |
| Responsible AI design questions | Well-Architected Responsible AI Lens |
| Adoption and modernization guidance | AWS Prescriptive Guidance |
| Close a skills gap | AWS Training and Certification |
| Central data lake permissions | AWS Lake Formation |
| Share data across teams with terms | Amazon DataZone |
| Integrate and transform data | AWS Glue |

CAF perspectives: Business, People, Governance, Platform, Security, Operations.

## Confused pairs and wrong answers

Most traps swap two similar ideas or fix the wrong layer.

| Pair | Difference |
| --- | --- |
| Model / algorithm | Trained result / learning method |
| Inference / prediction | The action / its output |
| RAG / fine-tuning | New knowledge / new behavior |
| Transparency / explainability | People know AI is used / reason for one result |
| Accuracy / fairness | Overall score / score by group |
| Baseline / attribution | The number moved / AI moved it |
| Leading / lagging | Early signal / final impact |
| Improvement / transformation | Same business, better / new value outside |
| Pause / terminate | Fixable gap / no path to value |
| Maturity / readiness | Where you are / can you move on |
| CAF / Well-Architected | Whole organization / one workload |
| Pricing Calculator / Cost Explorer | Estimate before / actual after |
| ISO 42001 / ISO 27001 | AI management / information security |

**Be suspicious of options that say**

- Use a better model or more of the same data to fix bad data
- Continue because money is already spent
- Delay until we hire
- Ban every tool, or manually review every output
- Govern after launch
- Average the readiness score
- Retrain, when an upstream feed broke
- Treat production as just a deployment step

## Self-test

Answer each one aloud before checking the answers below. These are original practice questions, not real exam questions.

1. A system “generates” a ranked list of sales leads. ML or GenAI?
2. Refunds under $20 are always approved by policy. Should AI decide them?
3. An assistant quotes last year’s leave policy. What is the fix?
4. Routing accuracy fell overnight after a form field was renamed. Should you retrain?
5. A firm needs damage assessment in 4 months and has no in-house expertise. Which path?
6. Handling time was falling before launch and kept the same pace after. Did AI help?
7. In month 2 the CFO asks whether the project is on track. What do you report?
8. An internal assistant is opened to customers with the same model. What must happen?
9. A model is 94% accurate but approves one group far less often at equal repayment history. Which dimension fails?
10. Readiness is strong in three dimensions and weak in data and culture. Is the company ready to scale?
11. Employees are using unapproved AI tools. What is the first response?
12. Leadership wants an organization-wide AI readiness assessment. Which AWS resource?

### Answers

1. ML. The output is a ranking, not new content.
2. No. It is a fixed rule.
3. RAG on the current policy. The problem is knowledge.
4. No. Fix the source field first.
5. Partner.
6. Not shown. The trend did not change at launch.
7. Adoption, quality trend and milestones, not spend or a guessed saving.
8. Reassess the risk class, because the use changed.
9. Fairness.
10. No. The weakest dimensions block it.
11. Publish a tool classification with a request route.
12. AWS Cloud Adoption Framework.

## Sources

- AWS Certified AI Business Strategist course slides v3, Stéphane Maarek (your uploaded PDF)
- [AWS exam page](https://aws.amazon.com/certification/certified-ai-business-strategist/)
- [AWS exam guide, AIB-C01](https://docs.aws.amazon.com/pdfs/aws-certification/latest/ai-business-strategist-01/ai-business-strategist-01.pdf)
- Domain weights: [Tutorials Dojo study guide](https://tutorialsdojo.com/aib-c01-aws-certified-ai-business-strategist-study-guide/)
