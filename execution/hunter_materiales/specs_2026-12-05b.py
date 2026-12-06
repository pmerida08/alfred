FECHA_ES = "Montilla, 5 de diciembre de 2026"
FECHA_EN = "Montilla, Córdoba (Spain) · 5 December 2026"

_TIT_EN = "I hold a Higher Vocational Diploma in Web Application Development (2025) and a Master's in Generative AI & Innovation (2026)."

OFERTAS = [
{
 "slug": "FMIT-BackendEngineerAILLMs", "lang": "en", "wm": True,
 "empresa": "FMIT Technologies", "puesto_ref": "Backend Engineer – AI & LLMs · Málaga (hybrid)",
 "subtitulo": "Backend Engineer · LLM integrations, APIs, Python and PostgreSQL",
 "perfil": "Junior developer (Higher Vocational Diploma in Web Application Development, 2025; Master's in Generative AI & Innovation, 2026) who builds backend services around LLMs. I work with context windows, structured outputs, streaming and tool calling every day in my own projects, and I care about what happens after the demo: tests, logs and fixing what breaks. Python, TypeScript, SQL and REST APIs; Git and automated tests as a habit. Spanish native, English B2 (Cambridge, 2025).",
 "skills": [
    ("LLMs", ["Claude API", "OpenAI API", "Structured outputs", "Streaming", "Tool calling", "MCP", "RAG", "Embeddings", "Prompt design"]),
    ("Backend", ["Python", "TypeScript", "Node.js", "REST APIs", "PostgreSQL", "SQL", "Supabase", "PHP", "Laravel"]),
    ("Engineering practice", ["Git", "Automated tests (Vitest)", "Linux", "systemd", "Claude Code"]),
 ],
 "bullets": ["sync", "paneles", "laravel", "proxmox"],
 "proyectos": ["alfred", "lifevault", "elite", "streakode"],
 "saludo": "Hello FMIT team,",
 "parrafos": [
  "I am applying for the Backend Engineer – AI & LLMs role in Málaga. You say you value mindset and curiosity over years on a CV, and that you want someone who understands context windows, tokenization, streaming and structured outputs. That describes how I have spent the last year. " + _TIT_EN,
  "My main project, Alfred, is a set of Python services on the Claude API that runs 24/7 on a Linux server: each agent has its own tools, context and permission rules, and anything irreversible waits for human confirmation. When something fails, I log it and change the instructions or the code so it does not happen twice. In LifeVault I built a RAG chatbot with embeddings over PostgreSQL, and at the Andalusian Digitalisation Agency I automated data synchronisation between internal systems.",
  "My gap: my professional experience is a four-month internship, so I have not worked on a large shared backend codebase yet. I want to learn that from experienced engineers while building AI features that people actually use.",
  "I live in Andalusia and can relocate to Málaga and start immediately. My work is at github.com/pmerida08.",
 ],
},
{
 "slug": "Getnet-SoftwareEngineerAssociateAI", "lang": "en", "wm": True,
 "empresa": "Getnet Platforms (Santander)", "puesto_ref": "Software Engineer Associate · AI Engineer – Software Delivery Enablement · Madrid (hybrid)",
 "subtitulo": "AI Engineer · Reusable AI skills, agents and workflows for software delivery",
 "perfil": "Junior developer (Higher Vocational Diploma in Web Application Development, 2025; Master's in Generative AI & Innovation, 2026) who builds AI-assisted workflows for software work. In my own projects I write reusable skills, agent instructions, directives and templates for Claude Code, connect them to repositories, ticketing and documentation tools over MCP and APIs, and measure whether they actually save time. Python, TypeScript, Git and automated tests. Spanish native, English B2 (Cambridge, 2025).",
 "skills": [
    ("AI for delivery", ["Claude Code", "Reusable skills and prompts", "AI agents", "MCP", "RAG", "LLM APIs (Claude, OpenAI, Gemini)", "Workflow automation"]),
    ("Software engineering", ["Python", "TypeScript", "Git", "Automated tests (Vitest)", "REST APIs", "PostgreSQL"]),
    ("Tooling", ["Notion, ClickUp, GitHub", "n8n", "Linux", "systemd"]),
 ],
 "bullets": ["sync", "paneles", "proxmox", "laravel"],
 "proyectos": ["alfred", "streakode", "lifevault", "elite"],
 "saludo": "Hello Getnet Platforms team,",
 "parrafos": [
  "I am applying for the Software Engineer Associate role (AI Engineer – Software Delivery Enablement). You want someone who designs reusable AI skills, agents, prompts and templates and plugs them into repositories, ticketing systems and documentation platforms. That is what I do in my own projects. " + _TIT_EN,
  "Alfred, my main project, is organised as directives (written procedures), deterministic Python scripts and reusable skills that Claude Code loads when a task matches; it integrates GitHub, Notion, ClickUp and Gmail over MCP and runs 24/7 on a Linux server. I keep a log of the mistakes the agents make and turn each one into a rule, which is how I measure whether a workflow improves. In Streakode, automated tests run before every deploy.",
  "My gaps: I have not worked in payments, in a regulated enterprise or with a large CI/CD platform, and my professional experience is a four-month internship. I am interested in bringing what I have built for myself to engineering teams at scale.",
  "I can relocate to Madrid and start immediately. My work is at github.com/pmerida08.",
 ],
},
]
