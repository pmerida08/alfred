FECHA_ES = "Montilla, 24 de noviembre de 2026"
FECHA_EN = "Montilla, Córdoba (Spain) · 24 November 2026"

_IA = ("IA generativa y agentes", ["Claude API", "OpenAI API", "Gemini API", "Sistemas multiagente", "Tool calling", "MCP", "RAG", "Embeddings", "pgvector"])
_AI = ("Generative AI and agents", ["Claude API", "OpenAI API", "Gemini API", "Multi-agent systems", "Tool calling", "MCP", "RAG", "Embeddings"])

OFERTAS = [
{
 "slug": "Taptap-AIAutomationEngineer", "lang": "en", "wm": True,
 "empresa": "Taptap Digital", "puesto_ref": "AI & Automation Engineer (entry level) · Madrid, hybrid",
 "subtitulo": "AI & Automation Engineer · Agents, MCP, RAG and n8n workflows",
 "perfil": "Entry-level AI & automation engineer (Higher Technical Diploma in Web Application Development, 2025; Master's in Generative AI and Innovation, 2026). For the last year I have built agents on LLM APIs because I enjoy it: system prompts, tool calling, MCP servers, memory and RAG, plus n8n and Make workflows that connect Gmail, Notion, Google Sheets and Telegram. I read and extend TypeScript codebases and use Claude Code daily. English B2 (Cambridge, 2025).",
 "skills": [
    ("AI agents", ["Claude API", "OpenAI API", "Gemini API", "MCP", "Tool calling", "System prompts", "Agent memory", "RAG", "Embeddings", "pgvector"]),
    ("Automation", ["n8n", "Make", "Webhooks", "REST APIs", "Gmail, Notion, Google Sheets and Telegram integrations"]),
    ("Code", ["TypeScript", "JavaScript", "Python", "React", "Next.js", "Git", "Automated testing (Vitest)"]),
    ("Data and infra", ["PostgreSQL", "Supabase", "Linux", "systemd services", "Proxmox"]),
 ],
 "bullets": ["sync", "paneles", "laravel", "proxmox"],
 "proyectos": ["alfred", "elite", "lifevault", "streakode"],
 "saludo": "Dear Taptap AI & Automation team,",
 "parrafos": [
  "I am applying for the AI & Automation Engineer (entry level) role. Your description of someone who has spent the last year building things with LLMs because they found it interesting is an accurate description of me. I hold a Higher Technical Diploma in Web Application Development (2025) and a Master's in Generative AI and Innovation (2026).",
  "My main project, Alfred, is a multi-agent system on the Claude API that runs 24/7 on my own Linux server: specialised agents with their own system prompts, tools exposed through MCP, persistent memory and integrations with Gmail, Notion, Google Sheets and Telegram. When an agent gets something wrong I read the traces, fix the prompt, the tool or the integration and measure again. In Estudiante Élite I built a RAG layer over a law syllabus with n8n, and in LifeVault semantic search with embeddings in TypeScript and Supabase.",
  "What attracts me is that your agents are used company-wide by real colleagues, with feedback from day one, and that the role mixes agents, n8n workflows and real time in a TypeScript codebase. I have not used Grafana or Jira/Confluence integrations yet; they would be the first things I learn.",
  "I can relocate to Madrid and start immediately. My work is at github.com/pmerida08.",
 ],
},
{
 "slug": "Vigilia-DesarrolladorAgentesIA", "lang": "es", "wm": False,
 "empresa": "Vigilia", "puesto_ref": "Desarrollador/a · Murcia",
 "subtitulo": "Desarrollador de agentes de IA · Python, TypeScript y Claude API",
 "perfil": "Desarrollador junior (CFGS en Desarrollo de Aplicaciones Web, 2025; Máster en IA Generativa e Innovación, 2026) que construye agentes con la Claude API en Python y TypeScript. Mi proyecto principal es un agente en producción que actúa sobre el correo, el calendario y documentos reales, con permisos por dominio, confirmación antes de cualquier acción irreversible y registro de todo lo que hace. Integraciones con Telegram y transcripción de voz con Whisper. Inglés B2 (Cambridge, 2025).",
 "skills": [
    ("Agentes de IA", ["Claude API", "OpenAI API", "Gemini API", "Tool calling", "MCP", "Memoria persistente", "RAG", "Whisper"]),
    ("Desarrollo", ["Python", "TypeScript", "JavaScript", "APIs REST", "Webhooks", "PHP / Laravel", "React", "Next.js"]),
    ("Integraciones", ["Telegram", "Gmail", "Google Calendar", "Notion", "Google Sheets", "n8n", "Make"]),
    ("Datos y operación", ["PostgreSQL", "Supabase con RLS", "Linux", "Servicios systemd", "Git", "Tests automáticos (Vitest)"]),
 ],
 "bullets": ["sync", "laravel", "paneles", "proxmox"],
 "proyectos": ["alfred", "elite", "lifevault", "streakode"],
 "saludo": "Hola, equipo de Vigilia:",
 "parrafos": [
  "Me presento a la oferta de Desarrollador/a para construir vuestro agente interno. Lo que pedís, crear agentes con modelos de Claude, Gemini u OpenAI en Python o TypeScript con criterio de seguridad, es justo lo que llevo haciendo desde mayo en un sistema que uso a diario. Tengo el CFGS en Desarrollo de Aplicaciones Web (2025) y el Máster en IA Generativa e Innovación (2026).",
  "Alfred es un agente sobre la Claude API que corre 24/7 en un servidor Linux y actúa sobre cosas reales: correo, calendario, documentos y candidaturas como esta. Tiene permisos por dominio, pide confirmación antes de enviar, borrar o gastar, y deja registro de cada acción. Se maneja por Telegram, incluidas notas de voz transcritas; en Estudiante Élite ya había integrado Whisper para transcribir audio.",
  "Me atrae construir un proyecto propio desde cero con impacto en toda la organización y en un sector con turnos 24/7, donde un fallo del agente se nota. No he trabajado con ERPs, nóminas ni remesas bancarias, y es lo primero que estudiaría. Estoy dispuesto a hacer el cuestionario técnico.",
  "Puedo trasladarme a Murcia e incorporarme de inmediato. Mi trabajo está en github.com/pmerida08.",
 ],
},
{
 "slug": "Omniloy-JrForwardDeployedEngineer", "lang": "es", "wm": False,
 "empresa": "Omniloy", "puesto_ref": "Jr. Forward Deployed Engineer · Madrid",
 "subtitulo": "Jr. Forward Deployed Engineer · Agentes de IA, integraciones y despliegue con cliente",
 "perfil": "Desarrollador junior recién titulado (CFGS en Desarrollo de Aplicaciones Web, 2025; Máster en IA Generativa e Innovación, 2026) con base en Python y TypeScript. Construyo agentes de IA sobre la Claude API con integraciones por API, webhooks y Telegram, y he mantenido un sistema de gestión en producción en la Administración. Me gusta entender el proceso del usuario, explicarlo sin jerga y probarlo antes de ponerlo en marcha. Inglés B2 (Cambridge, 2025).",
 "skills": [
    ("Desarrollo", ["Python", "TypeScript", "JavaScript", "APIs REST", "Webhooks", "React", "Next.js", "PHP / Laravel"]),
    _IA,
    ("Integraciones", ["Telegram", "Gmail", "Notion", "Google Sheets", "n8n", "Make", "Whisper (voz a texto)"]),
    ("Datos y entrega", ["PostgreSQL", "Supabase", "SQL", "Git", "Tests automáticos (Vitest)", "Linux"]),
 ],
 "bullets": ["laravel", "sync", "paneles", "proxmox"],
 "proyectos": ["alfred", "elite", "lifevault", "streakode"],
 "saludo": "Hola, equipo de Omniloy:",
 "parrafos": [
  "Me presento a la oferta de Jr. Forward Deployed Engineer. Me encaja un puesto que combina programar en Python y TypeScript con estar cerca de quien usa la solución, y la sanidad es un sitio donde automatizar bien se nota. Tengo el CFGS en Desarrollo de Aplicaciones Web (2025) y el Máster en IA Generativa e Innovación (2026).",
  "En la Agencia de Digitalización Andaluza mantuve un sistema de gestión en producción con Laravel y SQL, monté flujos que sincronizaban sistemas internos por API y atendí incidencias de usuarios reales. Por mi cuenta he construido Alfred, un sistema de agentes en Python sobre la Claude API integrado con Gmail, Notion y Telegram, con notas de voz transcritas, y Estudiante Élite, un asistente con RAG y transcripción de audio con Whisper.",
  "Me atrae acompañar las implantaciones de principio a fin: entender el proceso de la clínica, validar antes de poner en marcha y documentar lo aprendido. No he integrado aún sistemas HIS/EHR ni telefonía, y serían lo primero que aprendería.",
  "Puedo trasladarme a Madrid o Valencia e incorporarme de inmediato. Mi trabajo está en github.com/pmerida08.",
 ],
},
{
 "slug": "JAKALA-JuniorSoftwareEngineer", "lang": "es", "wm": False,
 "empresa": "JAKALA", "puesto_ref": "Junior Software Engineer (DxP) · Pamplona",
 "subtitulo": "Junior Software Engineer · React, Next.js y desarrollo asistido por IA",
 "perfil": "Desarrollador junior (CFGS en Desarrollo de Aplicaciones Web, 2025; Máster en IA Generativa e Innovación, 2026) centrado en React, Next.js y TypeScript. Tengo una PWA en producción con tests automáticos y despliegue continuo, y he mantenido un sistema de gestión en producción con Laravel y SQL. Uso IA a diario para desarrollar con espíritu crítico: especifico, reviso y pruebo lo que genera antes de darlo por bueno. Inglés B2 (Cambridge, 2025).",
 "skills": [
    ("Desarrollo web", ["React", "Next.js", "TypeScript", "JavaScript", "HTML y CSS", "Tailwind", "APIs REST", "PHP / Laravel"]),
    ("Calidad", ["Tests automáticos (Vitest)", "Git", "CI/CD", "Clean code", "Revisión de código generado por IA"]),
    ("Datos", ["PostgreSQL", "Supabase con RLS", "SQL", "MySQL"]),
    _IA,
 ],
 "bullets": ["laravel", "sync", "paneles", "proxmox"],
 "proyectos": ["streakode", "lifevault", "alfred", "elite"],
 "saludo": "Hola, equipo de JAKALA:",
 "parrafos": [
  "Me presento a la oferta de Junior Software Engineer para el equipo de DxP en Pamplona. Trabajo sobre todo con React y Next.js, y comparto vuestra forma de usar la IA: para acelerar y explorar, sin delegar el criterio técnico. Tengo el CFGS en Desarrollo de Aplicaciones Web (2025) y el Máster en IA Generativa e Innovación (2026).",
  "Streakode, mi proyecto más reciente, es una PWA en producción hecha con Next.js, TypeScript y Supabase, con tests automáticos, despliegue continuo y un reto diario cronometrado en servidor. En la Agencia de Digitalización Andaluza mantuve y amplié un sistema de gestión con Laravel, JavaScript y SQL, depurando código que no era mío. Y en Alfred automaticé tareas repetitivas con agentes de IA, que es lo que pedís para el ciclo de desarrollo.",
  "Me atrae construir funcionalidades de principio a fin junto a negocio y diseño, y la parte de mejorar cómo trabaja el equipo con IA. Mi experiencia profesional es menor que el año que pedís; la compenso con productos publicados que se pueden revisar.",
  "Puedo trasladarme a Pamplona e incorporarme de inmediato. Mi trabajo está en github.com/pmerida08.",
 ],
},
{
 "slug": "VERINGER-JuniorDigitalTransformationDeveloper", "lang": "es", "wm": False,
 "empresa": "VERINGER ENGINEERING", "puesto_ref": "Junior Digital Transformation Developer (2183) · Madrid",
 "subtitulo": "Junior Digital Transformation Developer · Automatización de procesos, APIs y datos",
 "perfil": "Técnico Superior en Desarrollo de Aplicaciones Web (2025) con Máster en IA Generativa e Innovación (2026) y menos de un año de experiencia profesional. He automatizado procesos con flujos entre sistemas por API, paneles con datos actualizados a diario e integraciones con n8n y Make. Trabajo con SQL, APIs y conectores, y aprendo herramientas nuevas rápido. Inglés B2 (Cambridge, 2025).",
 "skills": [
    ("Automatización", ["n8n", "Make", "Webhooks", "APIs REST", "Conectores con Gmail, Notion y Google Sheets", "Agentes de IA"]),
    ("Datos", ["SQL", "PostgreSQL", "MySQL", "Supabase", "Paneles y reporting"]),
    ("Desarrollo", ["JavaScript", "TypeScript", "Python", "PHP / Laravel", "React", "Next.js", "Git"]),
    ("IA", ["Claude API", "OpenAI API", "Gemini API", "RAG", "Prompt engineering"]),
 ],
 "bullets": ["sync", "paneles", "laravel", "proxmox"],
 "proyectos": ["alfred", "elite", "lifevault", "streakode"],
 "saludo": "Hola, equipo de VERINGER:",
 "parrafos": [
  "Me presento a la oferta de Junior Digital Transformation Developer (2183). Buscáis un titulado de FP de Grado Superior con menos de un año de experiencia y ganas de digitalizar procesos: ese es mi perfil. Tengo el CFGS en Desarrollo de Aplicaciones Web (2025) y el Máster en IA Generativa e Innovación (2026).",
  "En la Agencia de Digitalización Andaluza monté flujos de sincronización automática entre sistemas internos por API, que eliminaron la gestión manual de datos, y paneles en tiempo real alimentados a diario. Por mi cuenta automatizo procesos con n8n, Make y agentes de IA conectados a Gmail, Notion y Google Sheets.",
  "Me atrae el puesto porque es transformación digital aplicada a un área concreta, aprovisionamiento, con usuarios que notan el cambio. No he trabajado con Power Apps, Power Automate ni Power BI, pero son la versión de Microsoft de lo que ya hago con conectores, SQL y APIs, y es lo primero que aprendería.",
  "Puedo trasladarme a Madrid e incorporarme de inmediato. Mi trabajo está en github.com/pmerida08.",
 ],
},
{
 "slug": "RDT-JuniorProcurementDigitalTransformationDeveloper", "lang": "es", "wm": False,
 "empresa": "RDT", "puesto_ref": "Junior Procurement Digital Transformation Developer · Alcobendas",
 "subtitulo": "Junior Digital Transformation Developer · Automatización de procesos, APIs y datos",
 "perfil": "Técnico Superior en Desarrollo de Aplicaciones Web (2025) con Máster en IA Generativa e Innovación (2026) y menos de un año de experiencia profesional. He automatizado procesos con flujos entre sistemas por API, paneles con datos actualizados a diario e integraciones con n8n y Make. Trabajo con SQL, APIs y conectores, y aprendo herramientas nuevas rápido. Inglés B2 (Cambridge, 2025).",
 "skills": [
    ("Automatización", ["n8n", "Make", "Webhooks", "APIs REST", "Conectores con Gmail, Notion y Google Sheets", "Agentes de IA"]),
    ("Datos", ["SQL", "PostgreSQL", "MySQL", "Supabase", "Paneles y reporting"]),
    ("Desarrollo", ["JavaScript", "TypeScript", "Python", "PHP / Laravel", "React", "Next.js", "Git"]),
    ("IA", ["Claude API", "OpenAI API", "Gemini API", "RAG", "Prompt engineering"]),
 ],
 "bullets": ["sync", "paneles", "laravel", "proxmox"],
 "proyectos": ["alfred", "elite", "lifevault", "streakode"],
 "saludo": "Hola, equipo de RDT:",
 "parrafos": [
  "Me presento a la oferta de Junior Procurement Digital Transformation Developer. Pedís un titulado en DAM, DAW o similar con menos de un año de experiencia para digitalizar el aprovisionamiento de un cliente de Oil&Gas: tengo el CFGS en Desarrollo de Aplicaciones Web (2025) y el Máster en IA Generativa e Innovación (2026).",
  "En la Agencia de Digitalización Andaluza monté flujos de sincronización automática entre sistemas internos por API, que eliminaron la gestión manual de datos, y paneles en tiempo real alimentados a diario. Por mi cuenta automatizo procesos con n8n, Make y agentes de IA conectados a Gmail, Notion y Google Sheets.",
  "Me atrae incorporarme a un equipo pequeño de digitalización ya en marcha, con usuarios de negocio cerca. No he trabajado con Power Apps, Power Automate ni Power BI, pero son la versión de Microsoft de lo que ya hago con conectores, SQL y APIs, y es lo primero que aprendería.",
  "Puedo trasladarme a Madrid e incorporarme de inmediato. Mi trabajo está en github.com/pmerida08.",
 ],
},
{
 "slug": "Viaplay-JuniorFullstackDeveloper", "lang": "en", "wm": False,
 "empresa": "Viaplay Group", "puesto_ref": "Junior Fullstack Developer · Barcelona",
 "subtitulo": "Junior Fullstack Developer · TypeScript, React and AI-assisted engineering",
 "perfil": "Junior fullstack developer (Higher Technical Diploma in Web Application Development, 2025; Master's in Generative AI and Innovation, 2026) working in TypeScript, React and Next.js. I build with AI agents every day using spec-driven workflows: I write the specification and context, define validation steps and review every change before it ships. I have a live PWA with automated tests and continuous deployment. English B2 (Cambridge, 2025).",
 "skills": [
    ("Web", ["TypeScript", "JavaScript", "React", "Next.js", "Node.js", "REST APIs", "HTML and CSS", "PHP / Laravel"]),
    ("AI-assisted engineering", ["Claude Code", "Spec-driven workflows", "Review of AI-generated code", "Automated testing (Vitest)"]),
    ("Delivery", ["Git", "CI/CD", "Linux", "Serverless (Supabase Edge Functions)"]),
    ("Data", ["PostgreSQL", "Supabase with RLS", "SQL"]),
 ],
 "bullets": ["laravel", "sync", "paneles", "proxmox"],
 "proyectos": ["streakode", "alfred", "lifevault", "elite"],
 "saludo": "Dear Viaplay team,",
 "parrafos": [
  "I am applying for the Junior Fullstack Developer role in Barcelona. What stood out to me is how much of the role is about working well with AI agents: specifications, context, validation and reviewing generated code. That is how I build every day. I hold a Higher Technical Diploma in Web Application Development (2025) and a Master's in Generative AI and Innovation (2026).",
  "Streakode is a live PWA built with Next.js, TypeScript and Supabase, with automated tests, continuous deployment and a daily challenge timed on the server. I built it with Claude Code from written specs, reviewing each change for correctness and security. Alfred, my multi-agent system on the Claude API, taught me where agents help and where human judgement is needed. Professionally, I maintained a production management system in Laravel, JavaScript and SQL.",
  "I like that your team owns a clear part of the customer journey and is measured on conversion. I have not used AWS Lambda or DynamoDB in production; my serverless experience is with Supabase, and AWS would be the first thing I learn.",
  "I can relocate to Barcelona and start immediately. My work is at github.com/pmerida08.",
 ],
},
{
 "slug": "betzemeier-SoftwareDeveloperAISolutions", "lang": "en", "wm": True,
 "empresa": "betzemeier automotive software", "puesto_ref": "Software Developer AI Solutions (m/f/d) · Valencia",
 "subtitulo": "Software Developer AI Solutions · LLM features, MCP, RAG and fullstack TypeScript",
 "perfil": "Junior software developer (Higher Technical Diploma in Web Application Development, 2025; Master's in Generative AI and Innovation, 2026) who builds LLM-based features end to end: prompt and context design, tool calling, MCP, RAG and evaluation of AI output, plus the TypeScript and Python services and interfaces around them. I use AI coding assistants daily and review everything they produce. English B2 (Cambridge, 2025); legal right to work in Spain.",
 "skills": [
    _AI,
    ("Fullstack", ["TypeScript", "JavaScript", "React", "Next.js", "Python", "Node.js", "REST APIs", "PHP / Laravel"]),
    ("Data", ["PostgreSQL", "pgvector", "Supabase", "SQL"]),
    ("Tools and ops", ["Claude Code", "Git", "CI/CD", "Automated testing (Vitest)", "Linux", "systemd services"]),
 ],
 "bullets": ["sync", "laravel", "paneles", "proxmox"],
 "proyectos": ["alfred", "lifevault", "elite", "streakode"],
 "saludo": "Dear betzemeier team,",
 "parrafos": [
  "I am applying for the Software Developer AI Solutions role at your new Valencia hub. Of the qualifications you list, I bring LLM development with MCP and context management, daily use of AI development tools, B2 English and the right to work in Spain. I hold a Higher Technical Diploma in Web Application Development (2025) and a Master's in Generative AI and Innovation (2026).",
  "Alfred is a multi-agent system on the Claude API that runs 24/7 on a Linux server: agents with persistent memory, tools exposed through MCP and integrations that automate real workflows. LifeVault combines a React interface with semantic search over embeddings, so users can review what the AI retrieved. Estudiante Élite adds RAG over domain documents. In every case I evaluate the AI output before trusting it.",
  "I am drawn to building interfaces that let users understand and control AI results in a concrete domain like dealerships and workshops. I do not have three years of experience, nor have I used NATS, Event Sourcing or Kubernetes; these are the gaps I would close first.",
  "I can relocate to Valencia and start immediately. My work is at github.com/pmerida08.",
 ],
},
{
 "slug": "Goviideo-AIOpsConsultant", "lang": "es", "wm": True,
 "empresa": "Goviideo Interactive", "puesto_ref": "AI Ops & Consultant · Consultoría, automatización e implantación de IA",
 "subtitulo": "AI Ops & Consultant · Automatización con n8n, APIs e IA aplicada a procesos",
 "perfil": "Desarrollador junior (CFGS en Desarrollo de Aplicaciones Web, 2025; Máster en IA Generativa e Innovación, 2026) especializado en automatizar procesos con n8n, Make, APIs, webhooks y modelos de IA que extraen datos y preparan borradores que revisa una persona. Inglés B2 (Cambridge, 2025).",
 "skills": [
    ("Automatización", ["n8n", "Make", "Webhooks", "APIs REST", "Gmail, Notion, Google Sheets y Telegram", "Gestión de errores y duplicados"]),
    ("IA aplicada", ["Claude API", "OpenAI API", "Gemini API", "Extracción de datos de documentos", "RAG", "Agentes con revisión humana"]),
    ("Código", ["JavaScript", "TypeScript", "Python", "SQL", "PHP / Laravel"]),
    ("Datos y entrega", ["PostgreSQL", "Supabase", "Git", "Linux", "Documentación y formación de usuarios"]),
 ],
 "bullets": ["sync", "paneles", "laravel", "proxmox"],
 "proyectos": ["alfred", "elite", "lifevault", "streakode"],
 "saludo": "Hola, equipo de Goviideo:",
 "parrafos": [
  "Me presento a la oferta de AI Ops & Consultant. Diagnosticar un proceso, automatizarlo con n8n, APIs e IA y medir si de verdad ahorra tiempo es el trabajo que más disfruto. Tengo el CFGS en Desarrollo de Aplicaciones Web (2025) y el Máster en IA Generativa e Innovación (2026); no es un grado universitario, y prefiero decirlo desde el principio.",
  "La automatización que me pedís que describa: Alfred revisa a diario mi bandeja de Gmail, clasifica los correos, extrae los datos de las ofertas de empleo, puntúa el encaje y prepara borradores de CV y carta que yo reviso antes de enviar. Lo construí entero (agentes en Python sobre la Claude API, integraciones con Gmail, Notion, Google Sheets y Telegram). Los fallos de integración quedan registrados y nada irreversible sale sin confirmación. En la Agencia de Digitalización Andaluza monté flujos que sincronizaban sistemas internos por API.",
  "Me atrae el primer reto que planteáis, un flujo de seguimiento comercial que centralice solicitudes y avise de pendientes, y convertir los pilotos en un servicio replicable, midiendo el resultado frente al proceso anterior.",
  "Puedo trasladarme a Madrid e incorporarme en enero de 2027. Mi trabajo está en github.com/pmerida08.",
 ],
},
{
 "slug": "Zerintia-TecnicoProductoDesarrollo", "lang": "es", "wm": False,
 "empresa": "Zerintia Technologies", "puesto_ref": "Técnico de Producto y Desarrollo · Madrid",
 "subtitulo": "Técnico de Producto y Desarrollo · SaaS, análisis funcional e IA",
 "perfil": "Desarrollador junior (CFGS en Desarrollo de Aplicaciones Web, 2025; Máster en IA Generativa e Innovación, 2026) con producto propio publicado: he definido, diseñado y desarrollado SaaS y PWAs de principio a fin, desde los requisitos y la experiencia de usuario hasta el despliegue. Experiencia en un sistema de gestión en producción y en integración de IA en productos. Inglés B2 (Cambridge, 2025).",
 "skills": [
    ("Producto", ["Análisis de requisitos", "Diseño funcional", "UX/UI", "Prototipado", "Validación con usuarios"]),
    ("Desarrollo", ["TypeScript", "JavaScript", "React", "Next.js", "React Native", "Python", "PHP / Laravel", "APIs REST"]),
    _IA,
    ("Datos y entrega", ["PostgreSQL", "Supabase", "SQL", "Git", "CI/CD", "Tests automáticos (Vitest)"]),
 ],
 "bullets": ["laravel", "sync", "paneles", "proxmox"],
 "proyectos": ["lifevault", "streakode", "alfred", "elite"],
 "saludo": "Hola, equipo de Zerintia:",
 "parrafos": [
  "Me presento a la oferta de Técnico de Producto y Desarrollo. Me interesa el punto en que se cruzan producto y desarrollo: definir qué hace falta, diseñarlo y construirlo. Tengo el CFGS en Desarrollo de Aplicaciones Web (2025) y el Máster en IA Generativa e Innovación (2026); no es un grado universitario, aunque sí formación técnica específica.",
  "He llevado productos propios de la idea a producción. LifeVault es un SaaS de documentos con un asistente de IA y búsqueda semántica, en React Native y Supabase; Streakode, una PWA con rachas y reto diario, con tests y despliegue continuo. En ambos definí funcionalidades, diseñé la interfaz y validé con usuarios. En la Agencia de Digitalización Andaluza mantuve un sistema de gestión en producción con Laravel y SQL.",
  "Me atrae evolucionar plataformas SaaS que integran IA en procesos industriales, y la parte de investigar tecnologías nuevas aplicables al producto. No he trabajado con IoT ni realidad aumentada, que serían lo primero que aprendería.",
  "Puedo trasladarme a Madrid e incorporarme de inmediato. Mi trabajo está en github.com/pmerida08.",
 ],
},
]

