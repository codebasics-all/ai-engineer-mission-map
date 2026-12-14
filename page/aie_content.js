/* =====================================================================
   AI ENGINEER MISSION MAP  ·  CONTENT
   Sources: Codebasics AI Engineer Roadmap 2026 (SharePoint) and
   AI in 30 Days (Software Engineer + Fresher tracks).
   Edit content here. The app below reads only from this block.
   ===================================================================== */
const CONFIG = {
  version:'2026.12.14',
  updatedLabel:'14 Dec 2026',
  // Mission kits: one repo per mission under github.com/codebasics (see mission.repo).
  repoBase:'https://github.com/codebasics-all/ai-engineer-mission-map/tree/main/missions/',
  ai30:{se:'https://codebasics.io/ai-in-30-days#software-engineer', fresher:'https://codebasics.io/ai-in-30-days#fresher'},
  roadmapVideo:'https://youtu.be/zwUSZD3t_BU',
  suitability:'https://codebasics.io/survey/find-your-match-ds',
  jobsAnalysis:'https://github.com/codebasics/job-scrapper',
  discord:'https://discord.gg/r42Kbuk',
  bootcamp:'https://codebasics.io/bootcamps/ai-data-science-bootcamp-with-virtual-internship',
  hashtag:'#CodebasicsMissionMap',
  // Live content: the page checks this file when online and updates playlists and links. TODO(team): publish it.
  skillsUrl:'https://github.com/codebasics-all/ai-engineer-mission-map/tree/main/skills',
  pulseUrl:'https://raw.githubusercontent.com/codebasics-all/ai-engineer-mission-map/main/data/job-pulse.json',
  jobsUrl:'https://github.com/codebasics-all/ai-engineer-mission-map/blob/main/data/ai-engineer-jobs.csv',
  repoUrl:'https://github.com/codebasics-all/ai-engineer-mission-map',
  contentUrl:'https://raw.githubusercontent.com/codebasics-all/ai-engineer-mission-map/main/content/mission-map.json'
};

const DOMAINS = {
  retail: {label:'Retail & E-commerce', co:'AtliQ Mart', docs:'return, refund and delivery policies', ticket:'order complaints', txn:'orders', logs:'checkout and payment logs'},
  finance:{label:'Banking & Finance', co:'AtliQ Bank', docs:'loan, KYC and card policy documents', ticket:'customer service requests', txn:'card transactions', logs:'transaction and fraud-check logs'},
  health: {label:'Healthcare', co:'AtliQ Health', docs:'clinical SOPs and insurance policies', ticket:'patient and claim queries', txn:'claims', logs:'hospital system logs'},
  food:   {label:'Food Delivery', co:'AtliQ Eats', docs:'restaurant onboarding and refund policies', ticket:'delivery escalations', txn:'food orders', logs:'order and rider app logs'},
  mfg:    {label:'Manufacturing', co:'AtliQ Hardware', docs:'equipment manuals and maintenance SOPs', ticket:'maintenance work orders', txn:'work orders', logs:'machine and sensor logs'},
  hr:     {label:'HR & People', co:'AtliQ Technologies', docs:'HR policies and employee handbooks', ticket:'employee helpdesk tickets', txn:'leave and payroll records', logs:'HRMS access logs'}
};

const SKILLS = {
  python:{name:'Python', rx:/\b(python|pandas|numpy|jupyter|fastapi|pydantic)\b/gi},
  dsa:{name:'DSA', rx:/\b(data structures|algorithms|dsa|leetcode|java|c\+\+|javascript|typescript|golang|software engineer(?:ing)?|developer|sde)\b/gi},
  cs:{name:'CS fundamentals (OOP, DBMS, OS)', rx:/\b(operating systems?|dbms|computer networks?|oops|object[- ]oriented|computer science|b\.?tech|b\.?e\.? in computer)\b/gi},
  git:{name:'Git & GitHub', rx:/\b(git|github|gitlab|version control|bitbucket)\b/gi},
  sql:{name:'SQL & databases', rx:/\b(sql|mysql|postgres(?:ql)?|pandas|numpy|bigquery|snowflake)\b/gi},
  stats:{name:'Pandas & statistics', rx:/\b(statistics|statistical|hypothesis testing|linear algebra|calculus|probability|regression)\b/gi},
  ml:{name:'Machine learning', rx:/\b(machine learning|scikit-learn|sklearn|xgboost|random forest|deep learning|tensorflow|pytorch|nlp|computer vision|cnn)\b/gi},
  genai:{name:'AI coding tools', rx:/\b(chatgpt|claude|gemini|copilot|cursor|generative ai|genai|gen ai|notebooklm|perplexity)\b/gi},
  llm:{name:'LLMs, RAG & agents', rx:/\b(llms?|large language models?|prompt engineering|langchain|langgraph|llamaindex|crewai|rag|retrieval[- ]augmented|vector (?:db|database|store)|embeddings?|agentic|ai agents?|mcp|hugging ?face)\b/gi},
  web:{name:'APIs & FastAPI', rx:/\b(rest(?:ful)? apis?|apis?|fastapi|flask|django|node\.?js|backend|microservices?)\b/gi},
  cloud:{name:'Cloud, Docker & MLOps', rx:/\b(aws|azure|gcp|google cloud|docker|kubernetes|ci\/cd|github actions|mlops|mlflow|terraform)\b/gi},
  comms:{name:'Communication & LinkedIn', rx:/\b(stakeholders?|presentations?|storytelling|client[- ]facing|blog(?:ger|s)?|speaker|content creator|top voice|mentor(?:ing)?)\b/gi}
};

