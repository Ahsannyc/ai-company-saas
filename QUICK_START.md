# Quick Start Guide

## 30 Seconds to Running the App

### Step 1: Install Dependencies (One Time)
```bash
cd C:\Users\14loa\Desktop\IT\ai-company-saas
pip install -r requirements.txt
```

### Step 2: Set Up Environment (One Time)
```bash
copy .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

Get key from: https://console.anthropic.com

### Step 3: Start Everything
```bash
run_all.bat
```

Two windows will open automatically:
- Backend starting...
- Frontend starting...

Wait 5-10 seconds, then:

### Step 4: Open in Browser
```
http://localhost:8501
```

---

## You're Done! 🎉

You now have a fully working 15-agent SaaS platform!

### What You Can Do

**👈 Sidebar:** Click any agent icon
**📝 Main:** Type your message
**🚀 Send:** Click Send button

---

## Example: Customer Support

1. Click **🎧 Customer Support** in sidebar
2. Choose skill: **ticket-triage**
3. Type: `Customer says their account won't load`
4. Click **Send**
5. Get professional response in 3-5 seconds

---

## Example: Sales

1. Click **💼 Sales** in sidebar
2. Choose skill: **draft-outreach**
3. Type: `I want to reach out to Acme Corp's VP of Sales`
4. Click **Send**
5. Get professional outreach email

---

## Example: Legal

1. Click **⚖️ Legal** in sidebar
2. Choose skill: **review-contract**
3. Type: `Here's an NDA we need to sign`
4. Click **Send**
5. Get legal review with risk assessment

---

## All 15 Agents Available

🎧 Customer Support
💼 Sales
⚖️ Legal
💰 Finance
📣 Marketing
👥 Human Resources
🎯 Product Management
⚙️ Engineering
📊 Data
🏗️ Operations
✅ Productivity
🎨 Design
🔍 Enterprise Search
🧬 Bio Research
🔧 Plugin Management

---

## Troubleshooting

### "Can't connect to backend"
- Make sure `run_all.bat` is running (check taskbar)
- Wait 10 seconds for startup
- Check http://localhost:8000 in browser (should show: `{"status":"ok"}`)

### "No agents showing"
- Check backend window for errors
- Make sure plugins folder exists
- Run: `python test_core_engine.py`

### "ANTHROPIC_API_KEY not set"
- Edit your `.env` file
- Make sure key starts with `sk-ant-`
- Save and restart `run_all.bat`

---

## Next Steps

Once you're happy with the demo:

1. **Invite Beta Users** — Share http://localhost:8501 (over LAN)
2. **Gather Feedback** — Which agents are most useful?
3. **Deploy to Cloud** — Railway + Streamlit Cloud (Phase 4)
4. **Add User Logins** — Supabase integration (Phase 3)
5. **Start Selling** — $29-99/month SaaS business!

---

## Architecture

```
You  →  Browser (http://localhost:8501)
        ↓
     Streamlit Frontend (chat UI)
        ↓ HTTP
     FastAPI Backend (agent router)
        ↓ API
     Claude (AI brains)
```

---

## Files & Locations

- **Project:** `C:\Users\14loa\Desktop\IT\ai-company-saas\`
- **Backend:** Runs on `http://localhost:8000`
- **Frontend:** Runs on `http://localhost:8501`
- **Plugins:** `C:\Users\14loa\Desktop\IT\ClaudeEmployees\knowledge-work-plugins\`
- **Config:** `.env` file

---

## Key Endpoints

| Endpoint | Purpose |
|----------|---------|
| `GET /agents` | List all 15 agents |
| `GET /agents/{agent}/skills` | List skills for agent |
| `POST /chat` | Send message, get response |
| `/docs` | API documentation |

Try in browser:
- http://localhost:8000/docs (interactive API tester)

---

## Support

- **Can't start?** → Check ANTHROPIC_API_KEY in .env
- **No agents?** → Run `python test_core_engine.py`
- **Other issues?** → Check RUN_APP.md for full troubleshooting

---

## What's Next?

1. ✅ **Phase 1: Core Engine** — Built & tested
2. ✅ **Phase 2: Frontend** — Built & ready to use
3. 📋 **Phase 3: Auth & History** — Add Supabase
4. 🚀 **Phase 4: Deploy** — Launch to production
5. 🎯 **Phase 5: Features** — Integrations, dashboards, etc.

---

**You're ready! Happy chatting! 🚀**