import copy as _c
_rdt = next(o for o in OFERTAS if o["slug"].startswith("RDT-"))
_adyd = _c.deepcopy(_rdt)
_adyd.update({"slug": "ADYD-JuniorProcurementDigitalTransformationDeveloper", "empresa": "ADYD Group",
              "puesto_ref": "Junior Procurement Digital Transformation Developer · Madrid", "saludo": "Hola, equipo de ADYD Group:"})
OFERTAS.append(_adyd)

OFERTAS.append({
 "slug": "EADA-JuniorFullStackDeveloper", "lang": "es", "wm": False,
 "empresa": "EADA Business School", "puesto_ref": "Junior Full Stack Developer · Barcelona",
 "subtitulo": "Junior Full Stack Developer · Aplicaciones web, SQL y desarrollo asistido por IA",
 "perfil": "Desarrollador full stack junior (CFGS en Desarrollo de Aplicaciones Web, 2025; Máster en IA Generativa e Innovación, 2026). He mantenido y ampliado un sistema de gestión en producción con Laravel, JavaScript y SQL, y tengo aplicaciones propias publicadas en Next.js y TypeScript con tests y despliegue continuo. Uso herramientas de IA para programar y reviso y valido todo el código que generan. Inglés B2 (Cambridge, 2025).",
 "skills": [
    ("Full stack", ["JavaScript", "TypeScript", "PHP / Laravel", "React", "Next.js", "Python", "HTML y CSS", "APIs REST"]),
    ("Bases de datos", ["SQL", "MySQL", "PostgreSQL", "Supabase"]),
    ("Herramientas", ["Git", "CI/CD", "Tests automáticos (Vitest)", "Claude Code", "Linux"]),
    _IA,
 ],
 "bullets": ["laravel", "sync", "paneles", "proxmox"],
 "proyectos": ["streakode", "lifevault", "alfred", "elite"],
 "saludo": "Hola, equipo de EADA:",
 "parrafos": [
  "Me presento a la oferta de Junior Full Stack Developer. Pedís formación como el CFGS en Desarrollo de Aplicaciones Web, base en SQL y Git y ganas de trabajar tanto en frontend como en backend: es mi perfil. Tengo el CFGS en DAW (2025) y el Máster en IA Generativa e Innovación (2026).",
  "En la Agencia de Digitalización Andaluza mantuve y amplié un sistema de gestión en producción con Laravel, JavaScript y SQL: nuevas funciones, depuración e incidencias de usuarios con distintos perfiles. Por mi cuenta he publicado Streakode, una PWA en Next.js, TypeScript y Supabase con tests y despliegue continuo, y LifeVault, un SaaS de documentos con un asistente de IA. Programo con herramientas de IA y reviso y valido todo lo que generan antes de subirlo.",
  "Me atrae desarrollar herramientas internas para una escuela de negocios, con usuarios cerca a los que escuchar, y documentar lo construido para que otros puedan mantenerlo.",
  "Puedo trasladarme a Barcelona e incorporarme de inmediato. Mi trabajo está en github.com/pmerida08.",
 ],
})

