# AI Engineer Mission Map: content pack

Version 2026.12.14.0416 · 14 Dec 2026 · generated from `content/mission-map.yaml`. Edit the YAML, not this file.

## Phase 1: Learn: foundations

### Start here: is AI engineering for you?  (2 h, skill: none, id: `zero`)

Check that this career fits you, then fix a weekly study slot you will actually keep.

- [Take the suitability test](https://codebasics.io/survey/find-your-match-ds) (tool)
- [Scam awareness course](https://codebasics.io/courses/scam-awareness-course) (course)

Done when: Write 5 lines on why you want this role and what success in 3 months looks like.

### AI basics and AI in 30 Days  (6 h, skill: genai, id: `ai30`)

The big picture first: ML, deep learning, Gen AI, LLMs and agents, and how they fit together. Cohort session 1 starts here too.

Focus: Prompting that works, Hallucinations and how to catch them

- [AI in 30 Days (free, 30 minutes a day)](https://codebasics.io/ai-in-30days#tracks) (course) · Pick the Software Engineer track, or Fresher if you are new to coding
- [AI basics for beginners](https://www.youtube.com/watch?v=VGFpV3Qj4as) (video, 1:00:44)
  - 0:00:00 Introduction · skip at level 1+
  - 0:00:16 AI family tree · skip at level 2+
  - 0:03:02 Machine learning · skip at level 2+ in ml
  - 0:15:55 Deep learning · skip at level 2+ in ml
  - 0:34:18 Generative AI · skip at level 3+
  - 0:36:50 Traditional AI vs Gen AI · skip at level 2+
  - 0:39:21 Large language models · skip at level 3+ in llm
  - 0:44:06 AI agents and agentic AI · skip at level 3+ in llm
  - 0:56:02 Agent vs agentic AI vs Gen AI · skip at level 3+ in llm

Done when: Finish the AI basics video and the first 5 days of AI in 30 Days. Explain each lesson back to an AI in 3 lines.

### Python for AI  (12 h, skill: python, id: `python`)

Exactly the Python an AI engineer uses: data types, functions, classes, files, calling an LLM, APIs. Same as cohort session 1.

Focus: Classes, Structured output from an LLM, API calls

- [Python tutorial for AI (2 hours)](https://www.youtube.com/watch?v=6GuyMZ-cSzE) (video, 2:02:53)
  - 0:00:00 Introduction · skip at level 1+
  - 0:01:27 Why Python is popular in AI · skip at level 1+
  - 0:02:47 Python in the vibe coding era · skip at level 1+
  - 0:04:14 Installation · skip at level 1+
  - 0:07:01 Data types, lists, for loop · skip at level 2+
  - 0:21:29 Dicts and tuples · skip at level 2+
  - 0:31:24 Functions · skip at level 2+
  - 0:39:02 Classes · skip at level 3+
  - 0:47:23 Call an LLM · skip at level 3+ in llm
  - 0:59:09 Error handling · skip at level 3+
  - 1:05:39 Chatbot with memory · skip at level 3+ in llm
  - 1:10:15 Structured output · skip at level 3+ in llm
  - 1:14:34 File handling · skip at level 2+
  - 1:19:42 API calls with requests · skip at level 3+ in web
  - 1:26:26 FastAPI · skip at level 3+ in web
  - 1:33:03 Database interactions · skip at level 3+ in sql
  - 1:39:36 Project · always watch
- [Practice exercises](https://bit.ly/3k1mof5) (tool)
- [Codebasics Python playlist, for deeper basics](https://bit.ly/3X6CCC7) (video) · Only if a topic in the 2-hour video felt fast
- [Python in Hindi](https://bit.ly/3vmXrgw) (video)

Done when: Build a simple LLM app: a Streamlit chat page that calls a free Groq model and returns structured JSON.

### Git and GitHub  (3 h, skill: git, id: `git`)

Your portfolio lives on GitHub. An afternoon to start; you get fluent by shipping missions.

Focus: Branches and pull requests, A good README

- [Codebasics Git and GitHub playlist](https://bit.ly/3SECQQ7) (video)
- [Corey Schafer Git tutorial](https://bit.ly/3T0Yrmb) (video)

Done when: Create your GitHub profile README and push your LLM app.

### LLMs, embeddings and transformers  (5 h, skill: llm, id: `llm`)

How an LLM works, what embeddings are, and the settings you will tune every day. Cohort session 2.

Focus: Embeddings, Key LLM settings, LLM calls with JSON output

- [Agentic AI crash course: LLM part](https://www.youtube.com/watch?v=D74el9mvNak) (video, 2:23:53) · Watch up to 0:41:50 now. The rest comes in the RAG and agents weeks.
  - 0:00:00 Introduction · skip at level 1+
  - 0:01:53 What is Gen AI · skip at level 2+ in genai
  - 0:03:10 Traditional AI · skip at level 2+ in genai
  - 0:05:41 Transformer architecture · skip at level 3+
  - 0:11:13 LLM parameters · skip at level 3+
  - 0:13:28 LLMs explained with an analogy · skip at level 2+
  - 0:18:41 API key setup · skip at level 2+
  - 0:21:01 Simple LLM call using LangChain · skip at level 3+
- [Gen AI course: LLMs and embeddings](https://www.youtube.com/watch?v=d4yCWBGFCEs) (video, 3:19:26)
  - 0:00:29 What is Gen AI · skip at level 2+ in genai
  - 0:01:23 Gen AI evolution · skip at level 2+ in genai
  - 0:10:00 What is an LLM · skip at level 3+
  - 0:13:55 Embeddings and vector databases · skip at level 3+

Done when: Compare 3 temperature settings on the same prompt, and find the 3 most similar sentences in a list using embeddings.

### Vector databases and RAG  (8 h, skill: llm, id: `rag`)

The most hired-for AI skill. Vector DBs, chunking, hybrid search and re-ranking, the same ground as cohort sessions 3 to 5.

Focus: Chunking strategies, Hybrid search, Re-ranking, Access control on retrieval

- [Agentic AI crash course: RAG part](https://www.youtube.com/watch?v=D74el9mvNak) (video, 2:23:53)
  - 0:41:50 RAG theory · skip at level 3+
  - 0:47:52 Vector DB hands-on · skip at level 3+
  - 0:53:50 RAG hands-on · always watch
- [Gen AI course: RAG, LangChain and 2 projects](https://www.youtube.com/watch?v=d4yCWBGFCEs) (video, 3:19:26)
  - 0:21:24 Retrieval augmented generation · skip at level 3+
  - 0:28:16 Tooling for Gen AI · skip at level 2+
  - 0:29:14 LangChain fundamentals · skip at level 3+
  - 1:14:49 Project 1: equity research tool · skip at level 2+
  - 2:28:25 Project 2: retail Q&A tool · skip at level 2+
- [We built a RAG system for a real client](https://www.youtube.com/watch?v=-TlA_89Djkg) (video, 0:29:34)
- [Qdrant quickstart](https://qdrant.tech/documentation/quickstart/) (docs)
- [Docling: parse PDFs and Word files](https://github.com/docling-project/docling) (tool)

Done when: Build RAG in plain Python over 10 PDFs: Qdrant, citations, and an honest 'I don't know'.

### LinkedIn and online presence (core skill)  (3 h, skill: comms, id: `comms`)

Online presence is the new resume. Set it up in week 1, then post every mission you ship.

Focus: Comment on AI posts weekly, Post every mission

- [Death by PowerPoint (present simply)](https://youtu.be/Iwpi1Lm6dFo) (video)
- [Toastmasters](https://www.toastmasters.org/) (tool)
- [Codebasics Discord](https://discord.gg/r42Kbuk) (tool)

Done when: Fix your profile today. Comment meaningfully on 3 AI posts this week.

### Mission 1: Build a RAG (30 h)

{co} has thousands of pages of {docs}. Staff ask the same questions all day, and finance data must never reach the marketing team. Build a RAG chatbot that answers with citations and respects who is allowed to see what.

Build:
- Ingestion: parse, chunk, embed and store in a vector DB
- Retrieval with citations and an honest "I don't know"
- Hybrid search (keywords + vectors) and a re-ranker
- Role-based access filter on retrieval
- Simple chat UI in Streamlit
- Score yourself on the 50 eval questions

## Phase 2: Learn: APIs and agents

### APIs and FastAPI  (4 h, skill: web, id: `web`)

Agents call tools through APIs. Learn it by building a tiny service.

Focus: FastAPI routes and Pydantic, Calling your API as a tool

- [Python for AI: APIs and FastAPI part](https://www.youtube.com/watch?v=6GuyMZ-cSzE) (video, 2:02:53)
  - 1:19:42 API calls with requests · skip at level 2+
  - 1:26:26 FastAPI · always watch
- [FastAPI tutorial](https://bit.ly/497p6Ex) (video)
- [Pydantic docs](https://docs.pydantic.dev/) (docs)

Done when: Build a 3-endpoint FastAPI service and test it in Swagger.

### AI agents, LangGraph and multi-agent systems  (8 h, skill: llm, id: `agents`)

Tool calling, the ReAct loop, memory, LangGraph workflows and multi-agent design. Cohort sessions 6 to 8.

Focus: LangGraph state and conditional edges, Human in the loop, When a fixed workflow beats an agent

- [Agentic AI crash course: agents part](https://www.youtube.com/watch?v=D74el9mvNak) (video, 2:23:53)
  - 1:02:54 AI agent intro · skip at level 2+
  - 1:03:31 What is an AI agent · skip at level 2+
  - 1:10:18 ReAct loop · skip at level 3+
  - 1:10:49 AI agent hands-on · always watch
  - 1:21:28 Multi-agent systems · skip at level 3+
  - 1:21:48 Multimodal agent theory · skip at level 3+
  - 1:23:31 Multimodal agent hands-on · skip at level 3+
- [LangGraph tutorial](https://www.youtube.com/watch?v=CnXdddeZ4tQ) (video, 1:18:39)
  - 0:00:00 Introduction · skip at level 1+
  - 0:00:40 Agentic AI basics · skip at level 2+
  - 0:07:41 LangChain vs LangGraph · skip at level 2+
  - 0:13:08 Installation and setup · skip at level 2+
  - 0:19:00 Simple graph · skip at level 3+
  - 0:31:36 Graph with conditions · skip at level 3+
  - 0:36:55 Chatbot in LangGraph · skip at level 3+
  - 0:45:38 Chatbot with a tool · always watch
  - 0:56:03 Memory · always watch
  - 1:05:05 Tracing with LangSmith · always watch
  - 1:10:11 Human in the loop · always watch
- [LangChain Academy (free)](https://academy.langchain.com/) (course)

Done when: Build a LangGraph agent with 2 tools, memory and one human approval step.

### MCP and context engineering  (4 h, skill: llm, id: `mcp`)

MCP is how agents connect to real tools. Context engineering keeps long agent runs reliable. Cohort sessions 12 and 13.

Focus: Build your own MCP server, Context compaction and isolation

- [MCP clearly explained](https://www.youtube.com/watch?v=tzrwxLNHtRY) (video, 0:15:04)
- [Build your first MCP server](https://www.youtube.com/watch?v=jLM6n4mdRuA) (video, 0:13:53)
- [Build a production-ready MCP server (workshop)](https://www.youtube.com/watch?v=oG9yVmggMnE) (video, 1:42:06)

Done when: Expose one of your Mission 2 tools through your own MCP server and call it from Claude or Cursor.

### Evals, guardrails and tracing  (4 h, skill: llm, id: `evals`)

Companies ship AI only when they can measure it. Offline evals, LLM-as-judge, guardrails and tracing. Cohort session 9.

Focus: A 20-question eval set, LLM-as-judge, One guardrail

- [Agentic AI crash course: evals and guardrails](https://www.youtube.com/watch?v=D74el9mvNak) (video, 2:23:53)
  - 1:29:28 Evaluation · always watch
  - 1:34:07 Guardrails · always watch
- [LangGraph tutorial: tracing with LangSmith](https://www.youtube.com/watch?v=CnXdddeZ4tQ) (video, 1:18:39)
  - 1:05:05 Tracing with LangSmith · always watch
- [LangSmith](https://www.langchain.com/langsmith) (tool)

Done when: Add an eval harness to Mission 1: 20 test questions, an LLM judge and one guardrail.

### Mission 2: Agent Ops (30 h)

{co} support is drowning in {ticket}. Build an agent that reads each one, looks up the record through a tool, checks policy using your Mission 1 RAG, and either resolves it or hands it to a human.

Build:
- Agent graph: state, nodes, conditional edges, memory
- Expose {co} data as tools through your own MCP server
- Human-in-the-loop when confidence is low or the action is irreversible
- Measure: % auto-resolved and % correctly escalated
- Trace every run in LangSmith

## Phase 3: Learn: data and ML

### SQL and Pandas  (6 h, skill: sql, id: `data`)

Enough to clean and query data for Mission 3. Learn it on the mission dataset.

Focus: GROUP BY and JOIN, Pandas merges

- [SQL tutorial for beginners](https://www.youtube.com/watch?v=Rm0xH2Vpfi0) (video, 1:26:10)
  - 0:00:00 MySQL installation · skip at level 1+
  - 0:13:06 SELECT, WHERE, DISTINCT, LIKE, ORDER BY · skip at level 2+
  - 0:34:04 MIN, MAX, AVG, GROUP BY · skip at level 2+
  - 0:46:24 HAVING, calculated columns · skip at level 3+
  - 1:05:09 SQL joins · skip at level 3+
- [Codebasics Pandas playlist (videos 1 to 9)](https://www.youtube.com/playlist?list=PLeo1K3hjS3uuASpe-1LjfG5f14Bnozjwy) (video)
- [SQLBolt (interactive)](https://sqlbolt.com/) (tool)

Done when: Answer 8 questions on the Mission 3 dataset in Pandas and SQL.

### Math and stats intuition  (3 h, skill: stats, id: `math`)

No derivations. Just enough to know when a model's numbers are lying to you.

Focus: Distributions, Correlation vs causation

- [Codebasics stats playlist](https://bit.ly/3QrSXis) (video)
- [StatQuest](https://www.youtube.com/@statquest) (video)
- [Khan Academy statistics](https://www.khanacademy.org/math/statistics-probability) (course)

Done when: Explain p-value to a friend without jargon. Record yourself once.

### Machine learning (classical)  (8 h, skill: ml, id: `ml`)

Many AI engineer jobs still ask for it (see the job pulse). Know when a simple model beats an LLM, and how to measure it. The cohort assumes it; Bootcamp 4.0 teaches it in depth.

Focus: Overfitting, Precision, recall, F1, Random forest or XGBoost

- [Machine learning tutorial for beginners](https://www.youtube.com/watch?v=SkvBO4ROl3Q) (video, 5:24:57)
  - 0:00:00 Introduction · skip at level 1+
  - 0:03:47 What is ML · skip at level 1+
  - 0:13:33 Prerequisites · skip at level 1+
  - 0:16:18 Linear regression, one variable · skip at level 2+
  - 0:36:37 Linear regression, many variables · skip at level 2+
  - 0:42:44 Train test split · skip at level 2+
  - 0:54:12 Classification vs regression · skip at level 2+
  - 0:59:12 Logistic regression · skip at level 2+
  - 1:18:13 Classification report, confusion matrix · skip at level 3+
  - 1:28:51 Multiclass logistic regression · skip at level 3+
  - 1:41:29 Data cleaning and preparation · skip at level 3+
  - 2:10:23 SVM · skip at level 2+
  - 2:41:02 Overfitting and underfitting · skip at level 3+
  - 2:54:29 Bias and variance · skip at level 3+
  - 3:00:21 Decision tree · skip at level 2+
  - 3:18:11 Random forest · skip at level 3+
  - 3:30:26 Cross validation · skip at level 3+
  - 3:51:07 Grid search CV · skip at level 2+
  - 4:01:59 Ensembles: bagging and boosting · skip at level 3+
  - 4:08:59 Unsupervised learning · skip at level 2+
  - 4:14:39 K means · skip at level 2+
  - 4:27:50 Capstone project · always watch
- [Is statistical ML dead? (Dhaval)](https://www.linkedin.com/posts/dhavalsays_is-statistical-ml-dead-in-gen-ai-age-we-activity-7355439576363991040-JGxo) (article)

Done when: Train 3 models on one dataset, compare them, and post what surprised you.

### Mission 3: Hybrid Classifier (30 h)

{co} produces millions of {logs} a day. Calling an LLM for each line costs a fortune. Build a hybrid classifier: regex for the obvious, a trained ML or BERT model for the common, and an LLM only for the rare and messy.

Build:
- Feature engineering, train/test split, cross-validation
- Regex layer, ML or BERT layer, LLM fallback layer
- Compare accuracy, cost per 1,000 lines and latency per layer
- Serve it with FastAPI
- Track experiments in MLflow

## Phase 4: Learn: deploy, security and local AI

### Deploy: Docker, AWS and AgentCore  (6 h, skill: cloud, id: `cloud`)

Containers, a cloud account and agent deployment, so Mission 4 is about shipping, not setup pain. Cohort session 11.

Focus: Deploy and invoke an agent, Observability

- [Amazon Bedrock AgentCore tutorial](https://www.youtube.com/watch?v=cTBGIKAckKE) (video, 0:57:30)
  - 0:00:00 Introduction · skip at level 1+
  - 0:00:50 AgentCore and project overview · skip at level 2+
  - 0:04:40 Hugging Face, Groq setup · skip at level 2+
  - 0:07:12 Build a local agent · skip at level 2+ in llm
  - 0:14:40 AWS account setup · skip at level 2+
  - 0:17:02 AWS CLI · skip at level 2+
  - 0:18:19 Set up an AWS user · skip at level 2+
  - 0:25:31 Runtime: deploy the agent · always watch
  - 0:33:03 Runtime: invoke the agent · always watch
  - 0:37:46 Memory · skip at level 3+
  - 0:43:18 Memory: invoke · skip at level 3+
  - 0:50:01 Observability · always watch
  - 0:52:31 Identity, built-in tools, evaluations · skip at level 3+
  - 0:54:39 Gateways · skip at level 3+
  - 0:55:49 Policies · skip at level 3+
- [Docker tutorial](https://bit.ly/3uCNpeE) (video)
- [GitHub Actions docs](https://docs.github.com/actions) (docs)

Done when: Containerise your FastAPI service, run it with docker compose, then deploy your Mission 2 agent on AgentCore.

### AI security, cost and system design  (4 h, skill: none, id: `security`)

Ship safely and cheaply: prompt injection, PII, semantic caching, model routing, fallbacks. Cohort sessions 17 and 18.

Focus: Prompt injection, Semantic cache, Model routing

- [AI system design tutorial](https://www.youtube.com/watch?v=S6jy0T85DFs) (video, 0:43:12)
  - 0:00:00 Introduction · always watch
  - 0:05:58 API gateway and auth · always watch
  - 0:10:53 Guardrails · always watch
  - 0:13:59 Semantic cache · always watch
  - 0:17:15 Data freshness, CDC · always watch
  - 0:21:01 Human in the loop · always watch
  - 0:23:15 Model router, orchestrator · always watch
  - 0:30:03 Fallback provider · always watch
  - 0:35:14 Observability and monitoring · always watch
- [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/) (docs)
- [Prompt injection explained (Simon Willison)](https://simonwillison.net/series/prompt-injection/) (article)

Done when: Try 5 prompt injection attacks on your Mission 1 bot. Fix every one that works and note what you changed.

### Fine-tuning and local AI  (4 h, skill: llm, id: `finetune`)

When to fine-tune instead of RAG, LoRA and QLoRA, and running small models locally. Cohort sessions 14 and 20.

Focus: Fine-tune vs RAG, Run a small model locally

- [LLM fine-tuning crash course](https://www.youtube.com/watch?v=IIvORO248Zs) (video, 0:53:42)
  - 0:00:00 Introduction · skip at level 1+
  - 0:00:17 What is fine-tuning · skip at level 2+
  - 0:06:48 LoRA · skip at level 3+
  - 0:13:10 Quantization basics · skip at level 3+
  - 0:29:29 QLoRA · skip at level 3+
  - 0:34:37 Fine-tune Llama with Unsloth · always watch
- [Ollama: run models locally](https://ollama.com/) (tool)
- [vLLM docs](https://docs.vllm.ai/) (docs)

Done when: Run a small model locally with Ollama and route simple questions to it, hard ones to a big model.

### Mission 4: Ship It (24 h)

Demos do not get offers. Production does. Take your Mission 1 to 3 systems live on Azure or AWS with Docker, CI/CD, monitoring and a public link that {co} leadership can click. Then contribute to an open-source AI repo.

Build:
- Containerise with Docker and push to a registry
- CI/CD with GitHub Actions: lint, test, build, deploy
- Deploy on Azure or AWS with a public URL
- Security pass: prompt injection tests, no secrets in code, PII masked in logs
- Logging, latency and cost dashboard
- Raise a pull request on a "good first issue" in an AI repo
- Portfolio site on GitHub Pages linking all 4 missions

## Phase 5: Approach: get the job

### Resume, LinkedIn and GitHub portfolio  (3 h, skill: none, id: `resume`)

Your missions are your experience. Put them on top of a one-page resume, your LinkedIn Featured section and a GitHub portfolio. Cohort session 21.

Focus: One page, your 4 missions on top, Numbers in every bullet

- [Free resume templates (Overleaf)](https://www.overleaf.com/latex/templates/tagged/cv) (tool)
- [GitHub Pages for your portfolio](https://pages.github.com/) (tool)

Done when: Ship a one-page resume and a GitHub portfolio page, and add all 4 missions to your LinkedIn Featured section.

### Cold messages, cold calls and referrals  (4 h, skill: none, id: `outreach`)

Do not wait for replies to job ads. Reach the people who hire, with proof. Short messages, one mission link, a polite follow-up.

Focus: One mission link in every message, Follow up once, politely

- [This week's AI engineer jobs (from the job pulse)](https://github.com/codebasics-all/ai-engineer-mission-map/blob/main/data/ai-engineer-jobs.csv) (tool)
- [AI engineer jobs on LinkedIn](https://www.linkedin.com/jobs/search/?keywords=AI%20Engineer) (tool)
- [AI engineer jobs on Naukri](https://www.naukri.com/ai-engineer-jobs) (tool)
- [Codebasics Discord (ask for referrals)](https://discord.gg/r42Kbuk) (tool)

Done when: This week: 10 cold messages, 3 cold calls, 3 referral requests and 10 matched applications. Track every one.

### Interview prep: AI system design, DSA and mock interviews  (8 h, skill: dsa, id: `interview`)

Interviews test system design, coding basics and how well you explain your missions. Cohort sessions 18 and 21.

Focus: AI system design, Explaining your approach out loud

- [AI system design: interview questions](https://www.youtube.com/watch?v=S6jy0T85DFs) (video, 0:43:12)
  - 0:42:51 AI system design interview questions · always watch
- [Codebasics DSA playlist](https://bit.ly/3uiW2Lf) (video) · You can skip videos 15 to 19
- [LeetCode Top Interview 150](https://leetcode.com/studyplan/top-interview-150/) (tool)
- [Interview practice skill (free, for Claude)](https://github.com/codebasics-all/ai-engineer-mission-map/tree/main/skills/interview-practice) (tool)

Done when: Solve 15 interview problems out loud and do 2 recorded mock interviews.

## What 1,000 job posts map to (skill_map)

- Python → python
- LLMs and prompting → llm
- Generative AI → ai30
- RAG and vector databases → rag
- AI agents and tool calling → agents
- MCP → mcp
- LangChain or LlamaIndex → rag
- APIs and FastAPI → web
- SQL → data
- Cloud (AWS, Azure, GCP) → cloud
- Docker and Kubernetes → cloud
- MLOps and CI/CD → M4
- Evaluation and guardrails → evals
- Security, privacy, compliance → security
- Machine learning (classical) → ml
- Fine-tuning → finetune
- Deep learning (PyTorch, TensorFlow) → Bootcamp 4.0
- NLP → M3
- Computer vision → Bootcamp 4.0
- Data engineering (Spark, Airflow) → Not in this map
- Communication → comms
- Stakeholder management → interview
- Problem solving → interview
- Collaboration → git
- Ownership → M4
- Product thinking → M2
- Documentation and presenting → comms
- Mentoring and leadership → Not in this map
- Learning agility → ai30
