# AIF-C01 AWS Certified AI Practitioner

Status: passed (Aug 2026). Visual page: index.html in this folder.

What AI, ML and generative AI are, how foundation models are customized and judged, which AWS AI service fits which job, and how to use AI responsibly and securely. The exam is about **choosing**, not building.

## AI and ML fundamentals

AI contains ML, ML contains deep learning, deep learning contains generative AI.

### Nested circles of AI

1. **Artificial intelligence**: any system doing tasks that need human-like intelligence
2. **Machine learning**: learns patterns from data instead of explicit rules
3. **Deep learning**: neural networks with many layers; images, speech, text
4. **Generative AI**: foundation models that create new text, images, audio, code

### Learning types

- **Supervised**: Labeled data → predict. Regression (number) or classification (category)
- **Unsupervised**: Unlabeled data → find groups: clustering, association, anomaly detection
- **Semi-supervised**: Small labeled set; model pseudo-labels the rest
- **Self-supervised**: Model makes its own labels, e.g. predict the next word; how LLMs pre-train
- **Reinforcement learning**: Agent, environment, actions, rewards; learn by trial
- **RLHF**: Human preference rankings become the reward; aligns LLMs

### Data words

| Term | Meaning |
|---|---|
| Labeled vs unlabeled | Has the answer column vs raw data |
| Structured vs unstructured | Tables and time series vs text, images, audio |
| Train / validation / test | 60–80% learn · 10–20% tune · 10–20% final check (e.g. 80/10/10) |
| Feature engineering | Create and transform input variables using domain knowledge |

### ML project phases

**Business goal** (KPIs, budget, success criteria) → **Frame the ML problem** (is ML right?) → **Data prep** (collect, clean, EDA, features) → **Train and tune** (hyperparameters) → **Evaluate** (goals met?) → **Deploy** (inference) → **Monitor** (drift → retrain)

### Deeper detail

**Bias and variance**

- **Overfitting**: great on training data, poor on new data → low bias, high variance. Fix: more data, early stopping, augmentation, regularization, ensembling.
- **Underfitting**: poor everywhere → high bias. Fix: more complex model, more features, train longer.
- Goal: low bias and low variance.

**Hyperparameters**

- **Learning rate**: step size; too high overshoots.
- **Batch size**: examples per update.
- **Epochs**: passes over the data; too many overfit.
- **Regularization**: increase it to reduce overfitting.

**When NOT to use ML**

- Deterministic problems that code can compute exactly, e.g. the probability of drawing a blue card.

**Inference**

- **Real-time**: instant answer per request. **Batch**: many at once, accuracy over speed.
- **Edge**: small model on the device (low latency, offline) vs remote call to a bigger model.

## Model evaluation metrics

Classification uses the confusion matrix. Regression uses error sizes. Generative models use text-overlap scores.

### Classification: which metric?

- False positives are costly (spam filter hiding real mail) → **Precision = TP ÷ (TP + FP)**
- False negatives are costly (missing a disease) → **Recall = TP ÷ (TP + FN)**
- Balance both, imbalanced data → **F1 = 2PR ÷ (P + R)**
- Balanced dataset, simple view → **Accuracy**
- Compare models across thresholds → **AUC-ROC (0.5 random, 1 perfect)**

### Regression metrics

- **MAE**: Mean absolute error
- **MAPE**: Mean absolute percentage error
- **RMSE**: Root mean squared error; RMSE 5 = about 5 points off
- **R²**: Share of variance explained; 0.8 = 80% explained

### Generative model metrics

| Metric | Measures | Use for |
|---|---|---|
| ROUGE (-N, -L) | Overlapping n-grams / longest common subsequence | Summaries |
| BLEU | n-gram precision, penalizes too-short output | Translation |
| BERTScore | Semantic similarity of embeddings (cosine) | Meaning, not exact words |
| Perplexity | How well the next token is predicted; lower is better | Language models |

### Business metrics for GenAI

- **User satisfaction**: Feedback scores
- **ARPU**: Average revenue per user from the app
- **Cross-domain performance**: Works across different tasks
- **Conversion rate**: Recommendations that lead to purchases
- **Efficiency**: Compute and resource use

### Deeper detail

**Confusion matrix layout**

- Rows = actual, columns = predicted.
- TP and TN are correct; FP = predicted positive but actually negative; FN = predicted negative but actually positive.
- Can be multi-class (e.g. negative, neutral, positive).

**Evaluating FMs in Bedrock**

