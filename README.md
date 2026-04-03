GenoTek Autonomous Hiring Agent

A production-style autonomous hiring agent prototype built for the GenoTek AI Agent Developer challenge. The system combines platform access experimentation, candidate intelligence, anti-cheat detection, adaptive interview orchestration, long-term memory, and deployment-ready APIs.

🚀 Key Capabilities
1) ACCESS Layer
Playwright-based Internshala login probe
Brave browser binary support
Persistent Brave profile session experiments
Anti-abuse modal detection
Screenshot + failure log evidence
Real observed automation failure modes
2) Candidate Intelligence
Applicant scoring engine
Skill-based weighted ranking
GitHub quality signals
Answer-quality scoring
Tier assignment (Fast-Track, Standard, Review, Reject)
Ranked CSV output
3) Autonomous Engagement
Multi-round adaptive interview state machine
Gmail recruiter agent architecture
Round-wise contextual follow-ups
Reply polling architecture (OAuth gated)
Thread continuity design
4) Anti-Cheat
Semantic similarity scoring
AI-generated response suspicion
Timing-based strike logic
Multi-strike candidate filtering
5) Learning + Memory
SQLite interaction persistence
Supabase long-term candidate memory
Cross-round reply state
Score evolution tracking
Restart-safe memory persistence
6) Integration + Infra
FastAPI orchestration routes
Modular clean architecture
APScheduler background polling module
Dockerized deployment support
Restart recovery
🏗️ Project Structure
genotek-hiring-agent/
│
├── app/
│   ├── access/
│   ├── anti_cheat/
│   ├── engagement/
│   ├── integration/
│   ├── interviewer/
│   ├── memory/
│   ├── orchestration/
│   ├── scoring/
│   └── main.py
│
├── data/
├── outputs/
├── logs/
├── screenshots/
├── requirements.txt
├── Dockerfile
├── run.py
└── .env

⚡ Run Locally
pip install -r requirements.txt
python run.py

FastAPI docs:
http://127.0.0.1:8000/docs