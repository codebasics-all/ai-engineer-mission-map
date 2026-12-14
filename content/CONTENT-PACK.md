# AI Engineer Mission Map: content pack

Version 2026.12.14.1500 · 14 Dec 2026 · generated from `content/mission-map.yaml`. Edit the YAML, not this file.

## Before you start

### Before you start: fit, study slot and LinkedIn  (3 h, skill: none, id: `start`)

Check that the role fits you before you invest months in it. The mindset: be an expert handyman. Strong fundamentals, wide knowledge of tools, and the judgement to pick the right tool for each job.

- [AI basics in one video](https://www.youtube.com/watch?v=VGFpV3Qj4as) (video, 1:00:44)
  - 0:00:00 Introduction · skip at level 1+
  - 0:00:16 AI family tree · skip at level 2+
  - 0:03:02 Machine learning · skip at level 2+ in ml
  - 0:15:55 Deep learning · skip at level 2+ in ml
  - 0:34:18 Generative AI · skip at level 3+ in genai
  - 0:36:50 Traditional AI vs Gen AI · skip at level 2+ in genai
  - 0:39:21 Large language models · skip at level 3+ in llm
  - 0:44:06 AI agents and agentic AI · skip at level 3+ in llm
  - 0:56:02 Agent vs agentic AI vs Gen AI · skip at level 3+ in llm
- [Codebasics Discord](https://discord.gg/r42Kbuk) (tool) · Ask questions and find a study partner
- [Also free: AI in 30 Days](https://codebasics.io/ai-in-30-days#tracks) (course) · Optional. 30 minutes a day, pick the Software Engineer or Fresher track

Done when: Watch AI basics in one video, fix your weekly study slot, set up your LinkedIn profile and join the Discord.

## Phase 1: Foundations (Python, Git, LLM basics)

### Python for AI  (12 h, skill: python, id: `python`)

Python and LLMs are the two most required skills, so they come first.

Focus: Classes, Files and exceptions, Structured output from an LLM

- [Python for AI crash course](https://www.youtube.com/watch?v=6GuyMZ-cSzE) (video, 2:02:53)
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

Done when: Finish the practice exercises, writing the code yourself.

### Git and GitHub  (3 h, skill: git, id: `git`)

Your portfolio lives on GitHub. An afternoon to start; you get fluent by shipping projects.

Focus: Branches and pull requests, A good README

- [Codebasics Git and GitHub playlist](https://bit.ly/3SECQQ7) (video)

Done when: Push your Python exercises to GitHub with a profile README.

### How LLMs work, prompt engineering and model APIs  (6 h, skill: llm, id: `llm`)

LLMs are the most required skill in AI engineer job posts.

Focus: Embeddings, Structured JSON output, Calling a model API

- [Agentic AI crash course: Gen AI and agentic AI basics](https://www.youtube.com/watch?v=D74el9mvNak) (video, 2:23:53) · Watch up to 0:41:50 now. The RAG and agent parts come in Phases 2 and 3.
  - 0:00:00 Introduction · skip at level 1+
  - 0:01:53 What is Gen AI · skip at level 2+ in genai
  - 0:03:10 Traditional AI · skip at level 2+ in genai
  - 0:05:41 Transformer architecture · skip at level 3+
  - 0:11:13 LLM parameters · skip at level 3+
  - 0:13:28 LLMs explained with an analogy · skip at level 2+
  - 0:18:41 API key setup · skip at level 2+
  - 0:21:01 Simple LLM call using LangChain · skip at level 3+

Done when: Make your first LLM API call from Python that returns clean JSON every time.

## Phase 2: RAG (chat with company data)

### RAG: embeddings, vector databases and retrieval  (8 h, skill: llm, id: `rag`)

RAG is one of the most required skills, and vector databases, LangChain and embeddings come with it. At AtliQ, roughly a third of AI projects need some form of RAG.

Focus: Chunking, Citations, Access control on retrieval, Retrieval vs generation errors

- [RAG explained: all about retrieval augmented generation](https://www.youtube.com/watch?v=dDkynerzV-Q) (video, 0:14:36) · Start here for RAG basics
  - 0:00:00 Introduction · skip at level 1+
  - 0:00:41 What is RAG · skip at level 2+
  - 0:02:00 Two stages of RAG · skip at level 3+
  - 0:05:44 Benefits of RAG · skip at level 2+
  - 0:06:19 Hands-on: telecom RAG project · always watch
  - 0:07:46 Real-life RAG applications · skip at level 2+
  - 0:08:16 Types of RAG · skip at level 3+
  - 0:13:49 Reference material · always watch
- [Agentic AI crash course: hands-on Gen AI and LangChain](https://www.youtube.com/watch?v=D74el9mvNak) (video, 2:23:53)
  - 0:18:41 API key setup · skip at level 2+
  - 0:21:01 Simple LLM call using LangChain · skip at level 3+
  - 0:41:50 RAG theory · skip at level 3+
  - 0:47:52 Vector DB hands-on · skip at level 3+
  - 0:53:50 RAG hands-on · always watch
- [Gen AI project playlist](https://bit.ly/4ilzEnX) (video)
- [Chroma docs](https://docs.trychroma.com/) (docs)

Done when: Explain the two stages of RAG, and build a tiny RAG over 5 PDFs with citations.

### Build: Mission 1: Build a RAG (30 h)

{co} has thousands of pages of {docs}. Staff ask the same questions all day, and finance data must never reach the marketing team. Build a RAG chatbot that answers with citations and respects who is allowed to see what.

Build:
- Ingestion: chunk, embed and store in a vector DB
- Retrieval with citations and an honest "I don't know"
- Role-based access filter on retrieval
- Simple chat UI in Streamlit
- Score your chatbot on at least 20 test questions with expected answers

## Phase 3: APIs and AI agents

### APIs with FastAPI and Pydantic  (4 h, skill: web, id: `web`)

Agents call tools, and tools are APIs. APIs are among the most required skills.

Focus: Validation, Calling your API as a tool

- [FastAPI tutorial](https://bit.ly/497p6Ex) (video)
- [Pydantic docs](https://docs.pydantic.dev/) (docs)

Done when: Build a 3-endpoint FastAPI service and test it in Swagger.

### AI agents: tool calling, LangGraph, MCP and multi-agent  (8 h, skill: llm, id: `agents`)

AI agents are among the most required skills, and the biggest gap between junior and senior job posts.

Focus: Tool calling, LangGraph state and conditional edges, Your own MCP server

- [Agentic AI crash course using LangChain: agents part](https://www.youtube.com/watch?v=D74el9mvNak) (video, 2:23:53)
  - 1:02:54 AI agent intro · skip at level 2+
  - 1:03:31 What is an AI agent · skip at level 2+
  - 1:10:18 ReAct loop · skip at level 3+
  - 1:10:49 AI agent hands-on · always watch
  - 1:21:28 Multi-agent systems · skip at level 3+
  - 1:29:28 Evaluation · always watch
  - 1:34:07 Guardrails · always watch
  - 1:36:41 Project 1: shopping agent · skip at level 2+
- [What is MCP?](https://www.youtube.com/watch?v=tzrwxLNHtRY) (video, 0:15:04)
- [Build your MCP server](https://www.youtube.com/watch?v=jLM6n4mdRuA) (video, 0:13:53)
- [Optional: CrewAI tutorial](https://www.youtube.com/watch?v=G42J2MSKyc8) (video) · CrewAI and AutoGen appear in few posts. Learn one framework well rather than all of them.

Done when: Build an agent with 2 tools and memory, and expose one tool through your own MCP server.

### Making agents reliable: guardrails, evaluation, observability  (4 h, skill: llm, id: `reliable`)

Agent reliability is new in the job data. Guardrails, LLM evaluation and observability now show up in real requirements.

Focus: One guardrail, An eval set, Tracing every run

- [Build agents that don't break: harness engineering explained](https://www.youtube.com/watch?v=T4Xjplt-ZKs) (video, 0:24:19)
  - 0:00:00 Harness engineering, simple explanation · skip at level 3+
  - 0:02:20 Code demo · always watch
- [JEV explained in 17 minutes, with code](https://www.youtube.com/watch?v=_yD790y_gq4) (video, 0:17:06)

Done when: Add a guardrail for irreversible actions and trace every run of your agent.

### Build: Mission 2: Agent Ops (30 h)

{co} support is drowning in {ticket}. Build an agent that reads each one, looks up the record through a tool, checks policy using your Mission 1 RAG, and either resolves it or hands it to a human.

Build:
- Agent that reads a ticket, looks up the record through a tool and checks policy using your Mission 1 RAG
- Expose the record lookup through your own MCP server
- Guardrail: a human approves every irreversible action
- Measure the share of tickets auto-resolved versus correctly escalated
- Trace every run with LangSmith or Langfuse

## Phase 4: Machine learning that still matters

### Data handling and just-enough statistics  (6 h, skill: sql, id: `data`)

You need clean data and enough statistics to know when a model's numbers are lying to you.

Focus: GROUP BY and joins, Correlation vs causation

- [Codebasics Pandas playlist](https://www.youtube.com/playlist?list=PLeo1K3hjS3uuASpe-1LjfG5f14Bnozjwy) (video)
- [SQL tutorial](https://www.youtube.com/watch?v=Rm0xH2Vpfi0) (video, 1:26:10)
  - 0:00:00 MySQL installation · skip at level 1+
  - 0:13:06 SELECT, WHERE, DISTINCT, LIKE, ORDER BY · skip at level 2+
  - 0:34:04 MIN, MAX, AVG, GROUP BY · skip at level 2+
  - 0:46:24 HAVING, calculated columns · skip at level 3+
  - 1:05:09 SQL joins · skip at level 3+
- [Codebasics statistics playlist](https://bit.ly/3QrSXis) (video)
- [StatQuest, when you get stuck](https://www.youtube.com/@statquest) (video)

Done when: Answer 8 questions on the Mission 3 dataset in Pandas and SQL.

### Machine learning that still matters  (10 h, skill: ml, id: `ml`)

Machine learning is still required in many posts, equally for freshers and experienced engineers. Statistical ML is often cheaper, faster and more accurate than an LLM, and knowing when to use which is what interviewers test.

Focus: Overfitting, Precision, recall, F1, Random forest or XGBoost

- [Machine learning full course for beginners](https://www.youtube.com/watch?v=SkvBO4ROl3Q) (video, 5:24:57)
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
- [Feature engineering playlist](https://bit.ly/3IFa3Yf) (video)
- [Is statistical ML dead in the Gen AI era?](https://www.linkedin.com/posts/dhavalsays_is-statistical-ml-dead-in-gen-ai-age-we-activity-7355439576363991040-JGxo) (article)

Done when: Train 3 models on one Kaggle dataset, compare them, and post what surprised you.

### Build: Mission 3: Hybrid Classifier (30 h)

{co} produces millions of {logs} a day. Calling an LLM for each line costs a fortune. Build a hybrid classifier: regex for the obvious, a trained ML or BERT model for the common, and an LLM only for the rare and messy.

Build:
- Regex for the obvious cases
- An ML model for the common ones
- An LLM only for the rare and messy ones
- Compare accuracy and cost per 1,000 lines for each layer
- Serve it with FastAPI and track experiments in MLflow

## Phase 5: Ship it (cloud, Docker, CI/CD, MLOps)

### Docker, CI/CD and one cloud  (6 h, skill: cloud, id: `cloud`)

Cloud is a core requirement, especially for senior roles. Azure leads, then AWS and GCP, so learn one well. CI/CD and Docker follow.

Focus: Dockerfile and docker compose, One cloud, well

- [Docker tutorial for beginners](https://www.youtube.com/watch?v=_YEUMen_khg) (video, 2:18:38)
  - 0:00:00 Introduction · skip at level 1+
  - 0:01:30 Story: the beginning · skip at level 2+
  - 0:03:56 Dhaval's real experience · skip at level 2+
  - 0:06:42 .venv vs container vs VM · skip at level 2+
  - 0:12:54 Install Docker · skip at level 1+
  - 0:14:42 Docker commands · skip at level 2+
  - 0:28:58 Docker architecture · skip at level 3+
  - 0:32:29 Docker Hub · skip at level 2+
  - 0:34:11 Your first Docker container · skip at level 2+
  - 0:48:48 Story: the middle · skip at level 2+
  - 0:49:15 Docker layers · skip at level 3+
  - 0:57:01 Volumes · skip at level 3+
  - 1:04:10 Multi-stage builds · skip at level 3+
  - 1:18:28 Networking · skip at level 3+
  - 1:40:20 Docker Compose · always watch
  - 2:13:49 Dockerize a RAG chatbot · always watch
  - 2:18:00 Story: the end · skip at level 2+
- [GitHub Actions docs](https://docs.github.com/actions) (docs)
- [Microsoft Learn: Azure training](https://learn.microsoft.com/training/azure/) (course)

Done when: Containerise your FastAPI service and run it with docker compose.

### MLOps, LLMOps and AI system design  (4 h, skill: cloud, id: `mlops`)

Production means tracking experiments, versioning models and watching latency and cost, and knowing how the pieces fit.

Focus: MLflow, Latency and cost monitoring, System design trade-offs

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
- [What is MLOps?](https://bit.ly/3R4uGA0) (video)
- [MLflow tutorial](https://www.youtube.com/watch?v=6ngxBkx05Fs) (video)

Done when: Track 3 experiments in MLflow and sketch the production design of your agent.

### Build: Mission 4: Ship It (24 h)

Demos do not get offers. Production does. Take your Mission 1 to 3 systems live on Azure or AWS with Docker, CI/CD, monitoring and a public link that {co} leadership can click. Then contribute to an open-source AI repo.

Build:
- Containerize your Phase 3 agent (Mission 2) and deploy it on Azure or AWS with a public link
- Add a GitHub Actions pipeline: lint, test, build, deploy
- Add a simple logging, latency and cost dashboard
- Raise one pull request on a "good first issue" in an open-source AI repository
- Publish a portfolio page on GitHub Pages that links all your projects

## Advanced AI engineering (optional)

Optional for freshers, recommended for experienced engineers. Takes your projects from working to production-grade, and gives you strong material for system design interviews.

### AI security basics  (3 h, skill: none, id: `security`)

Prompt injection, data leakage and over-powered agents are how AI apps get attacked.

Focus: Prompt injection, Input and output guards

- [OWASP Top 10 for LLM applications](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) (docs)

Done when: Attack your own RAG chatbot with prompt-injection attempts, then add input and output guards and show what they block.

### Context engineering, cost and latency  (3 h, skill: llm, id: `context`)

Deciding what goes into the context window keeps agents reliable. Caching and routing keep them cheap.

Focus: Context design, Caching and model routing

- [Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (article)
- [Build agents that don't break: harness engineering explained](https://www.youtube.com/watch?v=T4Xjplt-ZKs) (video, 0:24:19)
- [AI system design: cost, latency and quality trade-offs](https://www.youtube.com/watch?v=S6jy0T85DFs) (video, 0:43:12)
  - 0:13:59 Semantic cache · always watch
  - 0:23:15 Model router, orchestrator · always watch
  - 0:30:03 Fallback provider · always watch

Done when: Cut your agent's cost per request with caching and model routing, and report the before and after numbers.

### Multimodal AI and fine-tuning  (3 h, skill: llm, id: `finetune`)

Voice, image and document inputs to agents, and when fine-tuning beats prompting or RAG.

Focus: Fine-tune vs RAG, One multimodal input

- [Agentic AI crash course: multimodal agents](https://www.youtube.com/watch?v=D74el9mvNak) (video, 2:23:53)
  - 1:21:48 Multimodal agent theory · always watch
  - 1:23:31 Multimodal agent hands-on · always watch
- [LLM fine-tuning tutorial](https://www.youtube.com/watch?v=IIvORO248Zs) (video, 0:53:42)
  - 0:00:00 Introduction · skip at level 1+
  - 0:00:17 What is fine-tuning · skip at level 2+
  - 0:06:48 LoRA · skip at level 3+
  - 0:13:10 Quantization basics · skip at level 3+
  - 0:29:29 QLoRA · skip at level 3+
  - 0:34:37 Fine-tune Llama with Unsloth · always watch

Done when: Add voice or image input to one of your agents.

## Phase 6: Interviews and the job hunt

### Resume and a LinkedIn post for every project  (3 h, skill: none, id: `resume`)

By now you have four shipped projects: a RAG chatbot, an agent, a hybrid classifier and a live deployment. This phase turns them into offers.

Focus: One number in every bullet

- [Resume tips and templates](https://www.youtube.com/watch?v=buQSI8NLOMw) (video, 0:24:02)

Done when: A one-page resume with one quantified bullet per project, and a LinkedIn post for every project you shipped.

### AI system design and DSA interviews  (8 h, skill: dsa, id: `interview`)

Interviews test how you would build a RAG or agent system, coding basics, and how well you tell the story of each project.

Focus: AI system design, Explaining out loud

- [AI system design tutorial, now as interview practice](https://www.youtube.com/watch?v=S6jy0T85DFs) (video, 0:43:12)
  - 0:42:51 AI system design interview questions · always watch
- [Codebasics DSA playlist](https://bit.ly/3uiW2Lf) (video)
- [LeetCode Top Interview 150](https://leetcode.com/studyplan/top-interview-150/) (tool)
- [Interview practice skill (free, for Claude)](https://github.com/codebasics-all/ai-engineer-mission-map/tree/main/skills/interview-practice) (tool)

Done when: Answer 3 interview questions per project out loud and record yourself once. Solve 15 interview problems explaining each out loud. Run mock system design interviews with an AI assistant or a study partner.

### Cold messages, cold calls and referrals  (4 h, skill: none, id: `outreach`)

Do not wait for replies to job ads. Reach the people who hire, with proof: short messages, one project link, a polite follow-up.

Focus: One project link in every message, Follow up once, politely

- [This week's AI engineer jobs (from the job pulse)](https://github.com/codebasics-all/ai-engineer-mission-map/blob/main/data/ai-engineer-jobs.csv) (tool)
- [AI engineer jobs on LinkedIn](https://www.linkedin.com/jobs/search/?keywords=AI%20Engineer) (tool)
- [AI engineer jobs on Naukri](https://www.naukri.com/ai-engineer-jobs) (tool)
- [Codebasics Discord (ask for referrals)](https://discord.gg/r42Kbuk) (tool)

Done when: This week: 10 cold messages, 3 cold calls, 3 referral requests and 10 matched applications. Track every one.

## Career guidance Shorts

- [2027 Layoffs: Think Before You Take any Debt](https://www.youtube.com/shorts/mcS0smQHxww)
- [Skills alone won't get you HIRED!](https://www.youtube.com/shorts/SJeFX5ypW2g)
- [How can freshers break into Swiggy?](https://www.youtube.com/shorts/OVuOPNQk4MQ)
- [Do hiring managers care about your degree?](https://www.youtube.com/shorts/QH30081LoOY)
- [Do Soft Skills Matter in the AI Era?](https://www.youtube.com/shorts/-5dbsFxY6vg)
- [Service Company vs Product Company](https://www.youtube.com/shorts/b2xvgDIccSc)
- [The one thing that decides your coding interview](https://www.youtube.com/shorts/gaATwH58LCE)
- [Some freshers are moving faster than senior engineers right now](https://www.youtube.com/shorts/DmvXzQ2w7p8)
- [LeetCode Is Dead For AI Hiring. Here's What Replaced It.](https://www.youtube.com/shorts/FHj9smIRM58)
- [What Top AI Companies Really Look For When Hiring](https://www.youtube.com/shorts/g1qaqnA8PSI)

## Optional specializations

- **Deep learning and PyTorch**: You want to understand or train models, not just call them. [Deep learning playlist](https://bit.ly/3vOZ3zV), [PyTorch playlist (CampusX)](https://bit.ly/3K353Qg)
- **NLP**: Text classification or extraction where an LLM is too slow or costly. [NLP playlist](https://bit.ly/3XnjfEZ)
- **Computer vision**: Image or video use cases such as retail shelves or manufacturing defects. [Potato disease classification project](https://bit.ly/3QzkVJi)
- **Data platforms (Databricks, Spark)**: Enterprise data-heavy roles. [Databricks free edition tutorial](https://www.youtube.com/watch?v=761SQ9Hxbic)
- **NoSQL (MongoDB, Redis)**: Backend-heavy AI roles. [MongoDB University (free)](https://learn.mongodb.com/)

## What 1,000 job posts map to (skill_map)

- Python → python
- LLMs and prompting → llm
- Generative AI → start
- RAG and vector databases → rag
- AI agents and tool calling → agents
- MCP → agents
- LangChain or LlamaIndex → rag
- APIs and FastAPI → web
- SQL → data
- Cloud (AWS, Azure, GCP) → cloud
- Docker and Kubernetes → cloud
- MLOps and CI/CD → mlops
- Evaluation and guardrails → reliable
- Security, privacy, compliance → security
- Machine learning (classical) → ml
- Fine-tuning → finetune
- Deep learning (PyTorch, TensorFlow) → Optional specialization
- NLP → Optional specialization
- Computer vision → Optional specialization
- Data engineering (Spark, Airflow) → Optional specialization
- Communication → start
- Stakeholder management → interview
- Problem solving → interview
- Collaboration → git
- Ownership → M4
- Product thinking → M2
- Documentation and presenting → resume
- Mentoring and leadership → Not in this map
- Learning agility → start