OFERTAS.append({
 "slug": "SgTech-EspecialistaIAConversacionalAgentica", "lang": "es", "wm": True,
 "empresa": "Sg Tech", "puesto_ref": "Especialista en IA Conversacional y Agéntica · Madrid",
 "subtitulo": "Especialista en IA Conversacional y Agéntica · Agentes, prompts y evaluación",
 "perfil": "Desarrollador junior especializado en IA generativa (CFGS en Desarrollo de Aplicaciones Web, 2025; Máster en IA Generativa e Innovación, 2026). Diseño, configuro y opero agentes conversacionales sobre la Claude API: prompt engineering, tool calling, memoria, RAG y supervisión del comportamiento en producción con revisión humana antes de las acciones críticas. Integro voz (Whisper) y canales como Telegram. Inglés B2 (Cambridge, 2025).",
 "skills": [
    ("IA conversacional", ["Prompt engineering", "Diseño conversacional", "Claude API", "OpenAI API", "Gemini API", "Whisper (voz a texto)", "Evaluación y monitorización de agentes"]),
    ("Arquitecturas agénticas", ["Sistemas multiagente", "Tool calling", "MCP", "RAG", "Embeddings", "Memoria persistente"]),
    ("Desarrollo e integración", ["Python", "TypeScript", "APIs REST", "Webhooks", "n8n", "Make", "Telegram"]),
    ("Datos y operación", ["PostgreSQL", "Supabase", "Linux", "Servicios systemd", "Git"]),
 ],
 "bullets": ["sync", "paneles", "laravel", "proxmox"],
 "proyectos": ["alfred", "elite", "lifevault", "streakode"],
 "saludo": "Hola, equipo de Sg Tech:",
 "parrafos": [
  "Me presento a la oferta de Especialista en IA Conversacional y Agéntica. Me encaja el perfil híbrido que describís, entre AI Engineer y AI Operations: entender la tecnología, configurar los agentes, vigilar cómo se comportan y mejorarlos. Tengo el CFGS en Desarrollo de Aplicaciones Web (2025) y el Máster en IA Generativa e Innovación (2026).",
  "Alfred, mi proyecto principal, es un sistema de agentes conversacionales sobre la Claude API que opero 24/7 en un servidor Linux: lo uso por Telegram, también con notas de voz transcritas, y actúa sobre correo, calendario y documentos. Cuido los prompts, las herramientas y los permisos, y reviso sus registros para corregir dónde falla. En Estudiante Élite monté un asistente con RAG y transcripción de audio con Whisper.",
  "Pedís un nivel intermedio y mi experiencia es menor; lo compenso con agentes que funcionan cada día y que puedo enseñar. No he trabajado con plataformas de Contact Center ni agentes de voz telefónicos, y serían lo primero que aprendería.",
  "Puedo trasladarme a Madrid e incorporarme de inmediato. Mi trabajo está en github.com/pmerida08.",
 ],
})

