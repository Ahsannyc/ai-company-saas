# AI Company SaaS — 15 Agent Platform

A standalone, sellable SaaS web app where clients log in and chat with 15 specialized AI agents (Customer Support, Sales, Legal, Finance, Marketing, HR, Engineering, Data, Operations, Product, Design, Productivity, Enterprise Search, Bio Research, Plugin Management).

**Powered by:** Anthropic Claude API + FastAPI + Streamlit + Supabase

---

## Project Structure

```
ai-company-saas/
├── backend/
│   ├── main.py                          # FastAPI application
│   ├── core/
│   │   ├── prompt_builder.py            # Reads SKILL.md files, builds prompts
│   │   ├── claude_client.py             # Anthropic API wrapper
│   │   └── conversation.py              # Chat history management
│   ├── agents/
│   │   ├── loader.py                    # Loads agents from plugins folder
│   │   └── registry.py                  # Master list of 15 agents
│   ├── auth/
│   │   └── supabase_client.py           # (To be implemented)
│   └── models/
│       └── schemas.py                   # (To be implemented)
├── frontend/
│   └── app.py                           # (To be implemented - Streamlit)
├── plugins/                             # Symlink/copy of knowledge-work-plugins/
├── requirements.txt
├── .env                                 # API keys (create from .env.example)
├── .env.example                         # Template for environment variables
├── test_core_engine.py                  # Verification script
└── README.md
```

---

## Setup & Installation

### Step 1: Get Your API Key

1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Create or sign in to your account
3. Go to "API Keys" → "Create Key"
4. Copy the key and save it safely

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

Then edit `.env`:
```
ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-key-here
BACKEND_URL=http://localhost:8000
ENV=development
```

### Step 4: Verify the Core Engine Works

```bash
python test_core_engine.py
```

You should see:
```
✓ Plugins folder found
✓ PromptBuilder initialized
✓ Agent loaded successfully
✓ System prompt built successfully
✓ ALL TESTS PASSED
```

---

## Phase 1: Core Engine (✅ COMPLETE)

Files created:
- `requirements.txt` — Python dependencies
- `.env.example` — Environment template
- `backend/core/prompt_builder.py` — Reads SKILL.md files dynamically
- `backend/core/claude_client.py` — Anthropic API wrapper
- `backend/core/conversation.py` — Chat history management
- `backend/agents/registry.py` — All 15 agents registered
- `backend/agents/loader.py` — Load agents on demand
- `backend/main.py` — FastAPI routes
- `test_core_engine.py` — Verification script

---

## Phase 2: Frontend (NEXT)

Create `frontend/app.py` with Streamlit:
- Sidebar with agent selector (15 agents + icons)
- Chat interface
- Skill tabs per agent
- Login/logout buttons (Supabase)
- Conversation history

---

## Phase 3-4: Add All 15 Agents & Features

- Auth integration (Supabase)
- Conversation history storage
- HTML rendering for rich outputs (dashboards, battlecards)
- Disclaimers for legal/finance agents

---

## Phase 5: Deploy

- Push to GitHub
- Deploy FastAPI to Railway
- Deploy Streamlit to Streamlit Cloud
- Set environment variables in deployment platform

---

## Running the Backend

```bash
# Start FastAPI server
python -m uvicorn backend.main:app --reload

# Server will run at http://localhost:8000
# API docs at http://localhost:8000/docs
```

### Test the API

Get list of all agents:
```bash
curl http://localhost:8000/agents
```

Get skills for customer-support:
```bash
curl http://localhost:8000/agents/customer-support/skills
```

Send a message to customer-support agent:
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "customer-support",
    "skill": "ticket-triage",
    "message": "Customer says dashboard is blank since this morning",
    "session_id": "test-session-1"
  }'
```

---

## Architecture

### How It Works

1. **PromptBuilder** reads `SKILL.md` files from the `plugins/` folder
   - Extracts YAML frontmatter (name, description, user-invocable)
   - Extracts Markdown body (the actual prompt workflow)
   - Replaces `~~category` placeholders with "No tool connected"

2. **AgentLoader** loads individual agents
   - Combines all skills into system prompt
   - Returns AgentConfig with invocable + background skills

3. **ClaudeClient** calls Anthropic API
   - Sends system prompt + conversation history + user message
   - Returns response text

4. **ConversationManager** stores chat history
   - In-memory storage per session
   - Can be upgraded to Supabase later

5. **FastAPI** exposes REST endpoints
   - `/agents` — list all agents
   - `/agents/{agent}/skills` — list skills for an agent
   - `/chat` — send message to agent

---

## Key Features

✅ **Dynamic skill loading** — SKILL.md files loaded at runtime (no hardcoding)
✅ **Standalone mode** — All agents work without external integrations
✅ **Conversation history** — Messages tracked per session
✅ **System prompt building** — Automatically combines skills + background context
✅ **Scalable architecture** — Easy to add more agents or features

---

## Next Steps

1. ✅ Phase 1: Core Engine (DONE)
2. → Phase 2: Build Streamlit frontend (`frontend/app.py`)
3. → Phase 3: Add Supabase auth
4. → Phase 4: Test all 15 agents
5. → Phase 5: Deploy to Railway + Streamlit Cloud

---

## Support

- Anthropic Docs: https://docs.anthropic.com
- FastAPI: https://fastapi.tiangolo.com
- Streamlit: https://docs.streamlit.io
- Supabase: https://supabase.com/docs

---

**Built with Claude + Anthropic SDK**