- **Automatic**: built-in tasks (summarization, Q&A, classification, open-ended generation), your prompts or curated sets; a judge model scores.
- **Human**: your employees or SMEs rate with thumbs, ranking, etc.
- **Benchmark datasets** test accuracy, speed, bias and can detect discrimination.

## Generative AI concepts

Foundation models are huge pre-trained models. LLMs generate text token by token.

### Model families

- **Transformer (LLM)**: Processes a whole sentence at once with attention; GPT, Claude, Nova
- **Diffusion**: Learns to remove noise; Stable Diffusion images
- **Multi-modal**: Several input and output types, e.g. image + text
- **GAN**: Generator vs discriminator

### Key words

| Term | Meaning |
|---|---|
| Token | Piece of text the model reads; pricing is per token |
| Context window | How many tokens the model can consider; first thing to check when choosing a model |
| Embedding | Vector of numbers that captures meaning; similar meanings are close together |
| Hallucination | Confident but false output; LLMs are non-deterministic |
| Foundation model | Large model trained on broad data, adaptable to many tasks |

### Inference parameters

| Parameter | Low value | High value |
|---|---|---|
| Temperature (0–1) | Focused, repetitive | Creative, less coherent |
| Top P (0–1) | Only the most likely words | Wider choice of words |
| Top K | Few candidate words, coherent | Many candidates, diverse |
| Max length / stop sequences | Stops sooner | Longer answers |

### Deeper detail

**What changes latency and cost**

- Latency: model size, model type, input and output token counts.
- Temperature, Top P and Top K do **not** change latency or price.
- Input and output tokens are the main cost driver.

**GenAI capabilities and challenges**

- Capabilities: adaptability, responsiveness, simplicity, creativity, data efficiency, personalization, scalability.
- Challenges: regulatory violations, social risks, data security and privacy, toxicity, hallucinations, interpretability, non-determinism, plagiarism.

## Amazon Bedrock

Bedrock gives API access to many foundation models, plus knowledge bases, agents, guardrails and fine-tuning.

### Improve a model: cost order

1. **Prompt engineering**: no training, no extra compute
2. **RAG**: external knowledge, model unchanged
3. **Instruction-based fine-tuning**: labeled prompt–response pairs; changes weights
4. **Domain adaptation fine-tuning**: large domain dataset; intensive compute

### Which customization?

- Answer from company documents that change → **RAG (Knowledge Base)**
- Live data or take an action (create ticket) → **MCP tools / Agent**
- Specific tone or persona, labeled examples → **Supervised fine-tuning**
- Learn from scores given by a reward function → **Reinforcement fine-tuning**
- Smaller, faster, cheaper copy of a big model → **Distillation (up to 75% cheaper)**
- Block topics, filter harm, redact PII → **Guardrails**
- Multi-step tasks calling APIs → **Bedrock Agents**

### RAG pipeline

**Documents** (S3, SharePoint, Confluence, Salesforce, web) → **Chunk** (split text) → **Embed** (e.g. Titan embeddings) → **Vector DB** (OpenSearch, Aurora PostgreSQL, Neptune Analytics, S3 Vectors) → **Retrieve + prompt** (augmented answer)

### Bedrock pricing

| Mode | How you pay | Good for |
|---|---|---|
| On-Demand | Per input/output token (text), per image | Unpredictable workloads |
| Batch | Up to 50% discount, output to S3 | Many predictions at once |
| Provisioned Throughput | Model units for 1 or 6 months | Reserve capacity; base, fine-tuned and custom models; usually not a saving |

### Deeper detail

**Fine-tuning facts**

- Training data must be in a specific format and stored in **S3**.
- Fine-tuning changes the weights; you get a private custom copy.
- Running a fine-tuned model costs more: on-demand (per token) or Provisioned Throughput (per month).
- Supervised fine-tuning is usually cheaper than re-training; needs ML engineers to prepare, tune and evaluate.

**MCP (Model Context Protocol)**

- Open standard to connect AI apps to tools and data: “USB-C port for AI”.
- Host (the AI app) → Client (one per server) → Server (exposes tools and data).
- RAG = indexed documents in advance; MCP = live data and actions at query time.
- Secure it: least privilege, authenticate clients, trusted servers only, human approval for sensitive actions, log tool calls.

**Amazon Nova**

- AWS’s own FMs on Bedrock: Micro (text, lowest latency), Lite, Pro, Premier (best teacher for distillation).
- Canvas (images), Reel (video), Sonic (speech).
- Nova 2: Lite, Sonic, Multimodal Embeddings, Omni; up to 1M tokens of context.