OFERTAS.append({
 "slug": "HHSeleccion-ProgramadorFullStackPythonJS", "lang": "es", "wm": False,
 "empresa": "HH Selección", "puesto_ref": "Programador/a Full Stack (Python y JavaScript) · Murcia",
 "subtitulo": "Programador Full Stack · PHP, Python, JavaScript y MySQL",
 "perfil": "Programador full stack junior (CFGS en Desarrollo de Aplicaciones Web, 2025; Máster en IA Generativa e Innovación, 2026). He mantenido y ampliado un sistema de gestión en producción con PHP (Laravel), JavaScript y SQL, y desarrollo en Python agentes e integraciones por API. Front-end con HTML, CSS, JavaScript y React; bases de datos MySQL y PostgreSQL; Git en todos mis proyectos. Inglés B2 (Cambridge, 2025).",
 "skills": [
    ("Back-end", ["PHP", "Laravel", "Python", "APIs REST", "Webhooks"]),
    ("Front-end", ["HTML5", "CSS3", "JavaScript", "TypeScript", "React", "Next.js"]),
    ("Bases de datos", ["MySQL", "SQL", "PostgreSQL", "Supabase"]),
    ("Herramientas", ["Git", "CI/CD", "Tests automáticos (Vitest)", "Linux", "n8n", "Make"]),
 ],
 "bullets": ["laravel", "sync", "paneles", "proxmox"],
 "proyectos": ["alfred", "streakode", "lifevault", "elite"],
 "saludo": "Hola, equipo de HH Selección:",
 "parrafos": [
  "Me presento a la oferta de Programador/a Full Stack con Python y JavaScript. Tengo el CFGS en Desarrollo de Aplicaciones Web que pedís (2025) y el Máster en IA Generativa e Innovación (2026), y trabajo a diario con PHP, Python, JavaScript y bases de datos relacionales.",
  "En la Agencia de Digitalización Andaluza mantuve y amplié un sistema de gestión en producción con Laravel, JavaScript y SQL: nuevas funciones, depuración e incidencias, y flujos que sincronizaban sistemas internos por API. En Python he construido Alfred, un sistema de agentes integrado con Gmail, Notion y Google Sheets, y en el front publico aplicaciones con React y Next.js.",
  "Pedís dos años de experiencia y la mía es menor, así que prefiero decirlo claro: lo compenso con proyectos publicados que se pueden revisar. No he trabajado con Moodle ni con ZOHO, aunque sí he integrado APIs de terceros como Gmail, Notion o Telegram.",
  "Puedo trasladarme a Murcia e incorporarme de inmediato. Mi trabajo está en github.com/pmerida08.",
 ],
})