/* Fundamentals. gate = the mission this must be done before.
   ai30 = the AI in 30 Days lessons this fundamental reuses. */
/* Fundamentals, grouped into camps. gate = camp number: Camp N is trained before Mission N.
   Camp 5 = interview prep after Mission 4. links = the ordered playlist: [title, url, kind]
   kind: video | course | docs | tool. The live copy of these playlists is synced from GitHub. */
const CAMPS = {1:'Learn: foundations',2:'Learn: APIs and agents',3:'Learn: data and ML',4:'Learn: cloud and security',5:'Approach: get the job'};
/* Camps: where you learn. Each one is led by a commander. */
const CAMPINFO = {
  1:{name:'Base Camp', sub:'Python, Git, LLM basics and how to talk about your work', cmd:'hem'},
  2:{name:'Camp 2', sub:'APIs, tools and AI agents', cmd:'siddhant'},
  3:{name:'Camp 3', sub:'Data, the math behind AI and machine learning', cmd:'dhaval'},
  4:{name:'Camp 4', sub:'Docker, the cloud and AI security', cmd:'siddhant'},
  5:{name:'The Summit', sub:'Interview prep and the job hunt', cmd:'hem'}
};
/* Commanders: the faces of the Mission Map. Edit names, roles and lines here. */
const COMMANDERS = {
  dhaval:{name:'Dhaval Patel', short:'Dhaval', rank:'AI Engineering', img:'dhaval',
    teaches:['LLMs, RAG and agents','Machine learning','Math for AI','Data'],
    line:'Build first. Read only when you are stuck. That is how engineers learn.'},
  siddhant:{name:'Siddhant Pandey', short:'Siddhant', rank:'Code & Ship', img:'siddhant',
    teaches:['Python and Git','APIs and the web','Docker and cloud','Open source'],
    line:'If it is not on GitHub and live on a link, it did not happen.'},
  hem:{name:'Hemanand Vadivel', short:'Hem', rank:'Career & Mindset', img:'hem',
    teaches:['Stakeholder management','LinkedIn and personal brand','Interviews','Mindset'],
    line:'Skills get you into the room. The way you talk about them gets you the offer.'}
};
/* Which commander teaches each fundamental. */
const FUNDCMD = {security:'siddhant', zero:'hem', comms:'hem', ai30:'dhaval', llm:'dhaval', agents:'dhaval', data:'dhaval', math:'dhaval', ml:'dhaval', python:'siddhant', git:'siddhant', web:'siddhant', cloud:'siddhant', dsa:'siddhant'};
/* Ranks: you move up one rank each time you clear a stage. */
const RANKS = ['Recruit','Cadet','Specialist','Operator','Engineer','AI Engineer'];
/* The summit briefing. */
/* Camp briefings, shown when a learner opens a camp. */
const CAMPBRIEF = {
  1:'Welcome, recruit. Base Camp gets you ready: Python, Git, how LLMs work, and how to explain your work to people who are not engineers. Keep it light. You will learn the rest on the mission.',
  2:'Agents call tools, and tools are APIs. This camp makes you comfortable with APIs, FastAPI and agent frameworks, so Mission 2 feels like building, not reading.',
  3:'Mission 3 needs judgement: when regex is enough, when ML wins, and when only an LLM will do. Here you pick up the data, math and ML to make that call.',
  4:'Production is a different sport. Learn Docker, CI/CD and the cloud basics to put your work on a link that stays up, and the security basics so it does not leak data when it does.'
};
/* Page copy. Every line here can be changed from GitHub (content/mission-map.json > copy). */
const COPY = {
  heroLede:'Learn the skills AI engineer roles ask for, one camp and one mission at a time. About 2 to 3 months at 20 hours a week.',
  pact:'We do not promise you a job. We promise you the skills that keep you relevant, and the proof to go hunt for one.',
  routeLede:'Learn at camp. Prove it on the mission. Every mission you ship unlocks the next camp. Tap any stop for its briefing.',
  mottoA:'The camp teaches you.',
  mottoB:'The mission makes you.',
  mottoSub:'Do not think the learning stops when camp ends. Most of it happens on the mission, when the code breaks at 11 pm and you fix it anyway.',
  captainsLede:'One captain leads each camp and every mission. They tell you what to do, why it matters, and what good looks like.',
  pactLine:'The Mission Map does not guarantee a job. It guarantees the skills that keep you relevant in the market, and it helps you hunt for the job with proof.'
};
/* Job market pulse: share of recent AI engineer job posts that mention each skill.
   Filled from GitHub (content/mission-map.json > market), refreshed weekly by the team. Hidden until data exists.
   Shape: {updated:'13 Dec 2026', jobs:1000, source:'LinkedIn, India + US', skills:[['Python',82],['RAG',61,'rising'], ...]} */
let MARKET = null;
const SUMMIT = {cmd:'hem', story:'You have the skills and the proof. Now the hunt, at your own pace: a sharp one-page resume, a LinkedIn that shows your four missions, and interviews where you tell the story of what you built and why.'};
// Learning blocks and missions now come from content/mission-map.yaml (built into the page at build time).
const FUND = [];
const MISSIONS = [];