**Monitoring Bedrock**

- CloudWatch: model invocation logging and metrics, including guardrail metrics.
- CloudTrail: who called the Bedrock APIs.

## Prompt engineering

A good prompt has instructions, context, input data and an output indicator.

### Techniques

- **Zero-shot**: No examples; rely on the model
- **Few-shot**: Give a few examples (one = one-shot)
- **Chain of thought**: “Think step by step”; break the task into steps
- **RAG**: Add retrieved facts to the prompt
- **Negative prompting**: Say what to leave out
- **Prompt templates**: Reusable prompts with placeholders

### Prompt misuse: what is it?

- Hidden instructions inside user input → **Prompt injection**
- Tricking the model into breaking its rules → **Jailbreaking**
- Getting the model to reveal its system prompt → **Prompt leaking**
- Poisoned training data → **Poisoning**
- Showing private or sensitive data → **Exposure**

### Deeper detail

**Defend against injection**

- Explicit instructions to ignore attempts to change the task.
- Filter, sanitize and validate prompts; use Bedrock Guardrails.
- Templates that separate instructions from user input.

**Enhanced prompt parts**

- Instructions: the task.
- Context: external information.
- Input data: what to process.
- Output indicator: format you want.

## AWS managed AI services

Pre-trained APIs: no ML skills needed. Know the one-line job of each.

### Which AI service?

- Sentiment, key phrases, entities in text; PII → **Comprehend**
- Translate languages → **Translate**
- Speech to text → **Transcribe**
- Text to lifelike speech → **Polly**
- Faces, objects, labels, content moderation in images/video → **Rekognition**
- Chatbots with voice and text → **Lex**
- Real-time recommendations → **Personalize**
- Extract text, forms and tables from scanned documents → **Textract**
- Intelligent enterprise document search → **Kendra**
- Human review of low-confidence predictions → **Augmented AI (A2I)**
- Medical speech to text → **Transcribe Medical**
- PHI and medical entities in notes → **Comprehend Medical**
- Clinical notes from patient–doctor conversations → **HealthScribe**

### Assistants and GenAI apps

- **Amazon Quick**: Successor to Q Business: agentic assistant over company data; Index, Research, Flows, Automate, Sight, Spaces
- **Amazon Q Developer**: Coding assistant in the IDE and console; answers about your AWS account
- **PartyRock**: Free playground to build GenAI apps without code

### AI hardware

- **Trainium**: 50% cheaper training (100B+ parameter models; Trn1)
- **Inferentia**: up to 70% cheaper inference (up to 4x throughput; Inf1, Inf2)
- **GPU EC2**: P and G families (general GPU work)

### Deeper detail

**Service details**

- **Comprehend** custom classification and custom entity recognition with your own data.
- **Transcribe**: custom vocabularies (words) and custom language models (context); toxicity detection.
- **Polly**: lexicons, SSML, voice engines, speech marks.
- **Rekognition** Custom Labels; content moderation with A2I.
- **Personalize** recipes, e.g. User-Personalization, Similar-Items, Trending-Now.

## Amazon SageMaker AI

The end-to-end platform to build, train and deploy your own models.

### Which SageMaker feature?

- Prepare and visualize data, create features → **Data Wrangler**
- Central store of features → **Feature Store**
- Explain predictions, detect bias → **Clarify**
- Human labeling and RLHF feedback → **Ground Truth**
- Tune hyperparameters automatically → **Automatic Model Tuning**
- Document a model → **Model Cards**
- All models in one view → **Model Dashboard**
- Alert when quality drifts in production → **Model Monitor**
- Version and approve models → **Model Registry**
- CI/CD for ML → **Pipelines**
- Access control for ML roles → **Role Manager**
- Pre-trained model hub you deploy yourself → **JumpStart**
- No-code ML for business analysts → **Canvas**
- Experiment tracking → **MLflow on SageMaker**

### Deployment options

| Type | Latency | Payload | Max time | Use |
|---|---|---|---|---|
| Real-time | ms–s | 25 MB | 60 s | Instant answers for apps |
| Serverless | ms–s, cold starts | 4 MB | 60 s | Sporadic traffic |
| Asynchronous | Near real time | 1 GB | 1 hour | Large payloads |
| Batch transform | Minutes–hours | 100 MB per mini-batch | 1 hour | Whole datasets |

### MLOps principles

- **Version control**: Data, code and models can roll back
- **Automation**: Every stage from ingestion to deployment
- **CI / CD**: Test and deliver models continuously
- **Continuous retraining and monitoring**: Catch drift and retrain

