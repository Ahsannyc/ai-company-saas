"""
AI Company SaaS — Frontend UI
Streamlit app for chatting with 15 AI agents
"""

import streamlit as st
import requests
import uuid
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="AI Company",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Styling
st.markdown("""
<style>
    [data-testid="stSidebar"] {
        background-color: #f8f9fa;
    }
    .agent-card {
        padding: 12px;
        border-radius: 8px;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s;
        border: 2px solid #e9ecef;
    }
    .agent-card:hover {
        background-color: #e7f3ff;
        border-color: #0066cc;
    }
    .agent-card.active {
        background-color: #0066cc;
        color: white;
        border-color: #0066cc;
    }
    .chat-message {
        padding: 12px;
        border-radius: 8px;
        margin-bottom: 8px;
        font-size: 14px;
    }
    .chat-user {
        background-color: #0066cc;
        color: white;
        margin-left: 40px;
        text-align: right;
    }
    .chat-assistant {
        background-color: #f0f0f0;
        color: #333;
        margin-right: 40px;
    }
    .footer {
        text-align: center;
        color: #666;
        font-size: 12px;
        margin-top: 20px;
        border-top: 1px solid #e9ecef;
        padding-top: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Configuration
BACKEND_URL = "http://localhost:8000"

# Initialize session state
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "agents_list" not in st.session_state:
    st.session_state.agents_list = []

if "selected_agent" not in st.session_state:
    st.session_state.selected_agent = None

if "selected_skill" not in st.session_state:
    st.session_state.selected_skill = None

if "agent_skills" not in st.session_state:
    st.session_state.agent_skills = {}

if "messages" not in st.session_state:
    st.session_state.messages = {}


def get_agents():
    """Fetch all agents from backend"""
    try:
        response = requests.get(f"{BACKEND_URL}/agents", timeout=5)
        if response.status_code == 200:
            return response.json().get("agents", [])
    except Exception as e:
        st.error(f"Error fetching agents: {e}")
    return []


def get_agent_skills(agent_name):
    """Fetch skills for a specific agent"""
    try:
        response = requests.get(f"{BACKEND_URL}/agents/{agent_name}/skills", timeout=5)
        if response.status_code == 200:
            return response.json().get("skills", [])
    except Exception as e:
        st.error(f"Error fetching skills: {e}")
    return []


def send_message(agent, skill, message):
    """Send message to agent and get response"""
    try:
        payload = {
            "agent": agent,
            "skill": skill or "default",
            "message": message,
            "session_id": st.session_state.session_id
        }
        response = requests.post(f"{BACKEND_URL}/chat", json=payload, timeout=30)
        if response.status_code == 200:
            return response.json().get("response", "No response")
        else:
            return f"Error: {response.status_code} - {response.text}"
    except Exception as e:
        return f"Error: {str(e)}"


def render_chat_message(role, content):
    """Render a single chat message"""
    if role == "user":
        st.markdown(f'<div class="chat-message chat-user"><b>You:</b> {content}</div>',
                   unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="chat-message chat-assistant"><b>Agent:</b> {content}</div>',
                   unsafe_allow_html=True)


# SIDEBAR: Agent Selector
with st.sidebar:
    st.markdown("# 🤖 AI Company")
    st.markdown("Choose your AI specialist")
    st.markdown("---")

    # Load agents if not cached
    if not st.session_state.agents_list:
        st.session_state.agents_list = get_agents()

    # Agent selector grid
    cols = st.columns(2)
    for idx, agent in enumerate(st.session_state.agents_list):
        with cols[idx % 2]:
            if st.button(
                f"{agent['icon']}\n{agent['display_name']}",
                key=f"agent_{agent['name']}",
                use_container_width=True,
            ):
                st.session_state.selected_agent = agent['name']
                st.session_state.selected_skill = None
                # Clear messages when switching agents
                if agent['name'] not in st.session_state.messages:
                    st.session_state.messages[agent['name']] = []
                st.rerun()

    st.markdown("---")

    # Display selected agent info
    if st.session_state.selected_agent:
        agent = next(
            (a for a in st.session_state.agents_list if a['name'] == st.session_state.selected_agent),
            None
        )
        if agent:
            st.info(f"**{agent['display_name']}**\n\n{agent['description']}")
    else:
        st.info("👈 Select an agent to get started")

    st.markdown("---")

    # Debug info
    with st.expander("Debug Info"):
        st.write(f"Session ID: {st.session_state.session_id}")
        st.write(f"Selected Agent: {st.session_state.selected_agent}")
        st.write(f"Backend: {BACKEND_URL}")


# MAIN AREA: Chat Interface
if st.session_state.selected_agent:
    agent_name = st.session_state.selected_agent
    agent = next(
        (a for a in st.session_state.agents_list if a['name'] == agent_name),
        None
    )

    if agent:
        # Header
        st.markdown(f"# {agent['icon']} {agent['display_name']}")
        st.markdown(agent['description'])
        st.markdown("---")

        # Load skills for this agent if not cached
        if agent_name not in st.session_state.agent_skills:
            st.session_state.agent_skills[agent_name] = get_agent_skills(agent_name)

        skills = st.session_state.agent_skills.get(agent_name, [])

        # Skill selector (tabs)
        if skills:
            st.markdown("### Skills")
            skill_names = [s['name'] for s in skills]

            col1, col2 = st.columns([3, 1])
            with col1:
                selected_skill_name = st.selectbox(
                    "Choose a skill:",
                    skill_names,
                    key=f"skill_select_{agent_name}",
                    label_visibility="collapsed"
                )
                st.session_state.selected_skill = selected_skill_name

            with col2:
                # Show skill description
                skill = next((s for s in skills if s['name'] == selected_skill_name), None)
                if skill:
                    st.caption(f"💡 {skill['description'][:60]}...")

            st.markdown("---")

        # Chat area
        st.markdown("### Conversation")

        # Initialize agent messages if needed
        if agent_name not in st.session_state.messages:
            st.session_state.messages[agent_name] = []

        # Display chat history
        messages_container = st.container()
        with messages_container:
            if st.session_state.messages[agent_name]:
                for msg in st.session_state.messages[agent_name]:
                    render_chat_message(msg['role'], msg['content'])
            else:
                st.info(f"👋 Start chatting with {agent['display_name']}!")

        st.markdown("---")

        # Input area
        col1, col2 = st.columns([5, 1])

        with col1:
            user_input = st.text_input(
                "Your message:",
                key=f"input_{agent_name}",
                placeholder="Type your message here...",
                label_visibility="collapsed"
            )

        with col2:
            send_button = st.button("Send", use_container_width=True, key=f"send_{agent_name}")

        # Process message
        if send_button and user_input:
            # Add user message to chat
            st.session_state.messages[agent_name].append({
                "role": "user",
                "content": user_input,
                "timestamp": datetime.now().isoformat()
            })

            # Show loading indicator
            with st.spinner(f"Consulting with {agent['display_name']}..."):
                # Send to backend
                skill_name = st.session_state.selected_skill or "default"
                response = send_message(agent_name, skill_name, user_input)

            # Add assistant response to chat
            st.session_state.messages[agent_name].append({
                "role": "assistant",
                "content": response,
                "timestamp": datetime.now().isoformat()
            })

            st.rerun()

else:
    # No agent selected
    st.markdown("# 🤖 Welcome to AI Company")
    st.markdown("## Your Virtual Team of Specialists")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        ### What You Can Do

        Chat with specialized AI agents:
        - 🎧 **Customer Support** — Triage tickets, draft responses
        - 💼 **Sales** — Research prospects, prep calls, manage pipeline
        - ⚖️ **Legal** — Review contracts, triage NDAs
        - 💰 **Finance** — Journal entries, reconciliation
        - 📣 **Marketing** — Draft content, plan campaigns
        - 👥 **HR** — Recruiting, onboarding, reviews
        - 🎯 **Product** — Write specs, plan roadmaps
        - ⚙️ **Engineering** — Code review, architecture
        - 📊 **Data** — SQL queries, analysis, dashboards
        - 🏗️ **Operations** — Process docs, vendor management
        - ✅ **Productivity** — Task management, planning
        - 🎨 **Design** — Critiques, accessibility, UX copy
        - 🔍 **Enterprise Search** — Cross-tool search
        - 🧬 **Bio Research** — Literature, genomics
        - 🔧 **Plugin Management** — Customize your setup
        """)

    with col2:
        st.markdown("""
        ### Get Started

        1. **Select an Agent** — Choose from the sidebar
        2. **Pick a Skill** — Each agent has multiple capabilities
        3. **Start Chatting** — Type your message and hit Send
        4. **Get Results** — Professional AI responses in seconds

        ---

        ### Features
        - ✅ Full conversation history
        - ✅ Multiple skills per agent
        - ✅ Powered by Claude 3.5 Sonnet
        - ✅ Professional responses
        - ✅ No tool setup needed

        ---

        **👈 Select an agent from the sidebar to begin!**
        """)

# Footer
st.markdown("---")
st.markdown("""
<div class="footer">
    ✨ AI Company — Powered by Claude & Anthropic ✨
    <br>
    This is an AI assistant. Always verify important information and consult professionals for critical decisions.
</div>
""", unsafe_allow_html=True)
