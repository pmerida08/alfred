FECHA_ES = "Montilla, 27 de noviembre de 2026"
FECHA_EN = "Montilla, Córdoba (Spain) · 27 November 2026"

_DEG = "I hold a Higher Technical Diploma in Web Application Development (2025) and a Master's in Generative AI and Innovation (2026)."
_GH = "My work is at github.com/pmerida08."

OFERTAS = [
{
 "slug": "Almedia-JuniorEngineerAI", "lang": "en", "wm": False,
 "empresa": "Almedia", "puesto_ref": "Junior Engineer (TypeScript / Python / AI) · Berlin",
 "subtitulo": "Junior Engineer · TypeScript, Python and LLM products in production",
 "perfil": "Junior engineer (Higher Technical Diploma in Web Application Development, 2025; Master's in Generative AI and Innovation, 2026) who ships products end to end. I run a live PWA in Next.js, TypeScript and Supabase with automated tests and continuous deployment, and a Python multi-agent system on the Claude API that has run 24/7 on my own Linux server since May 2026. I use AI coding tools every day and review, test and debug what they produce. English B2 (Cambridge, 2025).",
 "skills": [
    ("Code", ["TypeScript", "Python", "JavaScript", "React", "Next.js", "Node.js", "SQL", "REST APIs"]),
    ("AI / LLM", ["Claude API", "OpenAI API", "Gemini API", "Tool calling", "MCP", "RAG", "Embeddings", "pgvector"]),
    ("Data and infra", ["PostgreSQL", "Supabase with RLS", "pg_cron", "Linux", "systemd", "Proxmox", "CI/CD"]),
    ("Practice", ["Git", "Automated testing (Vitest)", "Claude Code", "Debugging in production"]),
 ],
 "bullets": ["laravel", "sync", "proxmox", "paneles"],
 "proyectos": ["streakode", "alfred", "lifevault", "elite"],
 "saludo": "Dear Almedia team,",
 "parrafos": [
  "I am applying for the Junior Engineer role, AI track, with TypeScript as my second choice. You ask for proof of depth through shipped projects, and that is what I can show: two systems I built alone that run every day. " + _DEG,
  "Streakode is a live PWA in Next.js, TypeScript and Supabase: streaks, XP, rankings and a daily challenge timed on the server, with row-level security, scheduled jobs in pg_cron, automated tests and push and email notifications. Alfred is a Python multi-agent system on the Claude API that has run 24/7 on my Linux server since May 2026, with tool calling, MCP and persistent memory. Keeping it alive taught me to read logs and trace failures to their cause: a silent CLI crash, an expired OAuth token, a file synced with the wrong line endings that broke a scheduled job.",
  "What attracts me is owning a problem from idea to production in a small team with a high bar, and that you expect AI tools to be used and their output checked, which is how I already work.",
  "I can relocate to Berlin, work from the office every weekday and start immediately. " + _GH,
 ],
},
{
 "slug": "Hunkemoller-AIAgentEngineer", "lang": "en", "wm": True,
 "empresa": "Hunkemöller", "puesto_ref": "AI Agent Engineer · Hilversum",
 "subtitulo": "AI Agent Engineer · Production agents with Anthropic models, MCP and human-in-the-loop",
 "perfil": "AI agent engineer (Higher Technical Diploma in Web Application Development, 2025; Master's in Generative AI and Innovation, 2026). Since May 2026 I have run a production multi-agent system on Anthropic models that works on real email, calendar, documents and spreadsheets: each agent has scoped tools exposed through MCP, read access by default, a human confirmation before any irreversible action and a log of what it did. I also build n8n and Make workflows and API integrations in Python and TypeScript. English B2 (Cambridge, 2025).",
 "skills": [
    ("AI agents", ["Anthropic Claude API", "Claude Code", "MCP", "Tool calling", "Human-in-the-loop", "Agent memory", "RAG", "OpenAI API", "Gemini API"]),
    ("Automation and integration", ["n8n", "Make", "REST APIs", "Webhooks", "Gmail, Google Calendar, Google Sheets, Notion and Telegram"]),
    ("Code", ["Python", "TypeScript", "JavaScript", "React", "Next.js", "SQL"]),
    ("Operations", ["Linux", "systemd services", "Logging and error tracking", "Git", "CI/CD"]),
 ],
 "bullets": ["sync", "paneles", "laravel", "proxmox"],
 "proyectos": ["alfred", "elite", "lifevault", "streakode"],
 "saludo": "Dear Hunkemöller AI Team,",
 "parrafos": [
  "I am applying for the AI Agent Engineer role. Your description of safe agents, with a named owner, read access by default, write access only with approval and a person who confirms consequential actions, is the design I have been running in production since May 2026. " + _DEG,
  "Alfred is a multi-agent system on the Claude API that runs 24/7 on my Linux server and works on real email, calendar, documents and spreadsheets. Each agent has its own tools exposed through MCP and a written permission policy per domain: it reads freely, but asks before it sends, deletes or spends, and logs what it did. When an agent gets something wrong I read the log, find whether the prompt, the tool or the integration failed, fix it and record the lesson so it does not repeat. At the Andalusian Digitalisation Agency I automated synchronisation between internal systems, so I know how to map a team's routine work before automating it.",
  "What attracts me is that you build one agent a month for real head-office roles and own each one after it ships. My gap is Microsoft 365 and Copilot Studio, which I have not used yet; Anthropic models and MCP, which you also use, are my daily tools.",
  "I would relocate to within commuting distance of Hilversum and can start immediately. " + _GH,
 ],
},
{
 "slug": "Genesys-AssociateAIMLEngineer", "lang": "en", "wm": True,
 "empresa": "Genesys", "puesto_ref": "Associate AI/ML Engineer · Conversational AI · Galway",
 "subtitulo": "Associate AI/ML Engineer · Conversational and agentic AI in Python",
 "perfil": "Early-career AI engineer (Higher Technical Diploma in Web Application Development, 2025; Master's in Generative AI and Innovation, 2026) with under two years of professional experience and a strong record of building conversational and agentic systems. I run a multi-agent assistant on the Claude API that talks to users through Telegram, transcribes voice with Whisper, calls tools and keeps memory across sessions, and I have built RAG chatbots over real documents. Python, prompt engineering and LLM APIs every day. English B2 (Cambridge, 2025).",
 "skills": [
    ("Conversational and agentic AI", ["LLM APIs (Claude, OpenAI, Gemini)", "Prompt engineering", "Multi-agent systems", "Tool calling", "MCP", "Dialogue memory", "Whisper speech-to-text"]),
    ("Retrieval and NLP", ["RAG", "Embeddings", "Semantic search", "pgvector"]),
    ("Code", ["Python", "TypeScript", "SQL", "REST APIs", "React"]),
    ("Engineering practice", ["Git", "Code review", "Automated testing", "CI/CD", "Linux"]),
 ],
 "bullets": ["sync", "laravel", "paneles", "proxmox"],
 "proyectos": ["alfred", "elite", "lifevault", "streakode"],
 "saludo": "Dear Genesys Talent Acquisition team,",
 "parrafos": [
  "I am applying for the Associate AI/ML Engineer role in the Conversational AI team. You are looking for someone early in their career, with less than two years of experience, who wants to work on virtual agents and agentic AI: that is where I have spent this year. " + _DEG,
  "Alfred, my main project, is a conversational multi-agent assistant on the Claude API that runs 24/7: users talk to it by text or voice through Telegram, Whisper transcribes the audio, a router hands the request to the right specialised agent, and each agent calls tools through MCP and keeps memory between sessions. In Estudiante Élite I built a tutoring assistant with RAG over a law syllabus and session memory, and in LifeVault semantic search with embeddings over the user's own documents.",
  "What attracts me is moving conversational AI from proof of concept to production for thousands of organisations, under the guidance of experienced engineers. My gap is classical ML: I know the concepts but have not trained models with PyTorch or scikit-learn in production, and I would work on it from the first week.",
  "I can relocate to Galway, work from the office on the hybrid schedule and start immediately. " + _GH,
 ],
},
{
 "slug": "MerantixMomentum-AIFullStackEngineer", "lang": "en", "wm": True,
 "empresa": "Merantix Momentum", "puesto_ref": "AI Full Stack Engineer · Berlin AI Campus",
 "subtitulo": "AI Full Stack Engineer · Python, TypeScript, React and LLM applications",
 "perfil": "Full-stack developer specialised in AI applications (Higher Technical Diploma in Web Application Development, 2025; Master's in Generative AI and Innovation, 2026). I build production apps in React, Next.js and TypeScript on PostgreSQL, Python backends and LLM features end to end: RAG, embeddings, agents with tool calling. I have maintained a production system in a public agency and run my own services 24/7 on Linux. English B2 (Cambridge, 2025).",
 "skills": [
    ("Full stack", ["Python", "TypeScript", "JavaScript", "React", "Next.js", "HTML5", "CSS3", "Tailwind", "REST APIs", "Laravel"]),
    ("Data", ["PostgreSQL", "SQL", "Supabase with RLS", "pg_cron", "pgvector"]),
    ("AI", ["Claude API", "OpenAI API", "Gemini API", "RAG", "Embeddings", "Agents and tool calling", "MCP"]),
    ("Deployment", ["Linux", "systemd", "Proxmox", "Netlify", "Vercel", "CI/CD", "Git"]),
 ],
 "bullets": ["laravel", "sync", "paneles", "proxmox"],
 "proyectos": ["streakode", "lifevault", "alfred", "elite"],
 "saludo": "Dear Merantix Momentum team,",
 "parrafos": [
  "I am applying for the AI Full Stack Engineer role. You want someone who brings AI solutions to life as applications people actually use, and who thinks about what should be built, not only what was asked: that is the kind of work I have done this year. " + _DEG,
  "Streakode is a live PWA in Next.js, TypeScript and Supabase with server-timed challenges, row-level security, scheduled jobs, automated tests and continuous deployment. LifeVault is an AI document SaaS with semantic search over embeddings and a chatbot with persistent context, and Alfred is a Python multi-agent system on the Claude API that runs on my own Linux server. Before that I maintained a production management system in Laravel and SQL and automated data flows between internal systems at the Andalusian Digitalisation Agency.",
  "What attracts me is working as the external AI team for real clients, next to ML and infrastructure engineers on the Berlin AI Campus. My gaps are AWS or GCP in production and NoSQL databases: I deploy on Linux servers, Netlify and Vercel, and cloud would be my first priority to learn.",
  "I can relocate to Berlin, work on site five days a week and start immediately. " + _GH,
 ],
},
{
 "slug": "01AI-AgenticSystemsEngineerOpenApplication", "lang": "en", "wm": True,
 "empresa": "01AI", "puesto_ref": "Open application · Agentic Systems (junior) · Remote / Dublin",
 "subtitulo": "Junior Agentic Systems Engineer · Scoped tools, human approval and tracing",
 "perfil": "Junior agentic systems engineer (Higher Technical Diploma in Web Application Development, 2025; Master's in Generative AI and Innovation, 2026). Since May 2026 I have run a production multi-agent system on the Claude API with tools exposed through MCP, a written permission policy per domain, human approval before irreversible actions and a log of every action I review to fix failures. Python and TypeScript, LLM APIs, RAG and automation with n8n. English B2 (Cambridge, 2025).",
 "skills": [
    ("Agent architecture", ["Claude API", "OpenAI API", "Gemini API", "Tool calling", "MCP", "Scoped permissions", "Human-in-the-loop approval", "Agent memory"]),
    ("Safety and quality", ["Action logging and tracing", "Error log and regression lessons", "Prompt-injection awareness"]),
    ("Code", ["Python", "TypeScript", "JavaScript", "React", "Next.js", "SQL", "REST APIs"]),
    ("Infra and automation", ["Linux", "systemd", "PostgreSQL", "Supabase", "n8n", "Make", "Git", "CI/CD"]),
 ],
 "bullets": ["sync", "laravel", "paneles", "proxmox"],
 "proyectos": ["alfred", "elite", "lifevault", "streakode"],
 "saludo": "Dear 01 team,",
 "parrafos": [
  "I am sending an open application for a junior position in your agentic systems work. Your Agentic Systems Engineer role is senior, but its description, agents that decide which tools to call, with which permissions and when to stop and ask a person, is exactly the problem I have been solving in production this year. " + _DEG,
  "Alfred is a multi-agent system on the Claude API that runs 24/7 on my Linux server and acts on real email, calendar, documents and spreadsheets. Each agent gets only the tools its domain needs, exposed through MCP; a standing-orders file per domain says what it may do alone and what needs my approval, and it must ask before sending, deleting or spending. Every action is logged, and each real failure goes into a written error log that the agents read before acting again. I have not yet built a formal evaluation suite, and that is what I most want to learn from a team that does it for clients.",
  "What attracts me is your focus on how an agent fails as much as how it demos, together with the EU AI Act governance work, which is where agentic systems in Europe are going.",
  "I can work remotely from Spain in European hours or relocate to Dublin, and start immediately. " + _GH,
 ],
},
]