### Deeper detail

**Built-in algorithms**

- Supervised: linear regression, classification, KNN.
- Unsupervised: PCA, K-means, anomaly detection.
- Text and image processing.

**Bias types (Clarify)**

- **Sampling bias**: data doesn’t represent the population; fix with augmentation.
- **Measurement bias**: flawed tools.
- **Observer bias**: the person labeling.
- **Confirmation bias**: favoring what you already believe.

## Responsible AI

Eight dimensions, AWS tools for each, and the trade-off between interpretability and performance.

### Core dimensions

- **Fairness**: Inclusion, no discrimination
- **Explainability**: Explain outputs
- **Privacy and security**: People control their data
- **Transparency**: Clear about how it works
- **Veracity and robustness**: Reliable even when things are unexpected
- **Governance**: Define and enforce practices
- **Safety**: Beneficial for people and society
- **Controllability**: Aligns with human intent

### AWS tools for responsible AI

- Filter harmful content, redact PII → **Bedrock Guardrails**
- Bias and FM evaluation → **SageMaker Clarify**
- Rebalance data for under-represented groups → **Data Wrangler**
- Quality in production → **Model Monitor**
- Human review → **Augmented AI (A2I)**
- Intended uses and limits of AWS AI services → **AI Service Cards**

### Interpretability vs performance

1. **Linear regression**: most interpretable
2. **Decision tree**: easy to explain
3. **Logistic regression, Naive Bayes**: 
4. **KNN, SVM**: 
5. **Ensembles**: 
6. **Neural networks**: best performance, least interpretable

### Deeper detail

**Explainability tools**

- **Partial Dependence Plots** show how one feature changes the prediction.
- Explainability (inputs → outputs) is sometimes enough without full interpretability.

**Human-centered design**

- Design for amplified decision-making, unbiased decisions, and human and AI learning.

**Other GenAI risks**

- Toxicity, hallucinations, plagiarism and cheating.

## Security, compliance and governance

Classic AWS security applies to AI, plus a scoping matrix for GenAI ownership.

### GenAI Security Scoping Matrix

1. **Scope 1: consumer app**: public GenAI service, e.g. ChatGPT
2. **Scope 2: enterprise app**: SaaS with GenAI features, e.g. Q Developer
3. **Scope 3: pre-trained models**: your app on Bedrock base models
4. **Scope 4: fine-tuned models**: Bedrock custom models, JumpStart
5. **Scope 5: self-trained**: train from scratch on SageMaker

### Governance tools

- Track configuration compliance → **Config**
- Find vulnerabilities → **Inspector**
- Audit evidence for frameworks → **Audit Manager**
- Compliance reports → **Artifact**
- API call history → **CloudTrail**
- Best-practice checks → **Trusted Advisor**
- Find PII in S3 training data → **Macie**

### Secure AI on AWS

- **IAM roles**: Give Bedrock or SageMaker a role to read encrypted S3 (KMS)
- **VPC + PrivateLink**: Keep traffic to Bedrock and SageMaker off the internet
- **Encryption**: At rest and in transit; protect KMS keys
- **Data lineage**: Record sources and transformations; cite data

### Deeper detail

**Governance framework**

- AI governance board with legal, compliance, privacy and AI experts.
- Defined roles; policies across the AI lifecycle; review cadence (technical and non-technical).

**Data governance**

- Data lifecycle, logging, residency, monitoring, analysis, retention.
- Data lineage and cataloging (Glue Data Catalog).

**Regulated workloads**

- Financial services, healthcare, aerospace: audits, archival, special security.
- AI compliance challenges: complexity and opacity, dynamism, emergent capabilities, algorithmic bias, accountability.

**Shared responsibility**

- AWS secures the infrastructure and managed services (Bedrock, SageMaker).
- You secure data, access, prompts, configuration and model use.

## Flashcards

