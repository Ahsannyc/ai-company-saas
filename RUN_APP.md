# How to Run AI Company SaaS

## Prerequisites

- Python 3.8+
- Dependencies installed: `pip install -r requirements.txt`
- `.env` file with `ANTHROPIC_API_KEY` set

## Running the Full App

You need **TWO terminal windows/tabs**:

### Terminal 1: Start the Backend API

```bash
cd C:\Users\14loa\Desktop\IT\ai-company-saas
python -m uvicorn backend.main:app --reload
```

Expected output:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

**Keep this running!**
### Terminal 2: Start the Streamlit Frontend

In a **NEW terminal**:

```bash
cd C:\Users\14loa\Desktop\IT\ai-company-saas
streamlit run frontend/app.py
```

Expected output:
```
You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

**Click the link or visit http://localhost:8501 in your browser**

---

## Using the App

1. **Select an Agent** — Click on one of the 15 agents in the sidebar
2. **Choose a Skill** — Select which skill/action you want to perform
3. **Type Your Message** — Write what you need help with
4. **Hit Send** — The agent will respond with professional advice

---

## Example Conversations

### Customer Support Agent
- Skill: **ticket-triage**
- Message: "Customer says dashboard won't load after update"

### Sales Agent
- Skill: **draft-outreach**
- Message: "I want to reach out to the VP of Sales at TechCorp"

### Legal Agent
- Skill: **review-contract**
- Message: "Please review this NDA for risks"

### Finance Agent
- Skill: **reconciliation**
- Message: "Help me reconcile our bank statement with the GL"

### Marketing Agent
- Skill: **draft-content**
- Message: "Write a LinkedIn post about our new feature"

---

## Troubleshooting

### Backend won't start
- Check that port 8000 is free: `netstat -an | findstr :8000`
- Make sure ANTHROPIC_API_KEY is in your `.env`
- Try: `pip install -r requirements.txt --upgrade`

### Streamlit won't connect to backend
- Make sure backend is running (Terminal 1)
- Check that backend is on http://localhost:8000
- Try: `curl http://localhost:8000/agents` to test the API

### No agents showing up
- Check backend logs (Terminal 1) for errors
- Make sure plugins folder exists at: `C:\Users\14loa\Desktop\IT\ClaudeEmployees\knowledge-work-plugins`
- Run: `python test_core_engine.py` to verify

### API error 500
- Check backend logs for the exact error
- Make sure ANTHROPIC_API_KEY is valid
- Verify plugins folder structure

---

## What's Running

| Service | URL | Purpose |
|---------|-----|---------|
| **FastAPI Backend** | http://localhost:8000 | REST API for agents/chat |
| **Streamlit Frontend** | http://localhost:8501 | Web UI for users |
| **API Docs** | http://localhost:8000/docs | Test endpoints |

---

## Next Steps

Once you've tested locally:

1. **Deploy Backend** → Railway.app
2. **Deploy Frontend** → Streamlit Cloud
3. **Add Supabase** → User accounts & history
4. **Add more features** → Integrations, admin panel, etc.

---

## Quick Commands

```bash
# Test backend
curl http://localhost:8000/agents

# Test specific agent
curl http://localhost:8000/agents/customer-support/skills

# Run tests
python test_core_engine.py

# Kill all Python processes (if stuck)
taskkill /F /IM python.exe
```

---

## Support

- Backend API docs: http://localhost:8000/docs
- Streamlit docs: https://docs.streamlit.io
- FastAPI docs: https://fastapi.tiangolo.com
- Anthropic docs: https://docs.anthropic.com

Enjoy! 🚀