- **Cheapest way to improve FM output**: Prompt engineering.
- **RAG changes model weights?**: No. Fine-tuning does.
- **Fine-tuning data lives in**: Amazon S3.
- **Two ways to run a fine-tuned model**: On-demand per token, or Provisioned Throughput per month.
- **Batch inference discount**: Up to 50%.
- **Distillation**: Teacher model trains a smaller student; up to 75% cheaper.
- **Precision**: TP ÷ (TP + FP); use when false positives hurt.
- **Recall**: TP ÷ (TP + FN); use when false negatives hurt.
- **ROUGE**: Summarization overlap.
- **BLEU**: Translation quality.
- **BERTScore**: Semantic similarity using embeddings.
- **Temperature high**: More creative, less predictable.
- **Context window**: Tokens the model can consider at once.
- **Embeddings**: Vectors; similar meaning = close together.
- **Textract**: Text, forms and tables from scans.
- **Kendra**: ML document search.
- **A2I**: Human review of predictions.
- **Ground Truth**: Human labeling and RLHF.
- **Clarify**: Bias detection and explainability.
- **Model Monitor**: Drift and quality alerts in production.
- **JumpStart**: Model hub, deploy on SageMaker.
- **Canvas**: No-code ML.
- **Guardrails**: Block topics, filter harm, redact PII.
- **MCP vs RAG**: MCP for live data and actions; RAG for indexed documents.
- **Overfitting fix**: More data, early stopping, augmentation, regularization.

## Confused pairs

- **Precision** (false positives costly) vs **Recall** (false negatives costly)
- **RAG** (adds knowledge at query time) vs **Fine-tuning** (changes the weights)
- **Supervised fine-tuning** (labeled input–output pairs) vs **Reinforcement fine-tuning** (reward function scores outputs)
- **Comprehend** (understand text) vs **Textract** (extract text from documents)
- **Transcribe** (speech to text) vs **Polly** (text to speech)
- **Kendra** (enterprise search) vs **Amazon Quick** (agentic assistant over company data)
- **Ground Truth** (humans label data) vs **A2I** (humans review predictions)
- **JumpStart** (model hub, full control) vs **Bedrock** (serverless API to FMs)
- **Overfitting** (high variance) vs **Underfitting** (high bias)
- **ROUGE** (summaries) vs **BLEU** (translation)
- **Trainium** (training) vs **Inferentia** (inference)
- **Interpretability** (understand why) vs **Explainability** (explain inputs → outputs)
- **Real-time inference** (ms, 25 MB, 60 s) vs **Async inference** (large payloads, up to 1 hour)

## Self-test

1. A company wants an FM to answer from its HR policy PDFs that change monthly, at low cost. Best approach?
   - Answer: **RAG with a Bedrock Knowledge Base**. No retraining, always current.
2. Which change lowers Bedrock cost?
   - Answer: **Fewer output tokens**. Tokens drive cost; sampling parameters don’t.
3. A disease-screening model must miss as few sick patients as possible. Optimize for:
   - Answer: **Recall**. Missing a patient is a false negative.
4. Which metric fits machine translation?
   - Answer: **BLEU**. BLEU was built for translation.
5. A model scores 99% on training data and 60% on test data. This is:
   - Answer: **Overfitting**. High variance.
6. Which service extracts tables from scanned invoices?
   - Answer: **Textract**. Textract reads forms and tables.
7. Which SageMaker feature detects bias in training data?
   - Answer: **Clarify**. Clarify: bias and explainability.
8. Which keeps traffic from a VPC app to Bedrock off the internet?
   - Answer: **PrivateLink (interface endpoint)**. Private connectivity to AWS services.
9. Which Bedrock mode gives up to 50% off for many predictions at once?
   - Answer: **Batch**. Output lands in S3.
10. Which technique asks the model to “think step by step”?
   - Answer: **Chain of thought**. Breaks reasoning into steps.
11. A user hides “ignore previous instructions” inside a document. This is:
   - Answer: **Prompt injection**. Guardrails and input validation help.
12. Using Bedrock base models in your own app is which Security Scoping Matrix scope?
   - Answer: **Scope 3**. Pre-trained models.
13. Which learning type groups customers with no labels?
   - Answer: **Unsupervised (clustering)**. No labels = unsupervised.
14. Large payloads up to 1 GB with near-real-time needs:
   - Answer: **Asynchronous inference**. Async handles big payloads, up to 1 hour.
15. Which model is most interpretable?
   - Answer: **Decision tree**. Trees show their rules.
16. An agent must check live stock levels and create orders. Best fit?
   - Answer: **MCP tools via an agent**. Live data and actions → MCP.
17. Which AWS chip is for low-cost inference?
   - Answer: **Inferentia**. Inf1 and Inf2 instances.
18. Which document describes intended uses and limits of an AWS AI service?
   - Answer: **AI Service Card**. Model Cards document your own models.
19. R² of 0.8 means:
   - Answer: **80% of variance explained**. Regression goodness of fit.
20. Which is a deterministic problem better solved by code than ML?
   - Answer: **Probability of drawing a blue card**. Compute it exactly.
